import utils
from hidangan import view as hidangan_view
from kategori import view as kategori_view
from kategori_perhitungan import view as perhitungan_view
from metode_pembayaran import view as metode_pembayaran_view
from persentase_penyajian import view as persentase_penyajian_view
from role import view as role_view
from user import view as user_view

# Belum dipasang karena view-nya belum punya fungsi menu (dan kategori_penyajian/view.py masih error import):
# from kategori_penyajian import view as kategori_penyajian_view
# from kategori_persentase import view as kategori_persentase_view


def menu_utama() -> None:

    # Harus login dulu sebelum masuk menu utama
    if not user_view.tampilkan_login():
        return

    # Daftar menu: (nama menu, fungsi menu modul)
    daftar_menu = [
        ("Hidangan", hidangan_view.tampilkan_menu_hidangan),
        ("Kategori", kategori_view.tampilkan_menu_kategori),
        ("Kategori Perhitungan", perhitungan_view.tampilkan_menu_perhitungan),
        ("Metode Pembayaran", metode_pembayaran_view.tampilkan_menu_metode_pembayaran),
        ("Persentase Penyajian", persentase_penyajian_view.tampilkan_menu_persentase_penyajian),
        ("Role", role_view.tampilkan_menu_role),
        ("User", user_view.tampilkan_menu_user),
        # ("Kategori Penyajian", kategori_penyajian_view.tampilkan_menu_kategori_penyajian),
        # ("Kategori Persentase", kategori_persentase_view.tampilkan_menu_kategori_persentase),
        # ("Transaksi", transaksi_view.tampilkan_menu_transaksi),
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