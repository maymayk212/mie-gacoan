import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | bool]
tipe_kategori = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/kategori.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_kategori) -> bool:

    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            # Konversi dictionary ke json (key int otomatis menjadi string)
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


# Memuat data dari file JSON
def muat_data() -> tipe_kategori:

    # Jika file data/kategori.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json, jika isinya rusak maka dianggap kosong
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data_mentah: dict[str, tipe_rincian] = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}

    hasil: tipe_kategori = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        try:
            hasil[int(id_str)] = data_mentah[id_str]
        except ValueError:
            continue
    return hasil


# Variable yang berisi daftar kategori -> dimuat dari file json
daftar_kategori: tipe_kategori = muat_data()


# Mengambil semua data kategori untuk ditampilkan ke view
def ambil_semua_kategori() -> tipe_kategori:
    return daftar_kategori


# Mengecek apakah ID terdaftar, dipakai modul lain
def id_ada(id_data: int) -> bool:
    return id_data in daftar_kategori


# Mengembalikan data tertentu ke view berdasarkan ID
def cari_kategori_id(id_data: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_data not in daftar_kategori:
        return None, f"Kategori dengan ID {id_data} tidak ditemukan."
    else:
        return daftar_kategori[id_data], "Data ditemukan."


# Mengembalikan data tertentu ke view berdasarkan nama kategori
def cari_kategori_nama(kata: str) -> tuple[tipe_kategori, str]:

    hasil: tipe_kategori = {}

    # Menghilangkan spasi lebih di awal atau akhir teks
    kata_bersih: str = kata.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian berdasarkan nama kategori
    for id in daftar_kategori:
        info: tipe_rincian = daftar_kategori[id]
        nama: str = info["nama_kategori"]
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Kategori dengan nama kategori {kata} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menghitung jumlah hidangan yang memakai kategori ini
# (modul hidangan dimuat saat dibutuhkan saja, supaya tidak saling mengimpor)
def hitung_hidangan(id_kategori: int) -> int:
    from hidangan import core as core_hidangan

    jumlah: int = 0
    for info in core_hidangan.ambil_semua_hidangan().values():
        if info["id_kategori"] == id_kategori:
            jumlah += 1
    return jumlah



# Memeriksa semua aturan data, mengembalikan pesan kesalahan ("" jika semua benar)
# id_sendiri diisi None saat tambah, dan diisi ID data saat ubah
def periksa_kategori(id_sendiri: int | None, nama_kategori: str, is_hidangan: bool) -> str:

    # Validasi 1: Nama kategori tidak boleh kosong
    if not nama_kategori:
        return "Nama kategori tidak boleh kosong"

    # Validasi 2: Nama kategori tidak boleh sama dengan data lain
    for id in daftar_kategori:
        if id != id_sendiri:
            nama_ada: str = daftar_kategori[id]["nama_kategori"].lower()
            if nama_ada == nama_kategori.lower():
                return f"Kategori {nama_kategori} sudah terdaftar dengan ID {id}"

    # Validasi 3: Kategori yang dipakai hidangan tidak boleh dijadikan bukan hidangan
    if id_sendiri is not None and not is_hidangan:
        jumlah: int = hitung_hidangan(id_sendiri)
        if jumlah > 0:
            return f"Kategori masih dipakai {jumlah} hidangan, harus tetap kategori hidangan"

    return ""


# Menambahkan data baru yang diterima dari view
def tambah_kategori(nama_kategori: str, is_hidangan: bool) -> tuple[bool, str]:
    nama_kategori = nama_kategori.strip()

    # Memeriksa semua aturan sebelum data disimpan
    pesan_salah: str = periksa_kategori(None, nama_kategori, is_hidangan)
    if pesan_salah:
        return False, f"Gagal Tambah: {pesan_salah}"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_kategori:
        id_baru: int = 1
    else:
        semua_id = daftar_kategori.keys()
        id_terbesar: int = max(semua_id)
        id_baru: int = id_terbesar + 1

    # Data baru ditambahkan ke daftar
    daftar_kategori[id_baru] = {"nama_kategori": nama_kategori, "is_hidangan": is_hidangan}

    # Perbarui file json
    if not simpan_data(daftar_kategori):
        del daftar_kategori[id_baru]
        return False, "Gagal Tambah: Data tidak bisa disimpan ke file JSON"

    nama_data: str = nama_kategori
    return True, f"Kategori {nama_data} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data dari data yang diterima view
def ubah_kategori(id_data: int, nama_kategori: str, is_hidangan: bool) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_data not in daftar_kategori:
        return False, f"Gagal Ubah: Kategori dengan ID {id_data} tidak ditemukan"
    nama_kategori = nama_kategori.strip()

    # Validasi 2 dan seterusnya: aturan data
    pesan_salah: str = periksa_kategori(id_data, nama_kategori, is_hidangan)
    if pesan_salah:
        return False, f"Gagal Ubah: {pesan_salah}"

    # Simpan perubahan setelah semua validasi lolos
    data_lama: tipe_rincian = daftar_kategori[id_data]
    daftar_kategori[id_data] = {"nama_kategori": nama_kategori, "is_hidangan": is_hidangan}

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_kategori):
        daftar_kategori[id_data] = data_lama
        return False, "Gagal Ubah: Data tidak bisa disimpan ke file JSON"

    return True, f"Kategori dengan ID {id_data} berhasil diperbarui."


def hapus_kategori(id_data: int) -> tuple[bool, str]:
    # Validasi: ID harus ada di dalam daftar
    if id_data not in daftar_kategori:
        return False, f"Gagal Hapus: Kategori dengan ID {id_data} tidak ditemukan."

    # Validasi: Kategori yang masih dipakai hidangan tidak boleh dihapus
    jumlah_hidangan: int = hitung_hidangan(id_data)
    if jumlah_hidangan > 0:
        return False, f"Gagal Hapus: Kategori masih dipakai oleh {jumlah_hidangan} hidangan."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_kategori[id_data]
    nama_terhapus: str = info["nama_kategori"]
    del daftar_kategori[id_data]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_kategori):
        daftar_kategori[id_data] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"Kategori {nama_terhapus} ID({id_data}) berhasil dihapus."
