import utils

# Import modul ditambahkan di sini setelah modulnya selesai, contoh:
# from kategori_perhitungan import view as view_perhitungan


def tampilkan_menu_utama() -> None:

    utils.bersihkan_layar()
    while True:
        print("\n=== KASIR MIE GACOAN ===")
        # Tambahkan pilihan modul di sini, contoh:
        # print("1. Kelola Kategori Perhitungan")
        print("0. Keluar")

        pilihan: str = input("Pilih menu: ").strip()

        # Tambahkan pemanggilan modul di sini, contoh:
        # if pilihan == "1":
        #     utils.bersihkan_layar()
        #     view_perhitungan.tampilkan_menu_perhitungan()

        # Keluar dari program
        if pilihan == "0":
            utils.bersihkan_layar()
            print("Terima kasih, sampai jumpa!")
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid.")
