import json
import os

from role import core as core_role


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int]
tipe_user = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/user.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_user) -> bool:

    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            # Konversi dictionary ke json (key int otomatis menjadi string)
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


# Memuat data dari file JSON
def muat_data() -> tipe_user:

    # Jika file data/user.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json, jika isinya rusak maka dianggap kosong
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data_mentah: dict[str, tipe_rincian] = json.load(file)
    except json.JSONDecodeError:
        return {}
    except OSError:
        return {}

    hasil: tipe_user = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        try:
            hasil[int(id_str)] = data_mentah[id_str]
        except ValueError:
            continue
    return hasil


# Variable yang berisi daftar user -> dimuat dari file json
daftar_user: tipe_user = muat_data()


# Mengambil semua data user untuk ditampilkan ke view
def ambil_semua_user() -> tipe_user:
    return daftar_user


# Mengecek apakah ID terdaftar, dipakai modul lain (Transaksi)
def id_ada(id_user: int) -> bool:
    return id_user in daftar_user


# Mengembalikan data tertentu ke view berdasarkan ID
def cari_user_id(id_user: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_user not in daftar_user:
        return None, f"User dengan ID {id_user} tidak ditemukan."
    else:
        return daftar_user[id_user], "Data ditemukan."


# Mengembalikan data tertentu ke view berdasarkan nama
def cari_user_nama(nama: str) -> tuple[tipe_user, str]:

    hasil: tipe_user = {}

    # Menghilangkan spasi lebih di awal atau akhir teks
    kata_bersih: str = nama.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian berdasarkan nama
    for id in daftar_user:
        info: tipe_rincian = daftar_user[id]
        if kata_bersih in str(info["nama"]).lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"User dengan nama {nama} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Memeriksa username dan password untuk login
def login(username: str, password: str) -> tuple[tipe_rincian | None, str]:

    for info in daftar_user.values():
        nama_akun: str = str(info["username"]).lower()
        if nama_akun == username.strip().lower() and info["password"] == password.strip():
            return info, f"Login berhasil. Selamat datang, {info['nama']}!"

    return None, "Username atau password salah."


# Mengecek apakah data user memiliki role admin (dilihat dari nama role)
def adalah_admin(info: tipe_rincian | None) -> bool:

    if not info:
        return False

    try:
        info_role, _ = core_role.cari_role_id(int(info["id_role"]))
    except (KeyError, TypeError, ValueError):
        return False
    return info_role is not None and str(info_role["nama_role"]).strip().lower() == "admin"


# Menghitung jumlah user yang berole admin
def hitung_admin() -> int:

    jumlah: int = 0
    for info in daftar_user.values():
        if adalah_admin(info):
            jumlah += 1
    return jumlah


# Menyusun data user yang sedang login (dengan ID, tanpa password)
def ambil_data_sesi(info: tipe_rincian) -> tipe_rincian:

    id_sesi: int = 0
    for id_user, data in daftar_user.items():
        if data is info:
            id_sesi = id_user
            break

    return {
        "id": id_sesi,
        "id_role": info["id_role"],
        "username": info["username"],
        "nama": info["nama"],
    }


# Mencari ID role bernama admin, None jika belum ada
def cari_id_role_admin() -> int | None:

    for id_role, info in core_role.ambil_semua_role().items():
        if str(info["nama_role"]).strip().lower() == "admin":
            return id_role
    return None


# Memastikan role admin ada (ID 1 jika masih kosong), mengembalikan ID-nya atau None jika gagal
def siapkan_role_admin() -> int | None:

    id_admin: int | None = cari_id_role_admin()
    if id_admin is not None:
        return id_admin

    # Role admin belum ada: dibuat dengan ID 1, jika gagal disimpan data dikembalikan seperti semula
    if not core_role.id_ada(1):
        core_role.daftar_role[1] = {"nama_role": "admin"}
        if not core_role.simpan_data(core_role.daftar_role):
            del core_role.daftar_role[1]
            return None
        return 1

    # ID 1 sudah dipakai role lain: pakai ID otomatis dari modul role
    sukses, _ = core_role.tambah_role("admin")
    return cari_id_role_admin() if sukses else None


# Membuat akun admin bawaan jika data user kosong, supaya login tidak dilewati
def buat_admin_awal() -> tuple[bool, str]:

    if daftar_user:
        return True, "Data user sudah ada."

    id_role_admin: int | None = siapkan_role_admin()
    if id_role_admin is None:
        return False, "Gagal Tambah: Role admin tidak bisa disiapkan"

    # Isi akun sama persis seperti data bawaan di user.json
    daftar_user[1] = {
        "id_role": id_role_admin,
        "username": "admin",
        "password": "admin",
        "nama": "Admin Contoh",
    }

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_user):
        del daftar_user[1]
        return False, "Gagal Tambah: Akun admin bawaan tidak bisa disimpan ke file JSON"

    return True, "Data user kosong, akun admin bawaan dibuat (username: admin, password: admin)."


