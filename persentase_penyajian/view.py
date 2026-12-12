"""Tampilan modul Persentase Penyajian (hanya print dan input)."""
import utils
from persentase_penyajian import core

tipe_rincian = dict[str, int]
tipe_persentase_penyajian = dict[int, tipe_rincian]


def tampilkan_daftar_persentase_penyajian(data: tipe_persentase_penyajian) -> None:

    print("\nDAFTAR PERSENTASE PENYAJIAN:")
    print(f"{'ID':<3} | {'Id Penyajian':<12} | {'Id Persentase':<13}")
    print("-" * 34)

    if not data:
        print("Data persentase penyajian masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['id_kategori_penyajian']:<12} | {info['id_kategori_persentase']:<13}")


def tampilkan_detail_persentase_penyajian(id_data: int, info: tipe_rincian) -> None:

    print(f"\nDetail Persentase Penyajian ID {id_data}:")
    print(f"- ID Kategori Penyajian  : {info['id_kategori_penyajian']}")
    print(f"- ID Kategori Persentase : {info['id_kategori_persentase']}")


# Meminta semua isian data dari pengguna, hasilnya dikirim ke core
def input_persentase_penyajian() -> tuple:

    id_penyajian: int = utils.input_angka("\nMasukkan ID kategori penyajian: ")
    id_persentase: int = utils.input_angka("Masukkan ID kategori persentase: ")
    return id_penyajian, id_persentase


def tampilkan_menu_persentase_penyajian() -> None:

    while True:
        print("\n=== MENU KELOLA PERSENTASE PENYAJIAN ===")
        print("1. Tampilkan Semua")
        print("2. Cari berdasarkan ID")
        print("3. Cari berdasarkan ID Kategori Penyajian")
        print("4. Tambah")
        print("5. Ubah")
        print("6. Hapus")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua
        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase_penyajian(core.ambil_semua_persentase_penyajian())

        # Cari berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase_penyajian(core.ambil_semua_persentase_penyajian())
            id_cari: int = utils.input_angka("\nMasukkan ID: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_persentase_penyajian_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_persentase_penyajian(id_cari, hasil)

        # Cari berdasarkan ID Kategori Penyajian
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase_penyajian(core.ambil_semua_persentase_penyajian())
            kata: int = utils.input_angka("\nMasukkan ID kategori penyajian: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_persentase_penyajian_penyajian(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_persentase_penyajian(hasil)

        # Tambah
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase_penyajian(core.ambil_semua_persentase_penyajian())

            data_baru = input_persentase_penyajian()

            utils.bersihkan_layar()
            sukses, pesan = core.tambah_persentase_penyajian(*data_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_persentase_penyajian(core.ambil_semua_persentase_penyajian())

        # Ubah
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase_penyajian(core.ambil_semua_persentase_penyajian())

            id_ubah: int = utils.input_angka("\nMasukkan ID yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_persentase_penyajian_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            print("Masukkan data baru:")
            data_baru = input_persentase_penyajian()

            utils.bersihkan_layar()
            sukses, pesan = core.ubah_persentase_penyajian(id_ubah, *data_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_persentase_penyajian(core.ambil_semua_persentase_penyajian())

        # Hapus
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase_penyajian(core.ambil_semua_persentase_penyajian())

            id_hapus: int = utils.input_angka("\nMasukkan ID yang ingin dihapus: ")

            utils.bersihkan_layar()
            sukses, pesan = core.hapus_persentase_penyajian(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_persentase_penyajian(core.ambil_semua_persentase_penyajian())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
