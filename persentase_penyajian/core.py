import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, int]
tipe_persentase_penyajian = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/persentase_penyajian.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_persentase_penyajian) -> bool:

    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            # Konversi dictionary ke json (key int otomatis menjadi string)
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


# Memuat data dari file JSON
def muat_data() -> tipe_persentase_penyajian:

    # Jika file data/persentase_penyajian.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json, jika isinya rusak maka dianggap kosong
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data_mentah: dict[str, tipe_rincian] = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}

    hasil: tipe_persentase_penyajian = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        try:
            hasil[int(id_str)] = data_mentah[id_str]
        except ValueError:
            continue
    return hasil


# Variable yang berisi daftar persentase penyajian -> dimuat dari file json
daftar_persentase_penyajian: tipe_persentase_penyajian = muat_data()


# Mengambil semua data persentase penyajian untuk ditampilkan ke view
def ambil_semua_persentase_penyajian() -> tipe_persentase_penyajian:
    return daftar_persentase_penyajian


# Mengecek apakah ID terdaftar, dipakai modul lain
def id_ada(id_data: int) -> bool:
    return id_data in daftar_persentase_penyajian


# Mengembalikan data tertentu ke view berdasarkan ID
def cari_persentase_penyajian_id(id_data: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_data not in daftar_persentase_penyajian:
        return None, f"Persentase Penyajian dengan ID {id_data} tidak ditemukan."
    else:
        return daftar_persentase_penyajian[id_data], "Data ditemukan."


# Mengembalikan semua baris milik satu kategori penyajian (contoh: semua komponen Dine In)
def cari_persentase_penyajian_penyajian(id_penyajian: int) -> tuple[tipe_persentase_penyajian, str]:

    hasil: tipe_persentase_penyajian = {}

    # Pencarian berdasarkan ID kategori penyajian
    for id in daftar_persentase_penyajian:
        info: tipe_rincian = daftar_persentase_penyajian[id]
        if info["id_kategori_penyajian"] == id_penyajian:
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Persentase penyajian untuk kategori penyajian {id_penyajian} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Mengecek ID kategori penyajian (tabel milik modul kategori_penyajian)
# Modul itu dimuat saat dibutuhkan saja; jika belum ada, pengecekan dilewati
def penyajian_ada(id_penyajian: int) -> bool:
    try:
        from kategori_penyajian import core as core_penyajian
    except ImportError:
        return True

    if hasattr(core_penyajian, "id_ada"):
        return core_penyajian.id_ada(id_penyajian)
    return id_penyajian in core_penyajian.kategori_penyajian


# Mengecek ID kategori persentase (tabel milik modul kategori_persentase)
# Jika modulnya belum ada, pengecekan dilewati
def persentase_ada(id_persentase: int) -> bool:
    try:
        from kategori_persentase import core as core_persentase
    except ImportError:
        return True

    if hasattr(core_persentase, "id_ada"):
        return core_persentase.id_ada(id_persentase)
    return id_persentase in core_persentase.kategori_persentase



# Memeriksa semua aturan data, mengembalikan pesan kesalahan ("" jika semua benar)
# id_sendiri diisi None saat tambah, dan diisi ID data saat ubah
def periksa_persentase_penyajian(id_sendiri: int | None, id_kategori_penyajian: int, id_kategori_persentase: int) -> str:

    # Validasi 1: Kategori penyajian harus terdaftar
    if not penyajian_ada(id_kategori_penyajian):
        return f"Kategori penyajian dengan ID {id_kategori_penyajian} tidak ditemukan"

    # Validasi 2: Kategori persentase harus terdaftar
    if not persentase_ada(id_kategori_persentase):
        return f"Kategori persentase dengan ID {id_kategori_persentase} tidak ditemukan"

    # Validasi 3: Pasangan penyajian dan persentase tidak boleh sama dengan data lain
    for id in daftar_persentase_penyajian:
        if id != id_sendiri:
            info: tipe_rincian = daftar_persentase_penyajian[id]
            if (info["id_kategori_penyajian"] == id_kategori_penyajian
                    and info["id_kategori_persentase"] == id_kategori_persentase):
                return f"Pasangan tersebut sudah terdaftar dengan ID {id}"

    return ""


# Menambahkan data baru yang diterima dari view
def tambah_persentase_penyajian(id_kategori_penyajian: int, id_kategori_persentase: int) -> tuple[bool, str]:

    # Memeriksa semua aturan sebelum data disimpan
    pesan_salah: str = periksa_persentase_penyajian(None, id_kategori_penyajian, id_kategori_persentase)
    if pesan_salah:
        return False, f"Gagal Tambah: {pesan_salah}"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_persentase_penyajian:
        id_baru: int = 1
    else:
        semua_id = daftar_persentase_penyajian.keys()
        id_terbesar: int = max(semua_id)
        id_baru: int = id_terbesar + 1

    # Data baru ditambahkan ke daftar
    daftar_persentase_penyajian[id_baru] = {
        "id_kategori_penyajian": id_kategori_penyajian,
        "id_kategori_persentase": id_kategori_persentase,
    }

    # Perbarui file json
    if not simpan_data(daftar_persentase_penyajian):
        del daftar_persentase_penyajian[id_baru]
        return False, "Gagal Tambah: Data tidak bisa disimpan ke file JSON"

    nama_data: str = f"(penyajian {id_kategori_penyajian}, persentase {id_kategori_persentase})"
    return True, f"Persentase Penyajian {nama_data} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data dari data yang diterima view
def ubah_persentase_penyajian(id_data: int, id_kategori_penyajian: int, id_kategori_persentase: int) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_data not in daftar_persentase_penyajian:
        return False, f"Gagal Ubah: Persentase Penyajian dengan ID {id_data} tidak ditemukan"

    # Validasi 2 dan seterusnya: aturan data
    pesan_salah: str = periksa_persentase_penyajian(id_data, id_kategori_penyajian, id_kategori_persentase)
    if pesan_salah:
        return False, f"Gagal Ubah: {pesan_salah}"

    # Simpan perubahan setelah semua validasi lolos
    data_lama: tipe_rincian = daftar_persentase_penyajian[id_data]
    daftar_persentase_penyajian[id_data] = {
        "id_kategori_penyajian": id_kategori_penyajian,
        "id_kategori_persentase": id_kategori_persentase,
    }

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_persentase_penyajian):
        daftar_persentase_penyajian[id_data] = data_lama
        return False, "Gagal Ubah: Data tidak bisa disimpan ke file JSON"

    return True, f"Persentase Penyajian dengan ID {id_data} berhasil diperbarui."


def hapus_persentase_penyajian(id_data: int) -> tuple[bool, str]:
    # Validasi: ID harus ada di dalam daftar
    if id_data not in daftar_persentase_penyajian:
        return False, f"Gagal Hapus: Persentase Penyajian dengan ID {id_data} tidak ditemukan."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_persentase_penyajian[id_data]
    nama_terhapus: str = f"(penyajian {info['id_kategori_penyajian']}, persentase {info['id_kategori_persentase']})"
    del daftar_persentase_penyajian[id_data]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_persentase_penyajian):
        daftar_persentase_penyajian[id_data] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"Persentase Penyajian {nama_terhapus} ID({id_data}) berhasil dihapus."
