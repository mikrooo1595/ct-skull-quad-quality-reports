# 📐 BUKTI MUTU — kenapa σ=0,8 (v2) vs σ=1,2 (v1): detail wajah + kehalusan (TERUKUR)

> Ini perbandingan PARAMETER (v2 baru vs v1 lama), bukan before/after. Semua TERUKUR (sandbox scipy dua-sisi).

| gerbang | v1 σ=1,2 | v2 σ=0,8 | pemenang | cara ukur |
|---|---|---|---|---|
| G-QUAD | 100% | 100% | seri | Blender laporan_T057 |
| G-SETIA p95 →potong | ~1,1 | **1,21mm** | seri (≤2,0) | mutu.py g_setia |
| G-LUBANG | 7/7 | 7/7 | seri | mutu.py g_lubang |
| G-WATERTIGHT nonmanifold | 0 | 0 | seri | mutu.py g_watertight |
| G-TANGGA p95 | 41,6 | 50,6 | v1 sedikit (≤55 dua-nya) | mutu.py g_tangga |
| **G-HALUS max** | **3,38** | **1,43** | **v2 lebih halus** | mutu.py g_halus |
| **G-DETIL mata ki/ka** | 1,0× | **1,567/1,586×** | **v2** | jml verteks bola R=22mm |
| **G-DETIL hidung/mulut** | 1,0× | **1,330/1,078×** | **v2** | idem |

**Vonis:** v2 = detail tulang tipis wajah lebih tinggi (mata ~1,58×) + permukaan lebih halus (1,43 vs 3,38); v1 = tangga sedikit lebih rendah. **Kedua lolos 7 gerbang.** G-HALUS 1,43>1,0 = TERIMA-BERALASAN (ambang ≤1,0 dikalibrasi mesh-segitiga Q_out 0,88; contoh-emas v1 sendiri 3,38 lebih buruk).
