import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | float]
tipe_metode_pembayaran = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/metode_pembayaran.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_metode_pembayaran) -> bool:

    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            # Konversi dictionary ke json (key int otomatis menjadi string)
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


# Memuat data dari file JSON
def muat_data() -> tipe_metode_pembayaran:

    # Jika file data/metode_pembayaran.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json, jika isinya rusak maka dianggap kosong
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data_mentah: dict[str, tipe_rincian] = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}

    hasil: tipe_metode_pembayaran = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        try:
            hasil[int(id_str)] = data_mentah[id_str]
        except ValueError:
            continue
    return hasil


# Variable yang berisi daftar metode pembayaran -> dimuat dari file json
daftar_metode_pembayaran: tipe_metode_pembayaran = muat_data()


# Mengambil semua data metode pembayaran untuk ditampilkan ke view
def ambil_semua_metode_pembayaran() -> tipe_metode_pembayaran:
    return daftar_metode_pembayaran


# Mengecek apakah ID terdaftar, dipakai modul lain
def id_ada(id_data: int) -> bool:
    return id_data in daftar_metode_pembayaran


# Mengembalikan data tertentu ke view berdasarkan ID
def cari_metode_pembayaran_id(id_data: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_data not in daftar_metode_pembayaran:
        return None, f"Metode Pembayaran dengan ID {id_data} tidak ditemukan."
    else:
        return daftar_metode_pembayaran[id_data], "Data ditemukan."


# Mengembalikan data tertentu ke view berdasarkan keterangan
def cari_metode_pembayaran_nama(kata: str) -> tuple[tipe_metode_pembayaran, str]:

    hasil: tipe_metode_pembayaran = {}

    # Menghilangkan spasi lebih di awal atau akhir teks
    kata_bersih: str = kata.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian berdasarkan keterangan
    for id in daftar_metode_pembayaran:
        info: tipe_rincian = daftar_metode_pembayaran[id]
        nama: str = info["keterangan"]
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Metode Pembayaran dengan keterangan {kata} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."



# Memeriksa semua aturan data, mengembalikan pesan kesalahan ("" jika semua benar)
# id_sendiri diisi None saat tambah, dan diisi ID data saat ubah
def periksa_metode_pembayaran(id_sendiri: int | None, keterangan: str, beban_persen: float) -> str:

    # Validasi 1: Keterangan tidak boleh kosong
    if not keterangan:
        return "Keterangan tidak boleh kosong"

    # Validasi 2: Keterangan tidak boleh sama dengan data lain
    for id in daftar_metode_pembayaran:
        if id != id_sendiri:
            nama_ada: str = daftar_metode_pembayaran[id]["keterangan"].lower()
            if nama_ada == keterangan.lower():
                return f"Metode pembayaran {keterangan} sudah terdaftar dengan ID {id}"

    # Validasi 3: Beban persen harus antara 0 sampai 100
    if beban_persen < 0 or beban_persen > 100:
        return "Beban persen harus antara 0 sampai 100"

    return ""


# Menambahkan data baru yang diterima dari view
def tambah_metode_pembayaran(keterangan: str, beban_persen: float) -> tuple[bool, str]:
    keterangan = keterangan.strip()

    # Memeriksa semua aturan sebelum data disimpan
    pesan_salah: str = periksa_metode_pembayaran(None, keterangan, beban_persen)
    if pesan_salah:
        return False, f"Gagal Tambah: {pesan_salah}"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_metode_pembayaran:
        id_baru: int = 1
    else:
        semua_id = daftar_metode_pembayaran.keys()
        id_terbesar: int = max(semua_id)
        id_baru: int = id_terbesar + 1

    # Data baru ditambahkan ke daftar
    daftar_metode_pembayaran[id_baru] = {"keterangan": keterangan, "beban_persen": beban_persen}

    # Perbarui file json
    if not simpan_data(daftar_metode_pembayaran):
        del daftar_metode_pembayaran[id_baru]
        return False, "Gagal Tambah: Data tidak bisa disimpan ke file JSON"

    nama_data: str = keterangan
    return True, f"Metode Pembayaran {nama_data} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data dari data yang diterima view
def ubah_metode_pembayaran(id_data: int, keterangan: str, beban_persen: float) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_data not in daftar_metode_pembayaran:
        return False, f"Gagal Ubah: Metode Pembayaran dengan ID {id_data} tidak ditemukan"
    keterangan = keterangan.strip()

    # Validasi 2 dan seterusnya: aturan data
    pesan_salah: str = periksa_metode_pembayaran(id_data, keterangan, beban_persen)
    if pesan_salah:
        return False, f"Gagal Ubah: {pesan_salah}"

    # Simpan perubahan setelah semua validasi lolos
    data_lama: tipe_rincian = daftar_metode_pembayaran[id_data]
    daftar_metode_pembayaran[id_data] = {"keterangan": keterangan, "beban_persen": beban_persen}

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_metode_pembayaran):
        daftar_metode_pembayaran[id_data] = data_lama
        return False, "Gagal Ubah: Data tidak bisa disimpan ke file JSON"

    return True, f"Metode Pembayaran dengan ID {id_data} berhasil diperbarui."


def hapus_metode_pembayaran(id_data: int) -> tuple[bool, str]:
    # Validasi: ID harus ada di dalam daftar
    if id_data not in daftar_metode_pembayaran:
        return False, f"Gagal Hapus: Metode Pembayaran dengan ID {id_data} tidak ditemukan."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_metode_pembayaran[id_data]
    nama_terhapus: str = info["keterangan"]
    del daftar_metode_pembayaran[id_data]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_metode_pembayaran):
        daftar_metode_pembayaran[id_data] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"Metode Pembayaran {nama_terhapus} ID({id_data}) berhasil dihapus."
