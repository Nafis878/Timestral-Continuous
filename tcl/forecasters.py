"""Forecasters with one interface: `forecast(context (B, 1, T) NaN = missing, H, past_cov (B, C, T) or None)`
returns sorted quantiles (B, H, Q) of the target at `self.levels`.

  timestral:mistralai/Timestral-5M   Timestral (zero-shot), optionally with past covariates
  timestral-ft:<folder>              a fine-tuned Timestral checkpoint (finetune.py)
  drift                              linear trend of the last `window` observed points, Gaussian residual band
  naive                              last observation, Gaussian band from the one-step changes
"""

import json
import os
import struct

import numpy as np

LEVELS21 = (0.01, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5,
            0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 0.99)


def _z(levels):
    from statistics import NormalDist
    return np.array([NormalDist().inv_cdf(p) for p in levels])


def _weights_ok(path):
    """A safetensors file starts with an 8-byte header length and a JSON header; checks both and the size."""
    try:
        size = os.path.getsize(path)
        with open(path, "rb") as fh:
            n = struct.unpack("<Q", fh.read(8))[0]
            if n <= 0 or n > 100_000_000 or 8 + n > size:
                return False
            json.loads(fh.read(n))
        return True
    except Exception:  # noqa: BLE001
        return False


def local_weights(repo):
    """Download config + weights into a plain directory (TC_WEIGHTS, default /content/timestral_weights on Colab).
    A plain local copy avoids the Hub cache's symlinks, which Google Drive does not support (a cache on Drive
    returned a broken file: 'header too large'). Re-downloads once if the file is damaged."""
    from huggingface_hub import snapshot_download

    root = os.environ.get("TC_WEIGHTS") or ("/content/timestral_weights" if os.path.isdir("/content")
                                            else os.path.expanduser("~/.cache/timestral_weights"))
    d = os.path.join(root, repo.replace("/", "__"))
    files = ["config.json", "model.safetensors"]
    for force in (False, True):
        snapshot_download(repo, local_dir=d, allow_patterns=files, force_download=force)
        if _weights_ok(os.path.join(d, "model.safetensors")):
            return d
        print(f"[warn] {repo}: downloaded weights are damaged; downloading again")
    raise RuntimeError(f"could not obtain intact weights for {repo} in {d}")


class TimestralForecaster:
    def __init__(self, repo, device="cuda", use_covariates=False):
        import torch
        from timestral import TimestralForecaster as TF

        if device == "cuda" and not torch.cuda.is_available():
            raise RuntimeError("CUDA requested but no GPU is visible (Colab: Runtime -> Change runtime type -> T4)")
        path = repo if os.path.isdir(repo) else local_weights(repo)   # a fine-tuned checkpoint folder, or a Hub repo
        self.f = TF.from_pretrained(path, device=device)
        self.levels = tuple(self.f.quantile_levels)
        self.use_covariates = bool(use_covariates) and self.f.supports_covariates
        if use_covariates and not self.f.supports_covariates:
            print(f"[warn] {repo} was not trained with covariates; forecasting the health index alone")
        self.name = f"timestral:{repo}" + ("+cov" if self.use_covariates else "")
        self.device = device

    def forecast(self, context, H, past_cov=None):
        import torch

        kw = {}
        if self.use_covariates and past_cov is not None:
            kw["past_covariates"] = past_cov
        out = self.f.forecast(np.asarray(context, np.float32), prediction_length=H, **kw)
        q = out.quantiles
        q = q.float().cpu().numpy() if torch.is_tensor(q) else np.asarray(q, np.float32)
        return q[:, 0]                                          # target row: (B, H, Q)


class _Statistical:
    levels = LEVELS21

    def __init__(self):
        self.z = _z(self.levels)

    @staticmethod
    def _observed(c):
        t = np.nonzero(np.isfinite(c))[0]
        return t, c[t]


class DriftForecaster(_Statistical):
    """Least-squares line through the last `window` observations; band from the residual s.d. (grows with k)."""

    def __init__(self, window=30):
        super().__init__()
        self.window = window
        self.name = f"drift{window}"

    def forecast(self, context, H, past_cov=None):
        B, _, T = context.shape
        out = np.zeros((B, H, len(self.levels)), np.float32)
        for b in range(B):
            t, y = self._observed(context[b, 0])
            t, y = t[-self.window:], y[-self.window:]
            if len(t) < 3:
                out[b] = (y[-1] if len(y) else 0.0)
                continue
            k, c0 = np.polyfit(t, y, 1)
            s = np.std(y - (k * t + c0)) + 1e-6
            steps = (T - 1) + np.arange(1, H + 1)
            mean = k * steps + c0
            sd = s * np.sqrt(1.0 + (steps - t.mean()) ** 2 / max(((t - t.mean()) ** 2).sum(), 1e-6))
            out[b] = mean[:, None] + sd[:, None] * self.z[None]
        return out


class NaiveForecaster(_Statistical):
    """Last observation; random-walk band from the one-step changes."""

    name = "naive"

    def forecast(self, context, H, past_cov=None):
        B = context.shape[0]
        out = np.zeros((B, H, len(self.levels)), np.float32)
        for b in range(B):
            _, y = self._observed(context[b, 0])
            last = y[-1] if len(y) else 0.0
            s = np.std(np.diff(y)) + 1e-6 if len(y) > 2 else 1e-3
            out[b] = last + s * np.sqrt(np.arange(1, H + 1))[:, None] * self.z[None]
        return out


def load_forecaster(spec, device="cuda", use_covariates=False):
    if spec == "naive":
        return NaiveForecaster()
    if spec.startswith("drift"):
        return DriftForecaster(int(spec[5:] or 30))
    kind, _, arg = spec.partition(":")
    if kind in ("timestral", "timestral-ft"):         # timestral-ft:<folder with config.json + model.safetensors>
        return TimestralForecaster(arg, device, use_covariates)
    raise ValueError(f"unknown forecaster {spec!r}")
