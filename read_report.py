#!/usr/bin/env python3
"""
read_report.py
----------------
Membaca reports/rapor_mutu_v2.json dan mencetaknya sebagai tabel yang
mudah dibaca manusia. Membuktikan bahwa rapor mutu itu benar-benar data
terstruktur yang bisa diproses program, bukan sekadar klaim di teks.

CARA PAKAI:
    python read_report.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
REPORT = ROOT / "reports" / "rapor_mutu_v2.json"

def main():
    data = json.loads(REPORT.read_text(encoding="utf-8"))

    print(f"Aset: {data.get('aset')}")
    print(f"Verteks: {data.get('n_verts'):,}  |  Faces: {data.get('n_faces'):,}")
    print()
    print(f"{'GERBANG':<15} {'STATUS':<8} DETAIL")
    print("-" * 60)

    for key, val in data.items():
        if not isinstance(val, dict):
            continue
        lulus = val.get("lulus")
        status = "LULUS" if lulus else ("GAGAL" if lulus is False else "-")
        ambang = val.get("ambang", "")
        print(f"{key:<15} {status:<8} ambang: {ambang}")

    overall = data.get("LULUS_SEMUA")
    print()
    print(f"Ringkasan keseluruhan (LULUS_SEMUA): {overall}")

if __name__ == "__main__":
    main()
