"""Tampilan modul Kategori (hanya print dan input)."""
import utils
from kategori import core

tipe_rincian = dict[str, str | bool]
tipe_kategori = dict[int, tipe_rincian]

# Mengubah True/False menjadi teks Ya/Tidak
def teks_ya_tidak(nilai: bool) -> str:
    return "Ya" if nilai else "Tidak"


def tampilkan_daftar_kategori(data: tipe_kategori) -> None:

    print("\nDAFTAR KATEGORI:")
    print(f"{'ID':<3} | {'Nama Kategori':<20} | {'Hidangan?':^10}")
    print("-" * 39)

    if not data:
        print("Data kategori masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['nama_kategori']:<20} | {teks_ya_tidak(info['is_hidangan']):^10}")


def tampilkan_detail_kategori(id_data: int, info: tipe_rincian) -> None:

    print(f"\nDetail Kategori ID {id_data}:")
    print(f"- Nama Kategori : {info['nama_kategori']}")
    print(f"- Hidangan?     : {teks_ya_tidak(info['is_hidangan'])}")


# Meminta semua isian data dari pengguna, hasilnya dikirim ke core
def input_kategori() -> tuple:

    nama_kategori: str = input("\nMasukkan nama kategori: ")
    is_hidangan: bool = utils.input_ya_tidak("Apakah kategori hidangan? (y/n): ")
    return nama_kategori, is_hidangan


def tampilkan_menu_kategori() -> None:

    while True:
        print("\n=== MENU KELOLA KATEGORI ===")
        print("1. Tampilkan Semua")
        print("2. Cari berdasarkan ID")
        print("3. Cari berdasarkan Nama Kategori")
        print("4. Tambah")
        print("5. Ubah")
        print("6. Hapus")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua
        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())

        # Cari berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())
            id_cari: int = utils.input_angka("\nMasukkan ID: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_kategori_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_kategori(id_cari, hasil)

        # Cari berdasarkan Nama Kategori
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())
            kata: str = input("\nMasukkan nama kategori yang dicari: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_kategori_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_kategori(hasil)

        # Tambah
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())

            data_baru = input_kategori()

            utils.bersihkan_layar()
            sukses, pesan = core.tambah_kategori(*data_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_kategori(core.ambil_semua_kategori())

        # Ubah
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())

            id_ubah: int = utils.input_angka("\nMasukkan ID yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_kategori_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            print("Masukkan data baru:")
            data_baru = input_kategori()

            utils.bersihkan_layar()
            sukses, pesan = core.ubah_kategori(id_ubah, *data_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_kategori(core.ambil_semua_kategori())

        # Hapus
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())

            id_hapus: int = utils.input_angka("\nMasukkan ID yang ingin dihapus: ")

            utils.bersihkan_layar()
            sukses, pesan = core.hapus_kategori(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_kategori(core.ambil_semua_kategori())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
