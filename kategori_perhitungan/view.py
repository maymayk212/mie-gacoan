"""Tampilan modul Kategori Perhitungan (hanya print dan input)."""
import utils
from kategori_perhitungan import core

tipe_rincian = dict[str, str]
tipe_perhitungan = dict[int, tipe_rincian]


def tampilkan_daftar_perhitungan(data: tipe_perhitungan) -> None:

    print("\nDAFTAR KATEGORI PERHITUNGAN:")
    print(f"{'ID':<3} | {'Keterangan':<20}")
    print("-" * 28)

    if not data:
        print("Data kategori perhitungan masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['keterangan']:<20}")


def tampilkan_detail_perhitungan(id_kategori: int, info: tipe_rincian) -> None:

    print(f"\nDetail Kategori Perhitungan ID {id_kategori}:")
    print(f"- Keterangan : {info['keterangan']}")


def tampilkan_menu_perhitungan() -> None:

    while True:
        print("\n=== MENU KELOLA KATEGORI PERHITUNGAN ===")
        print("1. Tampilkan Semua")
        print("2. Cari berdasarkan ID")
        print("3. Cari berdasarkan Keterangan")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-3): ").strip()

        # Tampilkan semua
        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())

        # Cari berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())
            id_cari: int = utils.input_angka("\nMasukkan ID: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_perhitungan_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_perhitungan(id_cari, hasil)

        # Cari berdasarkan keterangan
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())
            kata: str = input("\nMasukkan keterangan yang dicari: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_perhitungan_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_perhitungan(hasil)

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-3.")
