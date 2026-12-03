"""Copy the benchmark's supervised test predictions from a Drive folder shared by link (any Google account).

Only the prediction files this study compares against are copied (C-MAPSS FD001-FD004, PHM08, SCANIA), keeping the
folder layout, so `analyze.py --crb_dirs <out>` finds them. Files already present with the same size are skipped.
In Colab, run `from google.colab import auth; auth.authenticate_user()` first.

  python fetch_crb.py --folder 1sc8ZgBiPpHl6xrWHI25Y-7UCHl4DZI64 --out /content/drive/MyDrive/Timestral_Continuous/CRB_v2
"""

import argparse
import io
import os

import google.auth
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

FOLDER = "application/vnd.google-apps.folder"
DATASETS = {"FD001", "FD002", "FD003", "FD004", "CMAPSS-FD001", "CMAPSS-FD002", "CMAPSS-FD003", "CMAPSS-FD004",
            "PHM08", "SCANIA-TTE", "SCANIA"}
WALK = {"results", "benchmark", "scania", "predictions"}      # folders on the way down to the prediction files


def children(svc, fid):
    out, tok = [], None
    while True:
        r = svc.files().list(q=f"'{fid}' in parents and trashed=false", pageSize=1000, pageToken=tok,
                             fields="nextPageToken, files(id, name, mimeType, size)",
                             supportsAllDrives=True, includeItemsFromAllDrives=True).execute()
        out += r.get("files", [])
        tok = r.get("nextPageToken")
        if not tok:
            return out


def fetch(svc, fid, dest, in_preds=False, stats=None):
    for f in children(svc, fid):
        name = f["name"]
        if f["mimeType"] == FOLDER:
            if name in WALK or (in_preds and name in DATASETS):
                fetch(svc, f["id"], os.path.join(dest, name), in_preds or name == "predictions", stats)
            continue
        if not (in_preds and os.path.basename(dest) in DATASETS and name.endswith(".npz")):
            continue
        path = os.path.join(dest, name)
        if os.path.exists(path) and os.path.getsize(path) == int(f.get("size", -1)):
            stats["skipped"] += 1
            continue
        os.makedirs(dest, exist_ok=True)
        buf = io.BytesIO()
        dl = MediaIoBaseDownload(buf, svc.files().get_media(fileId=f["id"], supportsAllDrives=True))
        done = False
        while not done:
            _, done = dl.next_chunk()
        with open(path + ".tmp", "wb") as fh:
            fh.write(buf.getvalue())
        os.replace(path + ".tmp", path)
        stats["copied"] += 1
        if stats["copied"] % 50 == 0:
            print(f"  {stats['copied']} files copied", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--folder", required=True, help="Drive id of the shared CRB_v2 folder")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/drive.readonly"])
    svc = build("drive", "v3", credentials=creds, cache_discovery=False)
    stats = {"copied": 0, "skipped": 0}
    fetch(svc, a.folder, a.out, stats=stats)
    print(f"copied {stats['copied']}, already present {stats['skipped']} -> {a.out}")
    for root, _, files in sorted(os.walk(a.out)):
        n = sum(f.endswith(".npz") for f in files)
        if n:
            print(f"  {os.path.relpath(root, a.out)}: {n} files")


if __name__ == "__main__":
    main()
