# STUDI KASUS 01 — Dari CT Mentah ke Aset 3D Bersih (Raw CT → Game-Ready Quad)

**Bidang:** ARSITEK & PENELITI — rekonstruksi & retopologi aset 3D medis/ilmiah
**Status bukti:** TERUKUR & TERVERIFIKASI DUA-SISI (angka di bawah bisa direproduksi dari berkas)
**Sumber data:** MUG500+ skull CT dataset (CC BY 4.0, DOI 10.6084/m9.figshare.9616319)

---

## Masalah klien
Data CT/scan medis lahir sebagai **volume biner berundak** — jutaan segitiga kasar, penuh derau, berlubang, tak beraturan, dan **tak bisa langsung dipakai** untuk game, cetak-3D, animasi, atau simulasi. Membersihkannya dengan tangan berjam-jam, dan hasilnya subjektif ("kelihatan oke") — tak terukur, tak bisa diulang.

## Pendekatan saya (pipa terukur, bukan kira-kira)
Rantai deterministik, tiap langkah punya alat beku ber-sha:

`bersihkan mask → orientasi kanonik → potong leher → haluskan (field-blur σ fisik-mm) → cuci-mesh → retopologi QuadriFlow → 7 gerbang mutu`

Prinsip pembeda: **diukur, bukan dilihat.** Tiap aset lulus 7 gerbang berangka sebelum disebut "selesai" — bukan penilaian mata.

## Hasil TERUKUR (satu spesimen, A0101)

| Ukuran | CT MENTAH (sebelum) | ASET BERSIH (sesudah) |
|---|---|---|
| Titik (verteks) | **385.859** | **75.958** |
| Muka | 785.768 segitiga | 76.022 (**100% quad**, 0 tri/ngon/rusak) |
| Kehalusan (dihedral p95) | 153,5° (undak voxel) | **50,6°** |
| Kesetiaan bentuk (Hausdorff p95) | — | **1,21 mm** (ambang ≤2,0) |
| Rongga wajah terjaga | — | **7/7** (mata·hidung·mulut·telinga·foramen) |
| Watertight (2-manifold) | tidak | **ya, 0 tepi non-manifold** |
| Determinisme | — | **hash geometri identik 2× jalan** (seed 42) |

**Bacaan:** dari 385.859 titik segitiga berundak menjadi **75.958 titik 100%-quad halus, setia (≤1,21mm), watertight** — terukur, bukan diklaim.

## Apa yang klien terima
- Mesh quad bersih (`.obj`/`.fbx`/`.glb`/`.stl`) × LOD high + game-ready, siap engine/cetak.
- **Rapor mutu 7-gerbang** (angka, bukan "trust me") + render sebelum/sesudah.
- Manifest **sha256** tiap berkas → asal-usul jelas, bisa diaudit.
- Lisensi & kredit sumber tertata (siap jual/publikasi).

## Kenapa ini beda
Kebanyakan aset 3D dijual dengan "kelihatan bagus". Milik saya datang dengan **bukti angka yang bisa direproduksi**: kesetiaan sub-2mm, 100% quad, watertight, deterministik. Untuk klien medis/riset/serius, **auditabilitas = nilai jual.**

## Bukti pendukung (di folder ini)
`ETALASE_DAN_BUKTI/BUKTI_MUTU/` → `rapor_mutu_v2.json` · `banding_sigma08_vs_sigma12.md` · manifest sha · render sebelum/sesudah.

> Layanan: rekonstruksi CT/scan → aset bersih · retopologi · dataset multi-spesimen siap-ML · pipa 1-klik aset→produk.
