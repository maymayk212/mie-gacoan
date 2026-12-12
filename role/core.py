import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str]
tipe_role = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/role.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_role) -> bool:

    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            # Konversi dictionary ke json (key int otomatis menjadi string)
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


# Memuat data dari file JSON
def muat_data() -> tipe_role:

    # Jika file data/role.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json, jika isinya rusak maka dianggap kosong
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data_mentah: dict[str, tipe_rincian] = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}

    hasil: tipe_role = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        try:
            hasil[int(id_str)] = data_mentah[id_str]
        except ValueError:
            continue
    return hasil


# Variable yang berisi daftar role -> dimuat dari file json
daftar_role: tipe_role = muat_data()


# Mengambil semua data role untuk ditampilkan ke view
def ambil_semua_role() -> tipe_role:
    return daftar_role


# Mengecek apakah ID terdaftar, dipakai modul lain (User)
def id_ada(id_role: int) -> bool:
    return id_role in daftar_role


# Mengembalikan data tertentu ke view berdasarkan ID
def cari_role_id(id_role: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_role not in daftar_role:
        return None, f"Role dengan ID {id_role} tidak ditemukan."
    else:
        return daftar_role[id_role], "Data ditemukan."


# Mengembalikan data tertentu ke view berdasarkan nama role
def cari_role_nama(nama_role: str) -> tuple[tipe_role, str]:

    hasil: tipe_role = {}

    # Menghilangkan spasi lebih di awal atau akhir teks
    kata_bersih: str = nama_role.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian berdasarkan nama role
    for id in daftar_role:
        info: tipe_rincian = daftar_role[id]
        nama: str = info["nama_role"]
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Role dengan nama {nama_role} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menghitung jumlah user yang memakai role ini
# (modul user dimuat saat dibutuhkan saja, supaya tidak saling mengimpor)
def hitung_user(id_role: int) -> int:
    from user import core as core_user

    jumlah: int = 0
    for info in core_user.ambil_semua_user().values():
        if info["id_role"] == id_role:
            jumlah += 1
    return jumlah


# Menambahkan data baru yang diterima dari view
def tambah_role(nama_role: str) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks
    nama_bersih: str = nama_role.strip()

    # Validasi 1: Nama role tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Tambah: Nama role tidak boleh kosong"

    # Validasi 2: Nama role tidak boleh sama
    for info in daftar_role.values():
        nama_ada: str = info["nama_role"].lower()
        if nama_ada == nama_bersih.lower():
            return False, f"Gagal Tambah: Role {nama_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_role:
        id_baru: int = 1
    else:
        semua_id = daftar_role.keys()
        id_terbesar: int = max(semua_id)
        id_baru: int = id_terbesar + 1

    # Data baru ditambahkan ke daftar
    daftar_role[id_baru] = {"nama_role": nama_bersih}

    # Perbarui file json
    if not simpan_data(daftar_role):
        del daftar_role[id_baru]
        return False, "Gagal Tambah: Data tidak bisa disimpan ke file JSON"

    return True, f"Role {nama_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data dari data yang diterima view
def ubah_role(id_role: int, nama_baru: str) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_role not in daftar_role:
        return False, f"Gagal Ubah: Role dengan ID {id_role} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks
    nama_bersih: str = nama_baru.strip()

    # Validasi 2: Nama role baru tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Ubah: Nama role tidak boleh kosong."

    # Validasi 3: Periksa apakah nama role baru sudah dipakai
    for id in daftar_role:
        if id != id_role:
            nama_ada: str = daftar_role[id]["nama_role"].lower()
            if nama_ada == nama_bersih.lower():
                return False, f"Gagal Ubah: Nama role {nama_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    nama_lama: str = daftar_role[id_role]["nama_role"]
    daftar_role[id_role]["nama_role"] = nama_bersih

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_role):
        daftar_role[id_role]["nama_role"] = nama_lama
        return False, "Gagal Ubah: Data tidak bisa disimpan ke file JSON"

    return True, f"Role dengan ID {id_role} berhasil diperbarui."


def hapus_role(id_role: int) -> tuple[bool, str]:
    # Validasi: ID harus ada di dalam daftar
    if id_role not in daftar_role:
        return False, f"Gagal Hapus: Role dengan ID {id_role} tidak ditemukan."

    # Validasi: Role yang masih dipakai user tidak boleh dihapus
    jumlah_user: int = hitung_user(id_role)
    if jumlah_user > 0:
        return False, f"Gagal Hapus: Role masih dipakai oleh {jumlah_user} user."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_role[id_role]
    nama_terhapus: str = info["nama_role"]
    del daftar_role[id_role]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_role):
        daftar_role[id_role] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"Role {nama_terhapus} ID({id_role}) berhasil dihapus."
