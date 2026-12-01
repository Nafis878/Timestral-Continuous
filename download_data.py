"""Download the raw data once (C-MAPSS, PHM08, SCANIA Component X) into $TC_DATA (default ./data).

  TC_DATA=/content/drive/MyDrive/TC/data python download_data.py            # all (SCANIA readouts: ~1.2 GB)
  python download_data.py --groups CMAPSS PHM08                             # skip SCANIA
"""
import argparse

from tcl import data as D

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--groups", nargs="+", default=["CMAPSS", "PHM08", "SCANIA"])
    a = ap.parse_args()
    D.download(a.groups)
    print("data ready in", D.data_root().resolve())
