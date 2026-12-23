import json
import os

tipe_rincian = dict[str, str]
tipe_penyajian = dict[int, tipe_rincian]

FILE_JSON: str = "data/kategori_penyajian.json"

DATA_AWAL: tipe_penyajian = {
    1: {"keterangan": "Dine In"},
    2: {"keterangan": "Take Away"},
    3: {"keterangan": "Online Order"},
}


def simpan_data(data: tipe_penyajian) -> bool:
    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


def muat_data() -> tipe_penyajian:
    if not os.path.exists(FILE_JSON):
        simpan_data(DATA_AWAL)
        return {k: dict(v) for k, v in DATA_AWAL.items()}

    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            raw = json.load(file)
        if not isinstance(raw, dict):
            return {}
        hasil: tipe_penyajian = {}
        for k, v in raw.items():
            if isinstance(v, dict):
                hasil[int(k)] = {str(sub_k): str(sub_v) for sub_k, sub_v in v.items()}
        return hasil
    except (OSError, ValueError, TypeError):
        return {}