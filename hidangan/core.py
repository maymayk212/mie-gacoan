import json
import os
from kategori import core as core_kategori


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, int | str | bool]
tipe_hidangan = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/hidangan.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_hidangan) -> bool:

    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            # Konversi dictionary ke json (key int otomatis menjadi string)
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


# Memuat data dari file JSON
def muat_data() -> tipe_hidangan:

    # Jika file data/hidangan.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json, jika isinya rusak maka dianggap kosong
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data_mentah: dict[str, tipe_rincian] = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}

    hasil: tipe_hidangan = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        try:
            hasil[int(id_str)] = data_mentah[id_str]
        except ValueError:
            continue
    return hasil


# Variable yang berisi daftar hidangan -> dimuat dari file json
daftar_hidangan: tipe_hidangan = muat_data()


# Mengambil semua data hidangan untuk ditampilkan ke view
def ambil_semua_hidangan() -> tipe_hidangan:
    return daftar_hidangan


# Mengecek apakah ID terdaftar, dipakai modul lain
def id_ada(id_data: int) -> bool:
    return id_data in daftar_hidangan


# Mengembalikan data tertentu ke view berdasarkan ID
def cari_hidangan_id(id_data: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_data not in daftar_hidangan:
        return None, f"Hidangan dengan ID {id_data} tidak ditemukan."
    else:
        return daftar_hidangan[id_data], "Data ditemukan."


# Mengembalikan data tertentu ke view berdasarkan nama hidangan
def cari_hidangan_nama(kata: str) -> tuple[tipe_hidangan, str]:

    hasil: tipe_hidangan = {}

    # Menghilangkan spasi lebih di awal atau akhir teks
    kata_bersih: str = kata.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian berdasarkan nama hidangan
    for id in daftar_hidangan:
        info: tipe_rincian = daftar_hidangan[id]
        nama: str = info["nama_hidangan"]
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Hidangan dengan nama hidangan {kata} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."



# Memeriksa semua aturan data, mengembalikan pesan kesalahan ("" jika semua benar)
# id_sendiri diisi None saat tambah, dan diisi ID data saat ubah
def periksa_hidangan(id_sendiri: int | None, id_kategori: int, nama_hidangan: str, deskripsi: str, harga_dasar: int,
                 recommended: bool, best_seller: bool, active: bool) -> str:

    # Validasi 1: Nama hidangan tidak boleh kosong
    if not nama_hidangan:
        return "Nama hidangan tidak boleh kosong"

    # Validasi 2: Nama hidangan tidak boleh sama dengan data lain
    for id in daftar_hidangan:
        if id != id_sendiri:
            nama_ada: str = daftar_hidangan[id]["nama_hidangan"].lower()
            if nama_ada == nama_hidangan.lower():
                return f"Hidangan {nama_hidangan} sudah terdaftar dengan ID {id}"

    # Validasi 3: Kategori harus ada dan merupakan kategori hidangan
    kategori, pesan_kategori = core_kategori.cari_kategori_id(id_kategori)
    if not kategori:
        return pesan_kategori
    if not kategori["is_hidangan"]:
        return f"Kategori {kategori['nama_kategori']} bukan kategori hidangan"

    # Validasi 4: Harga dasar harus lebih dari 0
    if harga_dasar <= 0:
        return "Harga dasar harus lebih dari 0"

    return ""


# Menambahkan data baru yang diterima dari view
def tambah_hidangan(id_kategori: int, nama_hidangan: str, deskripsi: str, harga_dasar: int,
                 recommended: bool, best_seller: bool, active: bool) -> tuple[bool, str]:
    nama_hidangan = nama_hidangan.strip()
    deskripsi = deskripsi.strip()

    # Memeriksa semua aturan sebelum data disimpan
    pesan_salah: str = periksa_hidangan(None, id_kategori, nama_hidangan, deskripsi, harga_dasar, recommended, best_seller, active)
    if pesan_salah:
        return False, f"Gagal Tambah: {pesan_salah}"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_hidangan:
        id_baru: int = 1
    else:
        semua_id = daftar_hidangan.keys()
        id_terbesar: int = max(semua_id)
        id_baru: int = id_terbesar + 1

    # Data baru ditambahkan ke daftar
    daftar_hidangan[id_baru] = {
        "id_kategori": id_kategori,
        "nama_hidangan": nama_hidangan,
        "deskripsi": deskripsi,
        "harga_dasar": harga_dasar,
        "recommended": recommended,
        "best_seller": best_seller,
        "active": active,
    }

    # Perbarui file json
    if not simpan_data(daftar_hidangan):
        del daftar_hidangan[id_baru]
        return False, "Gagal Tambah: Data tidak bisa disimpan ke file JSON"

    nama_data: str = nama_hidangan
    return True, f"Hidangan {nama_data} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data dari data yang diterima view
def ubah_hidangan(id_data: int, id_kategori: int, nama_hidangan: str, deskripsi: str, harga_dasar: int,
                 recommended: bool, best_seller: bool, active: bool) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_data not in daftar_hidangan:
        return False, f"Gagal Ubah: Hidangan dengan ID {id_data} tidak ditemukan"
    nama_hidangan = nama_hidangan.strip()
    deskripsi = deskripsi.strip()

    # Validasi 2 dan seterusnya: aturan data
    pesan_salah: str = periksa_hidangan(id_data, id_kategori, nama_hidangan, deskripsi, harga_dasar, recommended, best_seller, active)
    if pesan_salah:
        return False, f"Gagal Ubah: {pesan_salah}"

    # Simpan perubahan setelah semua validasi lolos
    data_lama: tipe_rincian = daftar_hidangan[id_data]
    daftar_hidangan[id_data] = {
        "id_kategori": id_kategori,
        "nama_hidangan": nama_hidangan,
        "deskripsi": deskripsi,
        "harga_dasar": harga_dasar,
        "recommended": recommended,
        "best_seller": best_seller,
        "active": active,
    }

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_hidangan):
        daftar_hidangan[id_data] = data_lama
        return False, "Gagal Ubah: Data tidak bisa disimpan ke file JSON"

    return True, f"Hidangan dengan ID {id_data} berhasil diperbarui."


def hapus_hidangan(id_data: int) -> tuple[bool, str]:
    # Validasi: ID harus ada di dalam daftar
    if id_data not in daftar_hidangan:
        return False, f"Gagal Hapus: Hidangan dengan ID {id_data} tidak ditemukan."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_hidangan[id_data]
    nama_terhapus: str = info["nama_hidangan"]
    del daftar_hidangan[id_data]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_hidangan):
        daftar_hidangan[id_data] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"Hidangan {nama_terhapus} ID({id_data}) berhasil dihapus."
