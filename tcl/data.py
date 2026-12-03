"""Data: download (pinned public copies) and per-unit loaders for C-MAPSS, PHM08 and SCANIA Component X.

The unit splits reproduce those of the Continuous RUL Benchmark (seed 42, sorted then shuffled), so the test
units are the same as in the companion benchmark study and its stored predictions can be matched point by point.

Every loader returns a `Dataset` whose units carry:
  idx   (n,)   0-based readout index (the benchmark's `t`)
  time  (n,)   time of the readout (cycle on C-MAPSS/PHM08, anonymised time unit on SCANIA)
  X     (n, F) features after normalisation (fitted on training units only)
  rul   (n,)   true RUL capped at `cap`;  rul_raw (n,) uncapped
  to_failure   True when the trajectory ends at failure / repair (needed for decision costs)
"""

import hashlib
import os
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

DATA_SLUG = "Nafis878/Continuous-"
DATA_REF = "9a1ccdcbc7e30e980822e35166f2432da02dc903"  # pinned commit that holds the raw data files
SEED = 42

CMAPSS_COLS = ["unit", "cycle", "op1", "op2", "op3"] + [f"s{i}" for i in range(1, 22)]
SENSORS14 = ["s2", "s3", "s4", "s7", "s8", "s9", "s11", "s12", "s13", "s14", "s15", "s17", "s20", "s21"]
FILES = {
    "CMAPSS": [f"CMAPSS/{k}_FD00{i}.txt" for i in range(1, 5) for k in ("train", "test", "RUL")],
    "PHM08": ["PHM08/train.txt"],
    "SCANIA": ["SCANIA-Component-X/data/train_tte.csv",
               "SCANIA-Component-X/data/train_operational_readouts.csv"],  # the second one is Git LFS (~1.2 GB)
}
DATASETS = ["CMAPSS-FD001", "CMAPSS-FD002", "CMAPSS-FD003", "CMAPSS-FD004", "PHM08", "SCANIA"]


def data_root() -> Path:
    return Path(os.environ.get("TC_DATA", "data"))


# ---------------------------------------------------------------------------------------------------- download
def _is_lfs_pointer(p: Path) -> bool:
    if not p.exists() or p.stat().st_size > 1024:
        return False
    return p.read_bytes().startswith(b"version https://git-lfs")


def _get(url: str, dst: Path, log=print):
    tmp = dst.with_name(dst.name + ".part")
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "timestral-continuous"})
            h, n = hashlib.sha256(), 0
            with urllib.request.urlopen(req, timeout=180) as r, open(tmp, "wb") as fh:
                while True:
                    chunk = r.read(8 << 20)
                    if not chunk:
                        break
                    fh.write(chunk)
                    h.update(chunk)
                    n += len(chunk)
            tmp.replace(dst)
            return n
        except Exception as e:  # noqa: BLE001
            log(f"  retry {attempt + 1}/5 for {url}: {e}")
    raise RuntimeError(f"download failed: {url}")


def download(groups=("CMAPSS", "PHM08", "SCANIA"), log=print):
    """Fetch the raw files once (skips files that are already present and are not LFS pointers)."""
    root = data_root()
    for g in groups:
        for rel in FILES[g]:
            dst = root / rel
            if dst.exists() and not _is_lfs_pointer(dst) and dst.stat().st_size > 0:
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            raw = f"https://raw.githubusercontent.com/{DATA_SLUG}/{DATA_REF}/{rel}"
            log(f"[data] {rel}")
            _get(raw, dst, log)
            if _is_lfs_pointer(dst):  # large file stored in Git LFS: fetch it from the media server
                media = f"https://media.githubusercontent.com/media/{DATA_SLUG}/{DATA_REF}/{rel}"
                log(f"[data] {rel} is in Git LFS, downloading the real file")
                _get(media, dst, log)
            log(f"       {dst.stat().st_size / 1e6:.1f} MB")


# ---------------------------------------------------------------------------------------------------- containers
@dataclass
class Unit:
    uid: int
    idx: np.ndarray
    time: np.ndarray
    X: np.ndarray
    rul: np.ndarray
    rul_raw: np.ndarray
    to_failure: bool


