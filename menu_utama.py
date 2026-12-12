import utils
from kategori_perhitungan import view as view_perhitungan
from role import view as view_role
from metode_pembayaran import view as view_metode_pembayaran
from kategori import view as view_kategori
from hidangan import view as view_hidangan
from persentase_penyajian import view as view_persentase_penyajian


def tampilkan_menu_utama() -> None:

    utils.bersihkan_layar()
    while True:
        print("\n=== KASIR MIE GACOAN ===")
        print("1. Kelola Kategori Perhitungan")
        print("2. Kelola Role")
        print("3. Kelola Metode Pembayaran")
        print("4. Kelola Kategori")
        print("5. Kelola Hidangan")
        print("6. Kelola Persentase Penyajian")
        print("0. Keluar")

        pilihan: str = input("Pilih menu: ").strip()

        # Kelola Kategori Perhitungan
        if pilihan == "1":
            utils.bersihkan_layar()
            view_perhitungan.tampilkan_menu_perhitungan()

        # Kelola Role
        elif pilihan == "2":
            utils.bersihkan_layar()
            view_role.tampilkan_menu_role()

        # Kelola Metode Pembayaran
        elif pilihan == "3":
            utils.bersihkan_layar()
            view_metode_pembayaran.tampilkan_menu_metode_pembayaran()

        # Kelola Kategori
        elif pilihan == "4":
            utils.bersihkan_layar()
            view_kategori.tampilkan_menu_kategori()

        # Kelola Hidangan
        elif pilihan == "5":
            utils.bersihkan_layar()
            view_hidangan.tampilkan_menu_hidangan()

        # Kelola Persentase Penyajian
        elif pilihan == "6":
            utils.bersihkan_layar()
            view_persentase_penyajian.tampilkan_menu_persentase_penyajian()

        # Keluar dari program
        elif pilihan == "0":
            utils.bersihkan_layar()
            print("Terima kasih, sampai jumpa!")
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid.")
