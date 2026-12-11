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
        print("4. Tambah")
        print("5. Ubah")
        print("6. Hapus")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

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

        # Tambah
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())

            nama_role: str = input("\nMasukkan nama role baru: ")

            utils.bersihkan_layar()
            sukses, pesan = core.tambah_role(nama_role)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_role(core.ambil_semua_role())

        # Ubah
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())

            id_ubah: int = utils.input_angka("\nMasukkan ID yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_role_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            nama_baru: str = input("Masukkan nama role baru: ")

            utils.bersihkan_layar()
            sukses, pesan = core.ubah_role(id_ubah, nama_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_role(core.ambil_semua_role())

        # Hapus
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())

            id_hapus: int = utils.input_angka("\nMasukkan ID yang ingin dihapus: ")

            utils.bersihkan_layar()
            sukses, pesan = core.hapus_role(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_role(core.ambil_semua_role())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
