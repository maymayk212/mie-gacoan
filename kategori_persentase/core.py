import json
import os

tipe_rincian = dict[str, object]
tipe_persentase = dict[int, tipe_rincian]

FILE_JSON: str = "data/kategori_persentase.json"

DATA_AWAL: tipe_persentase = {
    1: {"id_kategori_perhitungan": 1, "kategori": "Target Profit", "persen": 15.5},
    2: {"id_kategori_perhitungan": 1, "kategori": "Biaya Tenaga Kerja", "persen": 20.25},
    3: {"id_kategori_perhitungan": 1, "kategori": "Biaya Operasional", "persen": 25.37},
    4: {"id_kategori_perhitungan": 2, "kategori": "Komisi Order Online", "persen": 20.0},
    5: {"id_kategori_perhitungan": 3, "kategori": "Biaya Layanan", "persen": 5.5},
    6: {"id_kategori_perhitungan": 4, "kategori": "Pajak Restoran", "persen": 10.0},
}


def simpan_data(data: tipe_persentase) -> bool:
    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


def muat_data() -> tipe_persentase:
    if not os.path.exists(FILE_JSON):
        simpan_data(DATA_AWAL)
        return {k: dict(v) for k, v in DATA_AWAL.items()}

    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            raw = json.load(file)
        if not isinstance(raw, dict):
            return {}
        hasil: tipe_persentase = {}
        for k, v in raw.items():
            if isinstance(v, dict):
                hasil[int(k)] = {
                    "id_kategori_perhitungan": int(v.get("id_kategori_perhitungan", 0)),
                    "kategori": str(v.get("kategori", "")),
                    "persen": float(v.get("persen", 0.0)),
                }
        return hasil
    except (OSError, ValueError, TypeError):
        return {}