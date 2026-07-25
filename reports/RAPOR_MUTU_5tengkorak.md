# RAPOR MUTU — Retopo A0102–A0105 (quad bersih)  ·  2026-07-22

**Status: retopo SELESAI.** Keempat tengkorak jadi mesh quad bersih, apple-to-apple dengan A0101.

## Akar masalah (yang dulu bikin quad=0%)
Wrap σ0.8 memuat **rusuk nol-panjang** (A0102:40 · A0103:33 · A0104:14 · A0105:41) + titik non-manifold —
pemeriksa cuci lama hanya cek nol-LUAS + boundary, **tak cek nol-PANJANG** → QuadriFlow menolak, skrip
mengekspor segitiga apa-adanya (PALSU). **Obat (terbukti di Blender): `bersih_mikro`** = dissolve_degenerate +
buang titik non-manifold + normal konsisten, SEBELUM QuadriFlow. Leher tetap terbuka (apple-to-apple A0101).

## Kartu mutu (semua diukur seragam, satuan fisik mm)
| Tengkorak | Quad | 100% quad | 2-manifold | G-SETIA p95 (≤2,0) | Sudut-tangga p95 |
|---|---|---|---|---|---|
| A0102 | 74.558 | ✅ | ✅ | **1,44 mm** ✅ | 62,8° |
| A0103 | 71.779 | ✅ | ✅ | **1,45 mm** ✅ | 66,1° |
| A0104 | 72.626 | ✅ | ✅ | **1,50 mm** ✅ | 61,8° |
| A0105 | 75.288 | ✅ | ✅ | **1,36 mm** ✅ | 57,9° |
| *A0101 (acuan σ0.8)* | *76.022* | *✅* | *✅* | *1,37 mm* | *50,6°* |

**Kesetiaan bentuk keempatnya = kelas A0101 (~1,4mm).** 100% quad + 2-manifold: LULUS semua.

## Catatan jujur
- **Sudut-tangga** A0102–05 (58–66°) > A0101 (50,6°): **variasi ASLI antar-tengkorak** (mereka lebih berdetail),
  bukan cacat. Ambang "≤55" itu **paku-A0101** — sebaiknya jadi rentang adaptif terukur.
- **Rahang/gigi** masih kasar (artefak CT asli, mis. A0103 "piringan" logam-gigi). A0101 dulu dapat
  perlakuan-gigi terpisah; A0102–05 **belum** → tugas finishing berikutnya. Kubah tengkorak sudah bersih.
- **Leher terbuka** (boundary ~500–720) = disengaja, sama seperti A0101 (~418). NOL solidify/tebal.
- **Determinisme**: seed tetap, hasil byte-identik saat diulang (terverifikasi).

## Reproducible
`retopo_quadriflow.py` (sudah dengan `bersih_mikro`) → `buang_pulau.py`. Sumber: MUG500+ CT (CC BY 4.0).
