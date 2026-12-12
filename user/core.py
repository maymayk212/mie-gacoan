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


def hapus_user(id_user: int) -> tuple[bool, str]:
    # Validasi: ID harus ada di dalam daftar
    if id_user not in daftar_user:
        return False, f"Gagal Hapus: User dengan ID {id_user} tidak ditemukan."

    # Menghapus data di dictionary dengan keyword 'del'
    info: tipe_rincian = daftar_user[id_user]
    nama_terhapus: str = str(info["nama"])
    del daftar_user[id_user]

    # Perbarui file json, jika gagal data dikembalikan seperti semula
    if not simpan_data(daftar_user):
        daftar_user[id_user] = info
        return False, "Gagal Hapus: Data tidak bisa disimpan ke file JSON"

    return True, f"User {nama_terhapus} ID({id_user}) berhasil dihapus."