@dataclass
class Dataset:
    name: str
    cap: float
    dt: float                      # forecast grid step in time units
    regular: bool                  # True: one readout per grid step (cycle data)
    features: list
    train: list = field(default_factory=list)
    val: list = field(default_factory=list)
    test: list = field(default_factory=list)

    def summary(self):
        n = lambda us: sum(len(u.idx) for u in us)  # noqa: E731
        return (f"{self.name}: units train/val/test {len(self.train)}/{len(self.val)}/{len(self.test)}, "
                f"readouts {n(self.train)}/{n(self.val)}/{n(self.test)}, features {len(self.features)}, "
                f"cap {self.cap}, grid dt {self.dt}")


def unit_splits(units, val_frac=0.15, test_frac=None, seed=SEED):
    """Identical to the benchmark's deterministic unit split."""
    units = np.asarray(sorted(units))
    rng = np.random.default_rng(seed)
    units = units.copy()
    rng.shuffle(units)
    n = len(units)
    if test_frac is None:
        n_val = max(1, int(val_frac * n))
        return set(units[n_val:].tolist()), set(units[:n_val].tolist()), None
    n_test = max(1, int(test_frac * n))
    n_val = max(1, int(val_frac * n))
    return (set(units[n_test + n_val:].tolist()), set(units[n_test:n_test + n_val].tolist()),
            set(units[:n_test].tolist()))


def kmeans(X, k, iters=60, seed=0):
    rng = np.random.default_rng(seed)
    C = [X[rng.integers(len(X))]]
    for _ in range(1, k):
        d = np.min([((X - c) ** 2).sum(1) for c in C], 0)
        C.append(X[rng.choice(len(X), p=d / d.sum())])
    C = np.array(C)
    for _ in range(iters):
        lab = np.argmin(((X[:, None] - C[None]) ** 2).sum(-1), 1)
        C = np.array([X[lab == j].mean(0) if (lab == j).any() else C[j] for j in range(k)])
    return C


def _assign(X, C):
    return np.argmin(((X[:, None] - C[None]) ** 2).sum(-1), 1)


def _regime_normalise(df_fit, dfs, n_regimes):
    """z-score the 14 informative sensors per operating regime (k-means on the settings), fitted on df_fit."""
    ops = ["op1", "op2", "op3"]
    mu_o, sd_o = df_fit[ops].mean().to_numpy(), df_fit[ops].std().to_numpy() + 1e-9
    C = kmeans((df_fit[ops].to_numpy() - mu_o) / sd_o, n_regimes) if n_regimes > 1 else None
    reg = lambda d: (_assign((d[ops].to_numpy() - mu_o) / sd_o, C) if C is not None  # noqa: E731
                     else np.zeros(len(d), dtype=int))
    rf = reg(df_fit)
    S = df_fit[SENSORS14].to_numpy(float)
    stats = {}
    for r in range(n_regimes):
        m = rf == r
        mu, sd = S[m].mean(0), S[m].std(0)
        stats[r] = (mu, np.where(sd > 1e-6, sd, 1.0))
    out = []
    for d in dfs:
        rd = reg(d)
        Z = d[SENSORS14].to_numpy(float).copy()
        for r in range(n_regimes):
            m = rd == r
            Z[m] = (Z[m] - stats[r][0]) / stats[r][1]
        out.append(Z.astype(np.float32))
    return out


def _units_from_df(df, Z, cap, to_failure, time_col="cycle"):
    units = []
    for uid, g in df.groupby("unit", sort=True):
        pos = g.index.to_numpy()
        order = np.argsort(g[time_col].to_numpy(), kind="stable")
        pos = pos[order]
        rr = df.loc[pos, "RUL_raw"].to_numpy(float)
        units.append(Unit(int(uid), np.arange(len(pos)), df.loc[pos, time_col].to_numpy(float), Z[pos],
                          np.minimum(rr, cap).astype(np.float32), rr.astype(np.float32), to_failure))
    return units


def _read_space(p):
    return pd.read_csv(p, sep=r"\s+", header=None, names=CMAPSS_COLS)


