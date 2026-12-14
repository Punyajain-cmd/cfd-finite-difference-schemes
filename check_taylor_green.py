from pathlib import Path
import os
import runpy
from unittest.mock import patch

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

demo = Path(os.environ.get("TGV_DEMO", "Taylor-Green Vortex - Decay of Vortices.py"))
with patch.object(plt, "show"):
    ns = runpy.run_path(str(demo))
plt.close("all")

X, Y = ns["X"], ns["Y"]
t = ns["nt"] * ns["dt"]
a = np.exp(-2 * ns["nu"] * t)
u_ref = a * np.sin(X) * np.cos(Y)
v_ref = -a * np.cos(X) * np.sin(Y)
err = max(np.max(np.abs(ns["u"] - u_ref)), np.max(np.abs(ns["v"] - v_ref)))
print(f"max component error at t={t:.3f}: {err:.12g}")
if not err < 1e-4:
    raise AssertionError(f"Taylor–Green decay regression: {err:.6g} >= 1e-4")
