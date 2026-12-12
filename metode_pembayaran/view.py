"""Tampilan modul Metode Pembayaran (hanya print dan input)."""
import utils
from metode_pembayaran import core

tipe_rincian = dict[str, str | float]
tipe_metode_pembayaran = dict[int, tipe_rincian]

# Meminta angka desimal sampai input benar (boleh memakai koma atau titik)
def input_desimal(pesan: str) -> float:
    while True:
        try:
            return float(input(pesan).strip().replace(",", "."))
        except ValueError:
            print("Input harus berupa angka.")


def tampilkan_daftar_metode_pembayaran(data: tipe_metode_pembayaran) -> None:

    print("\nDAFTAR METODE PEMBAYARAN:")
    print(f"{'ID':<3} | {'Keterangan':<20} | {'Beban Persen':>12}")
    print("-" * 41)

    if not data:
        print("Data metode pembayaran masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['keterangan']:<20} | {info['beban_persen']:>11}%")


def tampilkan_detail_metode_pembayaran(id_data: int, info: tipe_rincian) -> None:

    print(f"\nDetail Metode Pembayaran ID {id_data}:")
    print(f"- Keterangan   : {info['keterangan']}")
    print(f"- Beban Persen : {info['beban_persen']}%")


# Meminta semua isian data dari pengguna, hasilnya dikirim ke core
def input_metode_pembayaran() -> tuple:

    keterangan: str = input("\nMasukkan keterangan (contoh: Tunai): ")
    beban_persen: float = input_desimal("Masukkan beban persen (0-100): ")
    return keterangan, beban_persen


def tampilkan_menu_metode_pembayaran() -> None:

    while True:
        print("\n=== MENU KELOLA METODE PEMBAYARAN ===")
        print("1. Tampilkan Semua")
        print("2. Cari berdasarkan ID")
        print("3. Cari berdasarkan Keterangan")
        print("4. Tambah")
        print("5. Ubah")
        print("6. Hapus")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua
        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar_metode_pembayaran(core.ambil_semua_metode_pembayaran())

        # Cari berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_metode_pembayaran(core.ambil_semua_metode_pembayaran())
            id_cari: int = utils.input_angka("\nMasukkan ID: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_metode_pembayaran_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_metode_pembayaran(id_cari, hasil)

        # Cari berdasarkan Keterangan
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_metode_pembayaran(core.ambil_semua_metode_pembayaran())
            kata: str = input("\nMasukkan keterangan yang dicari: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_metode_pembayaran_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_metode_pembayaran(hasil)

        # Tambah
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_metode_pembayaran(core.ambil_semua_metode_pembayaran())

            data_baru = input_metode_pembayaran()

            utils.bersihkan_layar()
            sukses, pesan = core.tambah_metode_pembayaran(*data_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_metode_pembayaran(core.ambil_semua_metode_pembayaran())

        # Ubah
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_metode_pembayaran(core.ambil_semua_metode_pembayaran())

            id_ubah: int = utils.input_angka("\nMasukkan ID yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_metode_pembayaran_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            print("Masukkan data baru:")
            data_baru = input_metode_pembayaran()

            utils.bersihkan_layar()
            sukses, pesan = core.ubah_metode_pembayaran(id_ubah, *data_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_metode_pembayaran(core.ambil_semua_metode_pembayaran())

        # Hapus
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_metode_pembayaran(core.ambil_semua_metode_pembayaran())

            id_hapus: int = utils.input_angka("\nMasukkan ID yang ingin dihapus: ")

            utils.bersihkan_layar()
            sukses, pesan = core.hapus_metode_pembayaran(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_metode_pembayaran(core.ambil_semua_metode_pembayaran())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
