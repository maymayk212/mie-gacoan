"""CORE Kategori hidangan (Zahra): logika + data kategori.json, tanpa input/print."""

from hidangan import core as hidangan
from shared.database import muat_json, simpan_json
from shared.errors import DataError

FILE = "kategori.json"


def semua():
    return muat_json(FILE)


def ambil(id_):
    return next((d for d in semua() if d["id"] == id_), None)


def cari(kata):
    kata = kata.lower()
    return [d for d in semua() if kata in d["nama_kategori"].lower()]


def jumlah_hidangan_memakai(nama_kategori):
    return sum(
        1 for h in hidangan.semua()
        if h.get("kategori", "").lower() == nama_kategori.lower()
    )


def tambah(nama, deskripsi=""):
    data = semua()
    nama = (nama or "").strip()
    if not nama:
        raise DataError("Nama kategori tidak boleh kosong.")
    if any(d["nama_kategori"].lower() == nama.lower() for d in data):
        raise DataError("Nama kategori sudah ada.")
    id_baru = max((d["id"] for d in data), default=0) + 1
    data.append({"id": id_baru, "nama_kategori": nama,
                 "deskripsi": (deskripsi or "").strip()})
    simpan_json(FILE, data)
    return id_baru


def ubah(id_, nama=None, deskripsi=None):
    data = semua()
    item = next((d for d in data if d["id"] == id_), None)
    if not item:
        raise DataError("ID tidak ditemukan.")
    if nama is not None:
        nama = nama.strip()
        if not nama:
            raise DataError("Nama kategori tidak boleh kosong.")
        if any(d["nama_kategori"].lower() == nama.lower() and d["id"] != id_ for d in data):
            raise DataError("Nama kategori sudah dipakai.")
        item["nama_kategori"] = nama
    if deskripsi is not None:
        item["deskripsi"] = deskripsi.strip()
    simpan_json(FILE, data)


def hapus(id_):
    data = semua()
    item = next((d for d in data if d["id"] == id_), None)
    if not item:
        raise DataError("ID tidak ditemukan.")
    dipakai = jumlah_hidangan_memakai(item["nama_kategori"])
    if dipakai:
        raise DataError(f"Kategori masih dipakai oleh {dipakai} hidangan.")
    data.remove(item)
    simpan_json(FILE, data)
