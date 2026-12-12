import json
import os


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
