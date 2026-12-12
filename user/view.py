"""Tampilan modul User (hanya print dan input)."""
import utils
from role import core as core_role
from role import view as view_role
from user import core

tipe_rincian = dict[str, str | int]
tipe_user = dict[int, tipe_rincian]

# ID user yang sedang login, diisi saat login berhasil (None jika belum login)
id_user_aktif: int | None = None


def ambil_nama_role(id_role: int) -> str:

    info, _ = core_role.cari_role_id(id_role)
    return info["nama_role"] if info else "-"


def tampilkan_daftar_user(data: tipe_user) -> None:

    print("\nDAFTAR USER:")
    print(f"{'ID':<3} | {'Username':<15} | {'Nama':<20} | {'Role':<10}")
    print("-" * 57)

    if not data:
        print("Data user masih kosong.")
        return

    for id in data:
        info = data[id]
        role = ambil_nama_role(int(info["id_role"]))
        print(f"{id:<3} | {info['username']:<15} | {info['nama']:<20} | {role:<10}")


def tampilkan_detail_user(id_user: int, info: tipe_rincian) -> None:

    print(f"\nDetail User ID {id_user}:")
    print(f"- Username : {info['username']}")
    print(f"- Nama     : {info['nama']}")
    print(f"- Role     : {ambil_nama_role(int(info['id_role']))}")


# Mengembalikan data user yang login (dict berisi id, id_role, username, nama) atau None jika batal
def tampilkan_login() -> tipe_rincian | None:

    global id_user_aktif

    # Jika belum ada user sama sekali, dibuatkan akun admin bawaan lalu tetap minta login
    pesan_awal: str = ""
    if not core.ambil_semua_user():
        sukses_awal, pesan_awal = core.buat_admin_awal()
        if not sukses_awal:
            print(f"\n{pesan_awal}")
            return None

    utils.bersihkan_layar()
    if pesan_awal:
        print(f"\n{pesan_awal}")
    while True:
        print("\n=== LOGIN KASIR MIE GACOAN ===")
        username: str = input("Username (0 untuk keluar): ").strip()

        if username == "0":
            return None

        password: str = input("Password: ")

        utils.bersihkan_layar()
        info, pesan = core.login(username, password)
        print(f"\n{pesan}")

        if info:
            data_sesi: tipe_rincian = core.ambil_data_sesi(info)
            id_user_aktif = int(data_sesi["id"])
            return data_sesi


def tampilkan_menu_user() -> None:

    while True:
        print("\n=== MENU KELOLA USER ===")
        print("1. Tampilkan Semua")
        print("2. Cari berdasarkan ID")
        print("3. Cari berdasarkan Nama")
        print("4. Tambah")
        print("5. Ubah")
        print("6. Hapus")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua
        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())

        # Cari berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())
            id_cari: int = utils.input_angka("\nMasukkan ID: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_user_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_user(id_cari, hasil)

        # Cari berdasarkan nama
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())
            kata: str = input("\nMasukkan nama yang dicari: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_user_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_user(hasil)

        # Tambah
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())

            print()
            view_role.tampilkan_daftar_role(core_role.ambil_semua_role())
            id_role: int = utils.input_angka("\nMasukkan ID role: ")
            username: str = input("Masukkan username: ")
            password: str = input("Masukkan password: ")
            nama: str = input("Masukkan nama: ")

            utils.bersihkan_layar()
            sukses, pesan = core.tambah_user(id_role, username, password, nama)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_user(core.ambil_semua_user())

        # Ubah
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())

            id_ubah: int = utils.input_angka("\nMasukkan ID yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_user_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            print()
            view_role.tampilkan_daftar_role(core_role.ambil_semua_role())
            role_baru: int = utils.input_angka("\nMasukkan ID role baru: ")
            username_baru: str = input("Masukkan username baru: ")
            password_baru: str = input("Masukkan password baru: ")
            nama_baru: str = input("Masukkan nama baru: ")

            utils.bersihkan_layar()
            sukses, pesan = core.ubah_user(id_ubah, role_baru, username_baru, password_baru, nama_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_user(core.ambil_semua_user())

        # Hapus
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())

            id_hapus: int = utils.input_angka("\nMasukkan ID yang ingin dihapus: ")

            utils.bersihkan_layar()
            sukses, pesan = core.hapus_user(id_hapus, id_user_aktif)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_user(core.ambil_semua_user())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
