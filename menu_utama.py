import utils
from kategori_perhitungan import view as view_perhitungan
from role import view as view_role
from user import view as view_user


def tampilkan_menu_utama() -> None:

    # Harus login dulu sebelum masuk menu utama
    if not view_user.tampilkan_login():
        return

    while True:
        print("\n=== KASIR MIE GACOAN ===")
        print("1. Kelola Kategori Perhitungan")
        print("2. Kelola Role")
        print("3. Kelola User")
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

        # Kelola User
        elif pilihan == "3":
            utils.bersihkan_layar()
            view_user.tampilkan_menu_user()

        # Keluar dari program
        elif pilihan == "0":
            utils.bersihkan_layar()
            print("Terima kasih, sampai jumpa!")
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid.")
