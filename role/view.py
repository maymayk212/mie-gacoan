"""Tampilan modul Role (hanya print dan input)."""
import utils
from role import core

tipe_rincian = dict[str, str]
tipe_role = dict[int, tipe_rincian]


def tampilkan_daftar_role(data: tipe_role) -> None:

    print("\nDAFTAR ROLE:")
    print(f"{'ID':<3} | {'Nama Role':<20}")
    print("-" * 28)

    if not data:
        print("Data role masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['nama_role']:<20}")


def tampilkan_detail_role(id_role: int, info: tipe_rincian) -> None:

    print(f"\nDetail Role ID {id_role}:")
    print(f"- Nama Role : {info['nama_role']}")


def tampilkan_menu_role() -> None:

    while True:
        print("\n=== MENU KELOLA ROLE ===")
        print("1. Tampilkan Semua")
        print("2. Cari berdasarkan ID")
        print("3. Cari berdasarkan Nama Role")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-3): ").strip()

        # Tampilkan semua
        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())

        # Cari berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())
            id_cari: int = utils.input_angka("\nMasukkan ID: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_role_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_role(id_cari, hasil)

        # Cari berdasarkan nama role
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())
            kata: str = input("\nMasukkan nama role yang dicari: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_role_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_role(hasil)

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-3.")
