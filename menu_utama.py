import importlib

import utils
from user import core as user_core
from user import view as user_view

# Daftar modul: (nama menu, nama package, nama fungsi menu di view)
DAFTAR_MODUL: list[tuple[str, str, str]] = [
    ("Hidangan", "hidangan", "tampilkan_menu_hidangan"),
    ("Kategori", "kategori", "tampilkan_menu_kategori"),
    ("Kategori Penyajian", "kategori_penyajian", "tampilkan_menu_kategori_penyajian"),
    ("Kategori Perhitungan", "kategori_perhitungan", "tampilkan_menu_perhitungan"),
    ("Kategori Persentase", "kategori_persentase", "tampilkan_menu_kategori_persentase"),
    ("Metode Pembayaran", "metode_pembayaran", "tampilkan_menu_metode_pembayaran"),
    ("Persentase Penyajian", "persentase_penyajian", "tampilkan_menu_persentase_penyajian"),
    ("Role", "role", "tampilkan_menu_role"),
    ("Transaksi", "transaksi", "tampilkan_menu_transaksi"),
    ("Transaksi Detail", "transaksi_detail", "tampilkan_menu_detail"),
    ("User", "user", "tampilkan_menu_user"),
]


# Package modul yang hanya boleh dibuka oleh role admin
MODUL_KHUSUS_ADMIN: tuple[str, ...] = ("user", "role")


# Memuat fungsi menu sebuah modul, hasilnya (fungsi, alasan gagal)
# Modul yang belum dibuat atau masih error tidak boleh mematikan program
def muat_menu_modul(nama_package: str, nama_fungsi: str):

    try:
        modul_view = importlib.import_module(f"{nama_package}.view")
    except ModuleNotFoundError as kesalahan:
        # Hanya dianggap "belum dibuat" jika yang hilang adalah modulnya sendiri
        if kesalahan.name is not None and kesalahan.name.split(".")[0] == nama_package:
            return None, "belum dibuat"
        return None, f"error import ({kesalahan})"
    except Exception as kesalahan:
        return None, f"error ({type(kesalahan).__name__})"

    fungsi = getattr(modul_view, nama_fungsi, None)
    if not callable(fungsi):
        return None, "menu belum lengkap"
    return fungsi, ""


# Membuat daftar menu: (nama menu, fungsi menu atau None, alasan jika tidak tersedia)
def susun_daftar_menu() -> list[tuple[str, object, str]]:

    hasil: list[tuple[str, object, str]] = []
    for nama_menu, nama_package, nama_fungsi in DAFTAR_MODUL:
        fungsi, alasan = muat_menu_modul(nama_package, nama_fungsi)
        hasil.append((nama_menu, fungsi, alasan))
    return hasil


def tampilkan_menu_utama() -> None:

    # Harus login dulu sebelum masuk menu utama
    pengguna = user_view.tampilkan_login()
    if pengguna is None:
        return

    # Dimuat sekali, supaya modul yang sudah selesai otomatis muncul tanpa mengubah file ini
    daftar_menu = susun_daftar_menu()

    utils.bersihkan_layar()
    while True:
        print("\n=== MENU UTAMA MIE GACOAN ===")
        for nomor, menu in enumerate(daftar_menu, start=1):
            keterangan: str = "" if menu[1] else f"  [{menu[2]}]"
            print(f"{nomor}. {menu[0]}{keterangan}")
        print("0. Keluar")

        # Ctrl+C atau input terputus dianggap keluar, bukan error
        try:
            pilihan: str = input("Pilih menu: ").strip()
        except (KeyboardInterrupt, EOFError):
            utils.bersihkan_layar()
            print("\nProgram dihentikan. Sampai jumpa!")
            break

        # Keluar dari program
        if pilihan == "0":
            utils.bersihkan_layar()
            print("Terima kasih, sampai jumpa!")
            break

        # Membuka menu modul sesuai nomor
        elif pilihan.isdigit() and 1 <= int(pilihan) <= len(daftar_menu):
            nama_menu, fungsi_menu, alasan = daftar_menu[int(pilihan) - 1]
            nama_package: str = DAFTAR_MODUL[int(pilihan) - 1][1]
            utils.bersihkan_layar()

            # Menu User dan Role hanya untuk admin, role lain ditolak
            if nama_package in MODUL_KHUSUS_ADMIN and not user_core.adalah_admin(pengguna):
                print(f"Akses ditolak. Menu {nama_menu} hanya dapat dibuka oleh admin.")
                continue

            # Modul belum tersedia: beri tahu, program tetap jalan
            if fungsi_menu is None:
                print(f"Menu {nama_menu} belum tersedia ({alasan}).")
                continue

            # Error tak terduga di dalam modul tidak boleh mematikan seluruh program
            try:
                fungsi_menu()
            except (KeyboardInterrupt, EOFError):
                utils.bersihkan_layar()
                print("Kembali ke menu utama.")
            except Exception as kesalahan:
                utils.bersihkan_layar()
                print(f"Terjadi kesalahan di menu {nama_menu}: {type(kesalahan).__name__}: {kesalahan}")

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid.")