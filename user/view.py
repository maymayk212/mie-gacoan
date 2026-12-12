"""Tampilan modul User (hanya print dan input)."""
import utils
from role import core as core_role
from role import view as view_role
from user import core

tipe_rincian = dict[str, str | int]
tipe_user = dict[int, tipe_rincian]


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


# Mengembalikan True jika boleh masuk ke menu utama
def tampilkan_login() -> bool:

    # Jika belum ada user sama sekali, login dilewati agar tidak terkunci
    if not core.ambil_semua_user():
        return True

    utils.bersihkan_layar()
    while True:
        print("\n=== LOGIN KASIR MIE GACOAN ===")
        username: str = input("Username (0 untuk keluar): ").strip()

        if username == "0":
            return False

        password: str = input("Password: ")

        utils.bersihkan_layar()
        info, pesan = core.login(username, password)
        print(f"\n{pesan}")

        if info:
            return True
