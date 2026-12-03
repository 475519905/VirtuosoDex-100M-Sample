![VirtuosoDex-100M Cover](assets/cover.png)

# VirtuosoDex-100M: A Sub-Millimeter, 60fps Full-Body and Dexterous-Hand 3D Piano Performance Corpus (Public Sample)

**Sub-Millimeter 60fps Full-Body & Dexterous-Hand 3D Piano Motion Corpus · 10,000 Works · 579.6 Hours · 125.19M Frames · 2,239 Composers**

📄 **[Read Technical Report (PDF)](assets/VirtuosoDex-100M_Technical_Report.pdf)** · 🤗 **[Full 100M Corpus on Hugging Face](https://huggingface.co/datasets/test4755/VirtuosoDex-100M)** · 📦 **[Sample on Hugging Face](https://huggingface.co/datasets/test4755/VirtuosoDex-100M-Sample)** · 📊 **[Quality Benchmark (0–100)](#quality-benchmark-0100)** · 🎬 **[Live 3D Preview](#live-3d-motion-preview)**

> **Open Evaluation Sample** — This repository provides **5 full, unedited ~2-minute 60 fps `.npz` sequences** randomly drawn from the 100 shards of **[`VirtuosoDex-100M`](https://huggingface.co/datasets/test4755/VirtuosoDex-100M)** (plus the shared 51-bone & 88-key `skeleton_and_keyboard.npz` asset and verification script) for immediate schema inspection, pipeline integration, and 3D kinematic evaluation.

`VirtuosoDex-100M` is a commercial-grade, high-precision 3D full-body and dexterous-hand piano performance animation dataset built for **embodied AI, dexterous robotics, and AAA 3D character animation**. Every sequence delivers continuous **60 fps** 51-bone full-body skeletal motion and 10 skinned 3D fingertip trajectories aligned to a standard 88-key grand piano — combining **sub-millimeter contact precision** with **zero occlusion dropouts, zero unreachable arm frames, and clean commercial licensing**.

Unlike conventional motion-capture corpora limited to slow or introductory pieces, `VirtuosoDex-100M` spans **2,239 unique composers** and includes **rare, high-difficulty virtuoso repertoire** (rapid passages, wide leaps, dense polyphony, and concert études) that optical or vision-based MoCap struggles to capture cleanly due to extreme hand velocity and finger self-occlusion.

---

## Dataset Overview

| Item | Full Corpus ([`VirtuosoDex-100M`](https://huggingface.co/datasets/test4755/VirtuosoDex-100M)) | This Public Sample (`VirtuosoDex-100M-Sample`) |
|---|---|---|
| **Scale** | **10,000** unique solo classical & virtuoso works · **579.6 hours** · **125,194,411 frames @ 60 fps** | **5** complete works (~10 minutes · **36,211 frames @ 60 fps**, byte-identical to full release) |
| **Delivery Status** | **100 / 100 `.tar` shards live** (`piano_60fps_000.tar .. 099.tar`, ready for immediate delivery) | Direct `git clone` or `.npz` download (`~65 MB` total, no LFS required) |
| **Precision & Continuity** | **Sub-millimeter** fingertip-to-key contact accuracy · **0%** occlusion dropouts · **0** unreachable arm frames | Identical production sequences |
| **Skeleton & Hand Rig** | **51 full-body & finger bones** + **10 skinned 3D fingertips** + **2 wrists** | Shared `skeleton_and_keyboard.npz` included |
| **Repertoire Breadth** | **2,239 unique composers**, including rare high-difficulty virtuoso works | 5 distinct composers across 5 distinct shards |
| **Technical Report** | **[VirtuosoDex-100M Technical Report (PDF)](assets/VirtuosoDex-100M_Technical_Report.pdf)** | Included in [`assets/`](assets/VirtuosoDex-100M_Technical_Report.pdf) |
| **License** | **Commercial License** (100% clean for commercial robotics, embodied AI, and 3D production) | Free evaluation sample ([`LICENSE`](LICENSE)); request full license on [Hugging Face](https://huggingface.co/datasets/test4755/VirtuosoDex-100M) |

---

## Included Sample Sequences (5 Works)

| # | File | Composer | Title | Duration | Frames @ 60 fps | Source Shard |
|---|---|---|---|---:|---:|---|
| 1 | `samples/2191_scarlatti_sonatas_k423_b470e7.npz` | Scarlatti | `scarlatti-sonatas-k423` | `115.5 s` | `6,929` | `shards/piano_60fps_021.tar` |
| 2 | `samples/5771_Liberati_Kansas_City_Star_March_a54b75.npz` | Liberati | `Liberati_Kansas City Star March` | `125.5 s` | `7,591` | `shards/piano_60fps_057.tar` |
| 3 | `samples/6038_Mourey_Le_Pianiste_Virtuose_en_progression_chrom_47b9f1.npz` | Mourey | `Mourey_Le Pianiste Virtuose en progression chromatique` | `106.3 s` | `6,441` | `shards/piano_60fps_060.tar` |
| 4 | `samples/7242_O_Kelly_En_1795_b50f9b.npz` | O'Kelly | `O'Kelly_En 1795` | `121.9 s` | `7,375` | `shards/piano_60fps_072.tar` |
| 5 | `samples/9269_Schwartz_Impromptu_9e9844.npz` | Schwartz | `Schwartz_Impromptu` | `130.2 s` | `7,875` | `shards/piano_60fps_092.tar` |

---

## Quality Benchmark (0–100)

![VirtuosoDex-100M Quality Benchmark](assets/benchmark.png)

---

## Live 3D Motion Preview

![VirtuosoDex-100M 3D Skeletal & 10-Fingertip Preview](assets/preview.gif)

---

## Repository Layout & NPZ Schema

```text
VirtuosoDex-100M-Sample/
├── README.md
├── LICENSE
├── inspect_sample.py                # Standalone numpy verification & summary script
├── skeleton_and_keyboard.npz        # Shared 51-bone hierarchy, rest matrices, and 88-key 3D bounds
├── manifest_sample.jsonl            # Sample catalog (id, title, composer, fps, n_frames, duration_s, shard)
├── assets/
│   ├── VirtuosoDex-100M_Technical_Report.pdf
│   ├── cover.png
│   ├── benchmark.png
│   └── preview.gif
└── samples/
    ├── 2191_scarlatti_sonatas_k423_b470e7.npz
    ├── 5771_Liberati_Kansas_City_Star_March_a54b75.npz
    ├── 6038_Mourey_Le_Pianiste_Virtuose_en_progression_chrom_47b9f1.npz
    ├── 7242_O_Kelly_En_1795_b50f9b.npz
    └── 9269_Schwartz_Impromptu_9e9844.npz
```

### Per-Sequence `.npz` Keys (Pure 3D Animation Only)

Coordinate system: **Armature space (meters)**: `+x` low-to-high keys (`A0 -> C8`), `+y` from keyboard toward pianist, `+z` up.

| Key | Shape | Dtype | Description |
|---|---|---|---|
| `fps` | `()` | `int32` | `60` |
| `duration_s` | `()` | `float32` | Animation duration in seconds |
| `title` | `()` | `str` | Piece title |
| `composer` | `()` | `str` | Composer name |
| `joint_pos_world` | `(T, 51, 3)` | `float32` | World 3D joint positions for all 51 full-body & finger bones (meters) |
| `bone_rot_quat_wxyz` | `(T, 51, 4)` | `float32` | Local bone rotations `(w, x, y, z)` relative to rest pose |
| `bone_loc` | `(T, 51, 3)` | `float32` | Local bone translations relative to rest pose |
| `fingertip_pos_world` | `(T, 10, 3)` | `float32` | Skinned 3D fingertip positions (`0..4` Right thumb..pinky, `5..9` Left thumb..pinky) |
| `wrist_pos_world` | `(T, 2, 3)` | `float32` | World 3D wrist positions (`0` Right, `1` Left) |

---

## Quick Start (Python)

```bash
git clone https://github.com/475519905/VirtuosoDex-100M-Sample.git
cd VirtuosoDex-100M-Sample
pip install numpy
python inspect_sample.py
```

Or load directly in Python:

```python
import numpy as np

skel = np.load("skeleton_and_keyboard.npz", allow_pickle=False)
print("Bones:", len(skel["bone_names"]), "Keys:", skel["key_center"].shape)

z = np.load("samples/2191_scarlatti_sonatas_k423_b470e7.npz", allow_pickle=False)
print(str(z["composer"]), "|", str(z["title"]), "|", float(z["duration_s"]), "s")
print(z["joint_pos_world"].shape, z["bone_rot_quat_wxyz"].shape, z["fingertip_pos_world"].shape)
```

---

## Commercial Licensing

Available on **[`test4755/VirtuosoDex-100M`](https://huggingface.co/datasets/test4755/VirtuosoDex-100M)** in:
- **10-Hour Evaluation / Starter Pack**
- **Phase 1 Immediate License** (**4,998 works · 226+ hours**, ready for immediate download)
- **Full 100M Enterprise License** (**10,000 works · 579.6 hours · 125,194,411 frames · 2,239 composers**, all 100 shards ready for immediate download)
- **Custom Enterprise Retargeting** (SMPL-X, BVH, Shadow Hand, Allegro Hand, Unitree)

Submit an access request at **[huggingface.co/datasets/test4755/VirtuosoDex-100M](https://huggingface.co/datasets/test4755/VirtuosoDex-100M)** to receive commercial licensing terms and pricing.

---

## Citation

```bibtex
@techreport{virtuosodex100m2026,
  title   = {VirtuosoDex-100M: A Sub-Millimeter, 60fps Full-Body and Dexterous-Hand 3D Piano Performance Corpus},
  author  = {VirtuosoDex Research Team},
  year    = {2026},
  url     = {https://huggingface.co/datasets/test4755/VirtuosoDex-100M}
}
```
