import json
import os

from kategori import core as kategori_core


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
            json.dump(data, file, indent=4, ensure_ascii=False)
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


# Mengecek apakah ID terdaftar, dipakai modul lain (misal Transaksi Detail)
def id_ada(id_hidangan: int) -> bool:
    return id_hidangan in daftar_hidangan


# Mengambil nama kategori dari modul Kategori untuk ditampilkan ke view
def ambil_nama_kategori(id_kategori: int) -> str:

    info, pesan = kategori_core.cari_kategori_id(id_kategori)
    if not info:
        return "-"
    return str(info["nama_kategori"])


# Mengambil daftar kategori yang boleh dipilih untuk hidangan (is_hidangan = True)
def ambil_kategori_hidangan() -> dict[int, str]:

    hasil: dict[int, str] = {}
    semua = kategori_core.ambil_semua_kategori()
    for id in semua:
        if semua[id]["is_hidangan"]:
            hasil[id] = str(semua[id]["nama_kategori"])
    return hasil


# Mengembalikan data hidangan tertentu ke view berdasarkan ID
def cari_hidangan_id(id_hidangan: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_hidangan not in daftar_hidangan:
        return None, f"Hidangan dengan ID {id_hidangan} tidak ditemukan."
    else:
        return daftar_hidangan[id_hidangan], "Data ditemukan."


# Mengembalikan data hidangan tertentu ke view berdasarkan nama
def cari_hidangan_nama(nama_hidangan: str) -> tuple[tipe_hidangan, str]:

    hasil: tipe_hidangan = {}

    # Menghilangkan spasi lebih di awal atau akhir teks
    kata_bersih: str = nama_hidangan.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian hidangan berdasarkan nama
    for id in daftar_hidangan:
        info: tipe_rincian = daftar_hidangan[id]
        nama: str = str(info["nama_hidangan"])
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Hidangan dengan nama {nama_hidangan} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Memeriksa semua aturan data, mengembalikan pesan kesalahan ("" jika semua benar)
# id_sendiri diisi None saat tambah, dan diisi ID data saat ubah
def periksa_hidangan(id_sendiri: int | None, id_kategori: int, nama_hidangan: str, harga_dasar: int) -> str:

    # Validasi 1: Nama hidangan tidak boleh kosong
    if not nama_hidangan:
        return "Nama hidangan tidak boleh kosong"

    # Validasi 2: Nama hidangan tidak boleh sama dengan data lain
    for id in daftar_hidangan:
        if id != id_sendiri:
            nama_ada: str = str(daftar_hidangan[id]["nama_hidangan"]).lower()
            if nama_ada == nama_hidangan.lower():
                return f"Hidangan {nama_hidangan} sudah terdaftar dengan ID {id}"

    # Validasi 3: Kategori harus ada dan merupakan kategori hidangan
    kategori, pesan_kategori = kategori_core.cari_kategori_id(id_kategori)
    if not kategori:
        return pesan_kategori
    if not kategori["is_hidangan"]:
        return f"Kategori {kategori['nama_kategori']} bukan kategori hidangan"

    # Validasi 4: Harga dasar harus lebih dari 0
    if harga_dasar <= 0:
        return "Harga dasar harus lebih dari 0"

    return ""


# Menambahkan data hidangan baru yang diterima dari view
def tambah_hidangan(
    id_kategori: int,
    nama_hidangan: str,
    deskripsi: str,
    harga_dasar: int,
    recommended: bool,
    best_seller: bool,
    active: bool,
) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks
    nama_bersih: str = nama_hidangan.strip()
    deskripsi_bersih: str = deskripsi.strip()

    # Memeriksa semua aturan sebelum data disimpan
    pesan_salah: str = periksa_hidangan(None, id_kategori, nama_bersih, harga_dasar)
    if pesan_salah:
        return False, f"Gagal Tambah: {pesan_salah}"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_hidangan:
        id_baru: int = 1
    else:
        semua_id = daftar_hidangan.keys()
        id_terbesar: int = max(semua_id)
        id_baru: int = id_terbesar + 1

    # Data baru ditambahkan ke daftar hidangan
    daftar_hidangan[id_baru] = {
        "id_kategori": id_kategori,
        "nama_hidangan": nama_bersih,
        "deskripsi": deskripsi_bersih,
        "harga_dasar": harga_dasar,
        "recommended": recommended,
        "best_seller": best_seller,
        "active": active,
    }

    # Perbarui file json, jika gagal data dibatalkan
    if not simpan_data(daftar_hidangan):
        del daftar_hidangan[id_baru]
        return False, "Gagal Tambah: Data tidak bisa disimpan ke file JSON"

    return True, f"Hidangan {nama_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data hidangan dari data yang diterima view
def ubah_hidangan(
    id_hidangan: int,
    id_kategori: int,
    nama_baru: str,
    deskripsi_baru: str,
    harga_dasar_baru: int,
    recommended_baru: bool,
    best_seller_baru: bool,
    active_baru: bool,
) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_hidangan not in daftar_hidangan:
        return False, f"Gagal Ubah: Hidangan dengan ID {id_hidangan} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks
    nama_bersih: str = nama_baru.strip()
    deskripsi_bersih: str = deskripsi_baru.strip()

    # Validasi 2 dan seterusnya: aturan data
    pesan_salah: str = periksa_hidangan(id_hidangan, id_kategori, nama_bersih, harga_dasar_baru)
    if pesan_salah:
        return False, f"Gagal Ubah: {pesan_salah}"

    # Simpan perubahan setelah semua validasi lolos
    data_lama: tipe_rincian = daftar_hidangan[id_hidangan]
    daftar_hidangan[id_hidangan] = {
        "id_kategori": id_kategori,
        "nama_hidangan": nama_bersih,
        "deskripsi": deskripsi_bersih,
        "harga_dasar": harga_dasar_baru,
        "recommended": recommended_baru,
        "best_seller": best_seller_baru,
        "active": active_baru,
    }

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_hidangan):
        daftar_hidangan[id_hidangan] = data_lama
        return False, "Gagal Ubah: Data tidak bisa disimpan ke file JSON"

    return True, f"Hidangan dengan ID {id_hidangan} berhasil diperbarui."


# Menghapus data hidangan berdasarkan ID
def hapus_hidangan(id_hidangan: int) -> tuple[bool, str]:

    # Validasi: ID harus ada di dalam daftar
    if id_hidangan not in daftar_hidangan:
        return False, f"Gagal Hapus: Hidangan dengan ID {id_hidangan} tidak ditemukan."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_hidangan[id_hidangan]
    nama_terhapus: str = str(info["nama_hidangan"])
    del daftar_hidangan[id_hidangan]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_hidangan):
        daftar_hidangan[id_hidangan] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"Hidangan {nama_terhapus} ID({id_hidangan}) berhasil dihapus."
# Modul hidangan: logika tambah, ubah, hapus, dan cari data