def load_cmapss(fd: str, cap=125.0) -> Dataset:
    root = data_root() / "CMAPSS"
    tr = _read_space(root / f"train_{fd}.txt")
    tr["RUL_raw"] = tr.groupby("unit")["cycle"].transform("max") - tr["cycle"]
    te = _read_space(root / f"test_{fd}.txt")
    last = pd.read_csv(root / f"RUL_{fd}.txt", sep=r"\s+", header=None)[0].to_numpy(float)
    m = {u: last[i] for i, u in enumerate(sorted(te["unit"].unique()))}
    te["RUL_raw"] = te["unit"].map(m) + (te.groupby("unit")["cycle"].transform("max") - te["cycle"])
    tr_u, va_u, _ = unit_splits(tr["unit"].unique(), 0.15, None)
    fit = tr[tr["unit"].isin(tr_u)].reset_index(drop=True)
    va = tr[tr["unit"].isin(va_u)].reset_index(drop=True)
    te = te.reset_index(drop=True)
    Zf, Zv, Zt = _regime_normalise(fit, [fit, va, te], 6 if fd in ("FD002", "FD004") else 1)
    ds = Dataset(f"CMAPSS-{fd}", cap, 1.0, True, SENSORS14)
    ds.train, ds.val = _units_from_df(fit, Zf, cap, True), _units_from_df(va, Zv, cap, True)
    ds.test = _units_from_df(te, Zt, cap, False)          # official test trajectories stop before failure
    return ds


def load_phm08(cap=125.0) -> Dataset:
    df = _read_space(data_root() / "PHM08" / "train.txt")
    df["RUL_raw"] = df.groupby("unit")["cycle"].transform("max") - df["cycle"]
    tr_u, va_u, te_u = unit_splits(df["unit"].unique(), 0.15, 0.20)
    parts = [df[df["unit"].isin(s)].reset_index(drop=True) for s in (tr_u, va_u, te_u)]
    Zs = _regime_normalise(parts[0], parts, 6)
    ds = Dataset("PHM08", cap, 1.0, True, SENSORS14)
    ds.train, ds.val, ds.test = [_units_from_df(p, z, cap, True) for p, z in zip(parts, Zs)]
    return ds


def load_scania(cap=100.0, dt=1.0) -> Dataset:
    """Repaired vehicles only (time to repair is the RUL). Operational counters: log1p then z-score on train."""
    root = data_root() / "SCANIA-Component-X" / "data"
    tte = pd.read_csv(root / "train_tte.csv")
    rep = tte.loc[tte["in_study_repair"] == 1, ["vehicle_id", "length_of_study_time_step"]]
    ops = pd.read_csv(root / "train_operational_readouts.csv")
    ops = ops[ops["vehicle_id"].isin(set(rep["vehicle_id"]))].copy()
    feats = [c for c in ops.columns if c not in ("vehicle_id", "time_step")]
    ops[feats] = ops[feats].fillna(0.0)
    fail = ops["vehicle_id"].map(rep.set_index("vehicle_id")["length_of_study_time_step"]).astype(float)
    ops["RUL_raw"] = (fail - ops["time_step"].astype(float)).clip(lower=0.0)
    ops["unit"] = ops["vehicle_id"]
    tr_u, va_u, te_u = unit_splits(ops["unit"].unique(), 0.15, 0.20)
    parts = [ops[ops["unit"].isin(s)].reset_index(drop=True) for s in (tr_u, va_u, te_u)]
    L = [np.log1p(np.clip(p[feats].to_numpy(float), 0, None)) for p in parts]
    mu, sd = L[0].mean(0), L[0].std(0)
    keep = sd > 1e-6
    Zs = [((l[:, keep] - mu[keep]) / sd[keep]).astype(np.float32) for l in L]
    ds = Dataset("SCANIA", cap, dt, False, [f for f, k in zip(feats, keep) if k])
    ds.train, ds.val, ds.test = [_units_from_df(p, z, cap, True, "time_step") for p, z in zip(parts, Zs)]
    return ds


def subset_train(ds: Dataset, n_units: int, seed: int = 0) -> Dataset:
    """Keep `n_units` training units (0 or >= all: keep every unit), drawn reproducibly from `seed`. Validation and
    test units are unchanged. Used for the few-unit experiments (health index, threshold and fine-tuning all see
    only these units)."""
    if not n_units or n_units >= len(ds.train):
        return ds
    rng = np.random.default_rng(1000 + seed)
    keep = np.sort(rng.choice(len(ds.train), n_units, replace=False))
    return Dataset(ds.name, ds.cap, ds.dt, ds.regular, ds.features, [ds.train[i] for i in keep], ds.val, ds.test)


def load(name: str) -> Dataset:
    if name.startswith("CMAPSS-"):
        return load_cmapss(name.split("-")[1])
    if name == "PHM08":
        return load_phm08()
    if name == "SCANIA":
        return load_scania()
    raise ValueError(f"unknown data set {name!r}; choose from {DATASETS}")