# Menambahkan data baru yang diterima dari view
def tambah_user(id_role: int, username: str, password: str, nama: str) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks
    username_bersih: str = username.strip()
    password_bersih: str = password.strip()
    nama_bersih: str = nama.strip()

    # Validasi 1: Semua isian tidak boleh kosong
    if not username_bersih or not password_bersih or not nama_bersih:
        return False, "Gagal Tambah: Username, password, dan nama tidak boleh kosong"

    # Validasi 2: Role harus terdaftar
    if not core_role.id_ada(id_role):
        return False, f"Gagal Tambah: Role dengan ID {id_role} tidak ditemukan"

    # Validasi 3: Username tidak boleh sama
    for info in daftar_user.values():
        if str(info["username"]).lower() == username_bersih.lower():
            return False, f"Gagal Tambah: Username {username_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_user:
        id_baru: int = 1
    else:
        semua_id = daftar_user.keys()
        id_terbesar: int = max(semua_id)
        id_baru: int = id_terbesar + 1

    # Data baru ditambahkan ke daftar
    daftar_user[id_baru] = {
        "id_role": id_role,
        "username": username_bersih,
        "password": password_bersih,
        "nama": nama_bersih,
    }

    # Perbarui file json
    if not simpan_data(daftar_user):
        del daftar_user[id_baru]
        return False, "Gagal Tambah: Data tidak bisa disimpan ke file JSON"

    return True, f"User {nama_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data dari data yang diterima view
def ubah_user(id_user: int, id_role: int, username: str, password: str, nama: str) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_user not in daftar_user:
        return False, f"Gagal Ubah: User dengan ID {id_user} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks
    username_bersih: str = username.strip()
    password_bersih: str = password.strip()
    nama_bersih: str = nama.strip()

    # Validasi 2: Semua isian tidak boleh kosong
    if not username_bersih or not password_bersih or not nama_bersih:
        return False, "Gagal Ubah: Username, password, dan nama tidak boleh kosong."

    # Validasi 3: Role harus terdaftar
    if not core_role.id_ada(id_role):
        return False, f"Gagal Ubah: Role dengan ID {id_role} tidak ditemukan"

    # Validasi 4: Periksa apakah username sudah dipakai user lain
    for id in daftar_user:
        if id != id_user:
            if str(daftar_user[id]["username"]).lower() == username_bersih.lower():
                return False, f"Gagal Ubah: Username {username_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    data_lama: tipe_rincian = daftar_user[id_user]
    daftar_user[id_user] = {
        "id_role": id_role,
        "username": username_bersih,
        "password": password_bersih,
        "nama": nama_bersih,
    }

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_user):
        daftar_user[id_user] = data_lama
        return False, "Gagal Ubah: Data tidak bisa disimpan ke file JSON"

    return True, f"User dengan ID {id_user} berhasil diperbarui."


def hapus_user(id_user: int, id_user_aktif: int | None = None) -> tuple[bool, str]:
    # Validasi 1: ID harus ada di dalam daftar
    if id_user not in daftar_user:
        return False, f"Gagal Hapus: User dengan ID {id_user} tidak ditemukan."

    # Validasi 2: Akun yang sedang login tidak boleh dihapus
    if id_user == id_user_aktif:
        return False, "Gagal Hapus: Akun yang sedang login tidak boleh dihapus."

    # Validasi 3: User terakhir yang berole admin tidak boleh dihapus
    if adalah_admin(daftar_user[id_user]) and hitung_admin() <= 1:
        return False, "Gagal Hapus: User terakhir yang berole admin tidak boleh dihapus."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_user[id_user]
    nama_terhapus: str = str(info["nama"])
    del daftar_user[id_user]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_user):
        daftar_user[id_user] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"User {nama_terhapus} ID({id_user}) berhasil dihapus."
