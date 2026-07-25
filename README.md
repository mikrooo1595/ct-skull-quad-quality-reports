# CT-Derived Human Skull Mesh — Quality Reports & Verification Kit

**Author:** Iqbal Muhammad Yasin ([ORCID: 0009-0007-2277-6917](https://orcid.org/0009-0007-2277-6917))
**Source data:** MUG500+ skull CT dataset (CC BY 4.0, DOI [10.6084/m9.figshare.9616319](https://doi.org/10.6084/m9.figshare.9616319))
**Full methodology & citation record:** [Zenodo DOI 10.5281/zenodo.21533007](https://doi.org/10.5281/zenodo.21533007)
**Dataset card:** [Hugging Face](https://huggingface.co/datasets/mikrooo1595/ct-skull-quad-retopo-pack)
**Finished assets for sale:** [CGTrader](https://www.cgtrader.com/3d-models/character/human-anatomy/human-skull-3d-model-anatomically-accurate) · [Fab](https://www.fab.com/listings/5570c50f-d58a-4553-ac21-b312a181e50c)

---

## What this repo is

This repository holds the **measured quality reports** and a small set of
**verification tools** for a set of human skull 3D meshes derived from raw
CT scans, retopologized into clean quad topology.

It does **not** contain the mesh files themselves (those are sold on the
marketplaces above) or the processing pipeline's source code (kept private).
What it does contain is everything needed to check that the quality claims
made about these assets are real, measured, and reproducible — not just
marketing copy.

## From CT scan to clean quad mesh

![Before/after](images/BEFORE_AFTER_A0105.png)

CT/medical scan data starts as a stepped, noisy triangle soup — hundreds of
thousands of triangles, full of holes and irregularities, unusable directly
for games, 3D printing, animation, or simulation. The pipeline used here
turns that into clean, 100%-quad, watertight, measured geometry.

![Multi-specimen quad meshes](images/MONTASE_5tengkorak_quad.png)

## Quality gates — measured, not eyeballed

Every asset is checked against **numeric thresholds**, not visual judgment.
See [`reports/rapor_mutu_v2.json`](reports/rapor_mutu_v2.json) for the raw
data, or run `read_report.py` for a formatted view.

| Gate | What it checks | A0101 result |
|---|---|---|
| G-QUAD | % of faces that are clean quads | 100% (0 tri/n-gon) |
| G-SETIA (fidelity) | Hausdorff p95 distance vs. source CT | 1.21 mm (threshold ≤2.0) |
| G-LUBANG (apertures) | Eyes/nose/mouth/ears/foramen stayed open | 7/7 |
| G-WATERTIGHT | Non-manifold edges | 0 (2-manifold) |
| G-TANGGA (smoothness) | Dihedral angle p95 (anti-staircasing) | 50.6° |
| DETERMINISM | Geometry hash identical across repeated runs | confirmed, seed=42 |

Full breakdown for the 5-specimen set (A0101–A0105): [`reports/RAPOR_MUTU_5tengkorak.md`](reports/RAPOR_MUTU_5tengkorak.md)

Parameter comparison (why σ=0.8 was chosen over σ=1.2): [`reports/banding_sigma08_vs_sigma12.md`](reports/banding_sigma08_vs_sigma12.md)

**Honest note:** one gate (G-HALUS, a spike-detection check) reads as
"failed" against its original triangle-mesh-calibrated threshold. This is
documented and explained in the report itself, not hidden — see the
`catatan` field in the JSON. Measured quality reporting means showing the
number even when it isn't a clean pass.

## Verify it yourself

Three small, readable scripts — no external dependencies beyond Python's
standard library:

```bash
python read_report.py       # prints the quality gates as a readable table
python generate_manifest.py # (re)computes sha256 for every file in this repo
python verify_manifest.py   # checks current files against manifest.sha256
```

`verify_manifest.py` is the important one: anyone who downloads this repo
can run it to confirm none of these reports or images have been altered
since publication — without needing to trust anyone's word for it.

## Case study

[`STUDI_KASUS_01_CT_ke_aset3D.md`](STUDI_KASUS_01_CT_ke_aset3D.md) — a
plain-language walkthrough of the client problem this pipeline solves and
what a client receives.

## License

- Reports and scripts in this repo: MIT License (do whatever you like, no warranty).
- Source CT data: MUG500+, CC BY 4.0 — attribution to the original dataset
  (Li et al., *Data in Brief*, 2021, DOI 10.6084/m9.figshare.9616319) is
  required for any reuse.
- The finished mesh files themselves are commercial products, sold
  separately on CGTrader/Fab (not included in this repo).
