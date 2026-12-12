import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str]
tipe_perhitungan = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/kategori_perhitungan.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_perhitungan) -> bool:

    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            # Konversi dictionary ke json (key int otomatis menjadi string)
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


# Memuat data dari file JSON
def muat_data() -> tipe_perhitungan:

    # Jika file data/kategori_perhitungan.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json, jika isinya rusak maka dianggap kosong
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data_mentah: dict[str, tipe_rincian] = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}

    hasil: tipe_perhitungan = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        try:
            hasil[int(id_str)] = data_mentah[id_str]
        except ValueError:
            continue
    return hasil


# Variable yang berisi daftar kategori perhitungan -> dimuat dari file json
daftar_perhitungan: tipe_perhitungan = muat_data()


# Mengambil semua data kategori perhitungan untuk ditampilkan ke view
def ambil_semua_perhitungan() -> tipe_perhitungan:
    return daftar_perhitungan


# Mengecek apakah ID terdaftar, dipakai modul lain (Kategori Persentase)
def id_ada(id_perhitungan: int) -> bool:
    return id_perhitungan in daftar_perhitungan


# Mengembalikan data tertentu ke view berdasarkan ID
def cari_perhitungan_id(id_perhitungan: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_perhitungan not in daftar_perhitungan:
        return None, f"Kategori perhitungan dengan ID {id_perhitungan} tidak ditemukan."
    else:
        return daftar_perhitungan[id_perhitungan], "Data ditemukan."


# Mengembalikan data tertentu ke view berdasarkan keterangan
def cari_perhitungan_nama(keterangan: str) -> tuple[tipe_perhitungan, str]:

    hasil: tipe_perhitungan = {}

    # Menghilangkan spasi lebih di awal atau akhir teks
    kata_bersih: str = keterangan.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian berdasarkan keterangan
    for id in daftar_perhitungan:
        info: tipe_rincian = daftar_perhitungan[id]
        nama: str = info["keterangan"]
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Kategori perhitungan dengan keterangan {keterangan} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menghitung jumlah kategori persentase yang memakai kategori perhitungan ini
# (modul kategori_persentase dimuat saat dibutuhkan saja; jika belum ada, dianggap 0)
def hitung_persentase(id_perhitungan: int) -> int:
    try:
        from kategori_persentase import core as core_persentase
    except ImportError:
        return 0

    jumlah: int = 0
    for info in core_persentase.kategori_persentase.values():
        if info["id_kategori_perhitungan"] == id_perhitungan:
            jumlah += 1
    return jumlah


# Menambahkan data baru yang diterima dari view
def tambah_perhitungan(keterangan: str) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks
    nama_bersih: str = keterangan.strip()

    # Validasi 1: Keterangan tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Tambah: Keterangan tidak boleh kosong"

    # Validasi 2: Keterangan tidak boleh sama
    for info in daftar_perhitungan.values():
        nama_ada: str = info["keterangan"].lower()
        if nama_ada == nama_bersih.lower():
            return False, f"Gagal Tambah: Kategori perhitungan {nama_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_perhitungan:
        id_baru: int = 1
    else:
        semua_id = daftar_perhitungan.keys()
        id_terbesar: int = max(semua_id)
        id_baru: int = id_terbesar + 1

    # Data baru ditambahkan ke daftar
    daftar_perhitungan[id_baru] = {"keterangan": nama_bersih}

    # Perbarui file json
    if not simpan_data(daftar_perhitungan):
        del daftar_perhitungan[id_baru]
        return False, "Gagal Tambah: Data tidak bisa disimpan ke file JSON"

    return True, f"Kategori perhitungan {nama_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data dari data yang diterima view
def ubah_perhitungan(id_perhitungan: int, keterangan_baru: str) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_perhitungan not in daftar_perhitungan:
        return False, f"Gagal Ubah: Kategori perhitungan dengan ID {id_perhitungan} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks
    nama_bersih: str = keterangan_baru.strip()

    # Validasi 2: Keterangan baru tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Ubah: Keterangan tidak boleh kosong."

    # Validasi 3: Periksa apakah keterangan baru sudah dipakai
    for id in daftar_perhitungan:
        if id != id_perhitungan:
            nama_ada: str = daftar_perhitungan[id]["keterangan"].lower()
            if nama_ada == nama_bersih.lower():
                return False, f"Gagal Ubah: Keterangan {nama_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    keterangan_lama: str = daftar_perhitungan[id_perhitungan]["keterangan"]
    daftar_perhitungan[id_perhitungan]["keterangan"] = nama_bersih

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_perhitungan):
        daftar_perhitungan[id_perhitungan]["keterangan"] = keterangan_lama
        return False, "Gagal Ubah: Data tidak bisa disimpan ke file JSON"

    return True, f"Kategori perhitungan dengan ID {id_perhitungan} berhasil diperbarui."


def hapus_perhitungan(id_perhitungan: int) -> tuple[bool, str]:
    # Validasi: ID harus ada di dalam daftar
    if id_perhitungan not in daftar_perhitungan:
        return False, f"Gagal Hapus: Kategori perhitungan dengan ID {id_perhitungan} tidak ditemukan."

    # Validasi: Kategori perhitungan yang masih dipakai kategori persentase tidak boleh dihapus
    jumlah_persentase: int = hitung_persentase(id_perhitungan)
    if jumlah_persentase > 0:
        return False, f"Gagal Hapus: Kategori perhitungan masih dipakai oleh {jumlah_persentase} kategori persentase."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_perhitungan[id_perhitungan]
    nama_terhapus: str = info["keterangan"]
    del daftar_perhitungan[id_perhitungan]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_perhitungan):
        daftar_perhitungan[id_perhitungan] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"Kategori perhitungan {nama_terhapus} ID({id_perhitungan}) berhasil dihapus."
