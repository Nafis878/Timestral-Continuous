import glob, json, os, re, shutil, sys
import numpy as np
src, dst = sys.argv[1], sys.argv[2]
N = {("val",2729):"CMAPSS-FD001",("test",12396):"CMAPSS-FD001",("val",7653):"CMAPSS-FD002",("test",32178):"CMAPSS-FD002",
     ("val",3401):"CMAPSS-FD003",("test",15896):"CMAPSS-FD003",("val",9248):"CMAPSS-FD004",("test",39478):"CMAPSS-FD004",
     ("val",6223):"PHM08",("test",9065):"PHM08",("val",14233):"SCANIA",("test",17750):"SCANIA"}
z0 = np.load(glob.glob(os.path.join(src, "val__naive.npz"))[0]); print("keys:", z0.files)
for f in sorted(glob.glob(os.path.join(src, "*.npz"))):
    b = os.path.basename(f)
    if ".partial" in b: print("skip partial", b); continue
    split, model = re.match(r"(val|test)__(.+?)(\(\d\))?\.npz$", b).group(1, 2)
    z = np.load(f); n = len(z["y"]) if "y" in z.files else len(z[z.files[0]])
    ds = N.get((split, n))
    if ds is None: print("UNMATCHED", b, n); continue
    os.makedirs(os.path.join(dst, ds), exist_ok=True)
    out = os.path.join(dst, ds, f"{split}__{model}.npz")
    assert not os.path.exists(out), ("dup", out, b)
    shutil.copy(f, out)
for f in glob.glob(os.path.join(src, "health_index*.json")):
    print(os.path.basename(f), list(json.load(open(f)).keys())[:8])
for d in sorted(os.listdir(dst)): print(d, sorted(os.listdir(os.path.join(dst, d))))
