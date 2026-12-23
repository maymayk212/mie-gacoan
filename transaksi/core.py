import json
import os

tipe_rincian = dict[str, object]
tipe_transaksi = dict[int, tipe_rincian]

FILE_JSON: str = "data/transaksi.json"

DATA_AWAL: tipe_transaksi = {
    1: {
        "no_transaksi": "TR-DI-20261209-001",
        "tanggal": "2026-12-09",
        "waktu": "10:12:34",
        "id_user": 2,
        "id_kategori_penyajian": 1,
        "total_transaksi": 49142.00,
        "total_biaya_layanan": 2702.81,
        "total_pajak_restoran": 5184.48,
        "total_bayar": 57029.29,
        "id_metode_pembayaran": 1,
        "uang": 57029.29,
        "kembalian": 0.00,
        "laba_kotor": 57029.29,
    },
    2: {
        "no_transaksi": "TR-TA-20261209-002",
        "tanggal": "2026-12-09",
        "waktu": "10:15:40",
        "id_user": 2,
        "id_kategori_penyajian": 2,
        "total_transaksi": 24168.00,
        "total_biaya_layanan": 0.00,
        "total_pajak_restoran": 2416.80,
        "total_bayar": 26584.80,
        "id_metode_pembayaran": 2,
        "uang": 26584.80,
        "kembalian": 0.00,
        "laba_kotor": 26584.80,
    },
    3: {
        "no_transaksi": "TR-OO-20261209-003",
        "tanggal": "2026-12-09",
        "waktu": "11:02:05",
        "id_user": 2,
        "id_kategori_penyajian": 3,
        "total_transaksi": 36736.00,
        "total_biaya_layanan": 0.00,
        "total_pajak_restoran": 3673.60,
        "total_bayar": 40409.60,
        "id_metode_pembayaran": 2,
        "uang": 40409.60,
        "kembalian": 0.00,
        "laba_kotor": 40409.60,
    },
}


def simpan_data(data: tipe_transaksi) -> bool:
    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


def muat_data() -> tipe_transaksi:
    if not os.path.exists(FILE_JSON):
        simpan_data(DATA_AWAL)
        return {k: dict(v) for k, v in DATA_AWAL.items()}

    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            raw = json.load(file)
        if not isinstance(raw, dict):
            return {}
        hasil: tipe_transaksi = {}
        for k, v in raw.items():
            if isinstance(v, dict):
                kembalian_raw = v.get("kembalian", v.get("kembali", 0.0))
                hasil[int(k)] = {
                    "no_transaksi": str(v.get("no_transaksi", "")),
                    "tanggal": str(v.get("tanggal", "")),
                    "waktu": str(v.get("waktu", "")),
                    "id_user": int(v.get("id_user", 0)),
                    "id_kategori_penyajian": int(v.get("id_kategori_penyajian", 0)),
                    "total_transaksi": round(float(v.get("total_transaksi", 0.0)), 2),
                    "total_biaya_layanan": round(float(v.get("total_biaya_layanan", 0.0)), 2),
                    "total_pajak_restoran": round(float(v.get("total_pajak_restoran", 0.0)), 2),
                    "total_bayar": round(float(v.get("total_bayar", 0.0)), 2),
                    "id_metode_pembayaran": int(v.get("id_metode_pembayaran", 0)),
                    "uang": round(float(v.get("uang", 0.0)), 2),
                    "kembalian": round(float(kembalian_raw), 2),
                    "laba_kotor": round(float(v.get("laba_kotor", 0.0)), 2),
                }
        return hasil
    except (OSError, ValueError, TypeError):
        return {}