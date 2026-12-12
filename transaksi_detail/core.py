import json
import math
import os

from hidangan import core as hidangan_core
from kategori_persentase import core as persentase_core
from persentase_penyajian import core as penyajian_core


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, int]
tipe_detail = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/transaksi_detail.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_detail) -> bool:

    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            # Konversi dictionary ke json (key int otomatis menjadi string)
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


# Memuat data dari file JSON
def muat_data() -> tipe_detail:

    # Jika file data/transaksi_detail.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json, jika isinya rusak maka dianggap kosong
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data_mentah: dict[str, tipe_rincian] = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}

    hasil: tipe_detail = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        try:
            hasil[int(id_str)] = data_mentah[id_str]
        except ValueError:
            continue
    return hasil


# Variable yang berisi daftar detail transaksi -> dimuat dari file json
daftar_detail: tipe_detail = muat_data()


# Mengambil semua data detail untuk ditampilkan ke view
def ambil_semua_detail() -> tipe_detail:
    return daftar_detail


# Mengembalikan satu data detail ke view berdasarkan ID detail
def cari_detail_id(id_detail: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_detail not in daftar_detail:
        return None, f"Detail transaksi dengan ID {id_detail} tidak ditemukan."
    else:
        return daftar_detail[id_detail], "Data ditemukan."


# Mengambil semua detail milik satu transaksi (dipakai modul Transaksi)
def ambil_detail_transaksi(id_transaksi: int) -> tipe_detail:

    hasil: tipe_detail = {}
    for id in daftar_detail:
        info: tipe_rincian = daftar_detail[id]
        if info["id_transaksi"] == id_transaksi:
            hasil[id] = info
    return hasil


# Mengembalikan detail milik satu transaksi ke view beserta pesannya
def cari_detail_transaksi(id_transaksi: int) -> tuple[tipe_detail, str]:

    hasil: tipe_detail = ambil_detail_transaksi(id_transaksi)

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Tidak ada detail untuk transaksi ID {id_transaksi}."
    else:
        return hasil, "Data ditemukan."


# Menjumlahkan sub total satu transaksi (dipakai modul Transaksi)
def jumlah_sub_total(id_transaksi: int) -> int:

    total: int = 0
    detail_transaksi: tipe_detail = ambil_detail_transaksi(id_transaksi)
    for id in detail_transaksi:
        total += detail_transaksi[id]["sub_total"]
    return total


# Menjumlahkan persen per kategori perhitungan untuk satu kategori penyajian
# Hasil: {id_kategori_perhitungan: total persen}, contoh {1: 61.12, 2: 20.0}
def ambil_persen_per_perhitungan(id_kategori_penyajian: int) -> tuple[dict[int, float], str]:

    # Relasi penyajian -> persentase diambil dari modul Persentase Penyajian
    relasi, pesan = penyajian_core.cari_persentase_penyajian_penyajian(id_kategori_penyajian)
    if not relasi:
        return {}, pesan

    hasil: dict[int, float] = {}
    for info in relasi.values():
        # Nilai persen diambil dari modul Kategori Persentase
        id_persentase: int = int(info["id_kategori_persentase"])
        if id_persentase not in persentase_core.kategori_persentase:
            return {}, f"Kategori persentase dengan ID {id_persentase} tidak ditemukan."
        data = persentase_core.kategori_persentase[id_persentase]
        id_perhitungan: int = int(data["id_kategori_perhitungan"])
        hasil[id_perhitungan] = hasil.get(id_perhitungan, 0) + float(data["persen"])
    return hasil, "Data ditemukan."


# Menghitung harga jual satu hidangan sesuai jenis penyajian
def hitung_harga_jual(id_hidangan: int, id_kategori_penyajian: int) -> tuple[int | None, str]:

    # Data hidangan diambil dari modul Hidangan
    hidangan, pesan_hidangan = hidangan_core.cari_hidangan_id(id_hidangan)
    if not hidangan:
        return None, pesan_hidangan

    # Hidangan yang tidak aktif tidak boleh dijual
    if not hidangan.get("active", True):
        return None, "Hidangan sedang tidak aktif."

    # Persentase per kategori perhitungan diambil dari modul Persentase Penyajian
    persen, pesan_persen = ambil_persen_per_perhitungan(id_kategori_penyajian)
    if not persen:
        return None, pesan_persen

    try:
        harga_dasar: float = float(hidangan["harga_dasar"])
        # Kategori perhitungan 1 = Harga Dasar (profit + tenaga kerja + operasional)
        persen_dasar: float = persen.get(1, 0)
        # Kategori perhitungan 2 = Markup Channel (komisi order online)
        persen_channel: float = persen.get(2, 0)
        harga: float = harga_dasar * (1 + persen_dasar / 100) * (1 + persen_channel / 100)
    except (KeyError, TypeError, ValueError):
        return None, "Data hidangan atau persentase tidak lengkap."

    # Pembulatan seperti ROUND di Excel (setengah dibulatkan ke atas)
    return math.floor(harga + 0.5), "Harga jual berhasil dihitung."


# Menambahkan detail transaksi baru yang diterima dari view
def tambah_detail(id_transaksi: int, id_kategori_penyajian: int, id_hidangan: int, qty: int) -> tuple[bool, str]:

    # Validasi 1: ID transaksi dan jumlah harus lebih dari 0
    if id_transaksi <= 0:
        return False, "Gagal Tambah: ID transaksi harus lebih dari 0"
    if qty <= 0:
        return False, "Gagal Tambah: Jumlah harus lebih dari 0"

    # Validasi 2: Hidangan yang sama tidak boleh dobel di satu transaksi
    for info in daftar_detail.values():
        if info["id_transaksi"] == id_transaksi and info["id_hidangan"] == id_hidangan:
            return False, "Gagal Tambah: Hidangan sudah ada di transaksi ini, gunakan menu ubah jumlah"

    # Validasi 3: Harga jual harus berhasil dihitung
    harga_jual, pesan = hitung_harga_jual(id_hidangan, id_kategori_penyajian)
    if harga_jual is None:
        return False, f"Gagal Tambah: {pesan}"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_detail:
        id_baru: int = 1
    else:
        semua_id = daftar_detail.keys()
        id_terbesar: int = max(semua_id)
        id_baru: int = id_terbesar + 1

    # Data baru ditambahkan ke daftar
    daftar_detail[id_baru] = {
        "id_transaksi": id_transaksi,
        "id_hidangan": id_hidangan,
        "harga_jual": harga_jual,
        "qty": qty,
        "sub_total": harga_jual * qty,
    }

    # Perbarui file json
    if not simpan_data(daftar_detail):
        del daftar_detail[id_baru]
        return False, "Gagal Tambah: Data tidak bisa disimpan ke file JSON"

    return True, f"Detail transaksi berhasil ditambahkan dengan ID {id_baru}."


# Mengubah jumlah pesanan dari data yang diterima view
def ubah_qty_detail(id_detail: int, qty_baru: int) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_detail not in daftar_detail:
        return False, f"Gagal Ubah: Detail transaksi dengan ID {id_detail} tidak ditemukan"

    # Validasi 2: Jumlah harus lebih dari 0
    if qty_baru <= 0:
        return False, "Gagal Ubah: Jumlah harus lebih dari 0"

    # Harga jual tetap, hanya jumlah dan sub total yang dihitung ulang
    data_lama: tipe_rincian = daftar_detail[id_detail].copy()
    daftar_detail[id_detail]["qty"] = qty_baru
    daftar_detail[id_detail]["sub_total"] = daftar_detail[id_detail]["harga_jual"] * qty_baru

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_detail):
        daftar_detail[id_detail] = data_lama
        return False, "Gagal Ubah: Data tidak bisa disimpan ke file JSON"

    return True, f"Detail transaksi dengan ID {id_detail} berhasil diperbarui."


# Menghapus satu detail transaksi berdasarkan ID detail
def hapus_detail(id_detail: int) -> tuple[bool, str]:

    # Validasi: ID harus ada di dalam daftar
    if id_detail not in daftar_detail:
        return False, f"Gagal Hapus: Detail transaksi dengan ID {id_detail} tidak ditemukan."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_detail[id_detail]
    del daftar_detail[id_detail]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_detail):
        daftar_detail[id_detail] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"Detail transaksi ID({id_detail}) berhasil dihapus."
