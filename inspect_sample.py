"""Quick verification & summary script for VirtuosoDex-100M-Sample (requires numpy only)."""
from __future__ import annotations

from pathlib import Path
import numpy as np


def main() -> None:
    root = Path(__file__).resolve().parent
    skel = np.load(root / "skeleton_and_keyboard.npz", allow_pickle=False)
    print(f"Skeleton bones : {len(skel['bone_names'])} ({', '.join(skel['bone_names'][:4])} ...)")
    print(f"Keyboard keys  : {skel['key_center'].shape[0]} keys ({int(skel['key_black'].sum())} black, {int((~skel['key_black']).sum())} white)")
    print(f"Coordinate sys : {str(skel['coordinate_system'])}")
    print("-" * 92)
    print(f"{'File':56s} {'Composer':10s} {'FPS':>3s} {'Frames':>7s} {'Dur (s)':>8s}")
    print("-" * 92)
    for path in sorted((root / "samples").glob("*.npz")):
        z = np.load(path, allow_pickle=False)
        pos = z["joint_pos_world"]
        quat = z["bone_rot_quat_wxyz"]
        tips = z["fingertip_pos_world"]
        assert pos.ndim == 3 and pos.shape[1:] == (51, 3) and np.isfinite(pos).all()
        assert quat.shape == (pos.shape[0], 51, 4) and np.isfinite(quat).all()
        assert tips.shape == (pos.shape[0], 10, 3) and np.isfinite(tips).all()
        print(f"{path.name:56s} {str(z['composer']):10s} {int(z['fps']):3d} {pos.shape[0]:7,d} {float(z['duration_s']):8.2f}")


if __name__ == "__main__":
    main()
