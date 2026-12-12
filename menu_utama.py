import utils
from hidangan import view as hidangan_view
from kategori import view as kategori_view
from kategori_penyajian import view as kategori_penyajian_view
from kategori_persentase import view as kategori_persentase_view
from kategori_perhitungan import view as perhitungan_view
from metode_pembayaran import view as metode_pembayaran_view
from persentase_penyajian import view as persentase_penyajian_view
from role import view as role_view



def menu_utama() -> None:

    # Daftar menu: (nama menu, fungsi menu modul)
    daftar_menu = [
        ("Kategori Persentase", kategori_persentase_view.menu),
        #("Transaksi", transaksi_view.menu),
        ("Hidangan", hidangan_view.menu),
        ("Kategori", kategori_view.menu),
        ("Metode Pembayaran", metode_pembayaran_view.menu),
        ("Persentase Penyajian", persentase_penyajian_view.menu),
        ("Kategori Penyajian", kategori_penyajian_view.menu),
        ("Kategori Perhitungan", perhitungan_view.tampilkan_menu_perhitungan),
        ("Role", role_view.tampilkan_menu_role),
    ]

    utils.bersihkan_layar()
    while True:
        print("\n=== MENU UTAMA MIE GACOAN ===")
        for nomor, menu in enumerate(daftar_menu, start=1):
            print(f"{nomor}. {menu[0]}")
        print("0. Keluar")

        pilihan: str = input("Pilih menu: ").strip()

        # Keluar dari program
        if pilihan == "0":
            utils.bersihkan_layar()
            print("Terima kasih, sampai jumpa!")
            break

        # Membuka menu modul sesuai nomor
        elif pilihan.isdigit() and 1 <= int(pilihan) <= len(daftar_menu):
            utils.bersihkan_layar()
            daftar_menu[int(pilihan) - 1][1]()

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid.")