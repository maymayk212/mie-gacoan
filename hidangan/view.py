"""Tampilan modul Hidangan (hanya print dan input)."""
import utils
from hidangan import core

tipe_rincian = dict[str, int | str | bool]
tipe_hidangan = dict[int, tipe_rincian]


# Mengubah True/False menjadi teks Ya/Tidak
def teks_ya_tidak(nilai: bool) -> str:
    return "Ya" if nilai else "Tidak"


# Mengubah angka menjadi format rupiah, contoh 10500 -> Rp10.500
def format_rupiah(nilai: int) -> str:
    return "Rp" + f"{nilai:,}".replace(",", ".")


# Menampilkan kategori yang boleh dipilih untuk hidangan (dari core hidangan)
def tampilkan_pilihan_kategori() -> None:

    print("\nKATEGORI HIDANGAN:")
    pilihan = core.ambil_kategori_hidangan()

    if not pilihan:
        print("Belum ada kategori hidangan.")
        return

    for id in pilihan:
        print(f"{id}. {pilihan[id]}")


def tampilkan_daftar_hidangan(data: tipe_hidangan) -> None:

    print("\nDAFTAR HIDANGAN:")
    print(f"{'ID':<3} | {'Kategori':<10} | {'Nama Hidangan':<20} | {'Harga Dasar':>11} | "
          f"{'Rec':^5} | {'Best':^5} | {'Aktif':^5}")
    print("-" * 81)

    if not data:
        print("Data hidangan masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {core.ambil_nama_kategori(info['id_kategori']):<10} | {info['nama_hidangan']:<20} | "
              f"{format_rupiah(info['harga_dasar']):>11} | {teks_ya_tidak(info['recommended']):^5} | "
              f"{teks_ya_tidak(info['best_seller']):^5} | {teks_ya_tidak(info['active']):^5}")


def tampilkan_detail_hidangan(id_hidangan: int, info: tipe_rincian) -> None:

    print(f"\nDetail Hidangan ID {id_hidangan}:")
    print(f"- Kategori      : {core.ambil_nama_kategori(info['id_kategori'])} (ID {info['id_kategori']})")
    print(f"- Nama Hidangan : {info['nama_hidangan']}")
    print(f"- Deskripsi     : {info['deskripsi']}")
    print(f"- Harga Dasar   : {format_rupiah(info['harga_dasar'])}")
    print(f"- Recommended   : {teks_ya_tidak(info['recommended'])}")
    print(f"- Best Seller   : {teks_ya_tidak(info['best_seller'])}")
    print(f"- Aktif         : {teks_ya_tidak(info['active'])}")


# Meminta semua isian data dari pengguna, hasilnya dikirim ke core
def input_hidangan() -> tuple:

    # Menampilkan kategori hidangan supaya mudah memilih ID kategori
    tampilkan_pilihan_kategori()

    id_kategori: int = utils.input_angka("\nMasukkan ID kategori: ")
    nama_hidangan: str = input("Masukkan nama hidangan: ")
    deskripsi: str = input("Masukkan deskripsi (boleh kosong): ")
    harga_dasar: int = utils.input_angka("Masukkan harga dasar (Rp): ")
    recommended: bool = utils.input_ya_tidak("Recommended? (y/n): ")
    best_seller: bool = utils.input_ya_tidak("Best seller? (y/n): ")
    active: bool = utils.input_ya_tidak("Aktif dijual? (y/n): ")
    return (id_kategori, nama_hidangan, deskripsi, harga_dasar,
            recommended, best_seller, active)


def tampilkan_menu_hidangan() -> None:

    while True:
        print("\n=== MENU KELOLA HIDANGAN ===")
        print("1. Tampilkan Semua")
        print("2. Cari berdasarkan ID")
        print("3. Cari berdasarkan Nama Hidangan")
        print("4. Tambah")
        print("5. Ubah")
        print("6. Hapus")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua
        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

        # Cari berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())
            id_cari: int = utils.input_angka("\nMasukkan ID: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_hidangan_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_hidangan(id_cari, hasil)

        # Cari berdasarkan Nama Hidangan
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())
            nama_cari: str = input("\nMasukkan nama hidangan yang dicari: ")

            utils.bersihkan_layar()
            hasil_nama, pesan = core.cari_hidangan_nama(nama_cari)

            if not hasil_nama:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_hidangan(hasil_nama)

        # Tambah
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

            data_baru = input_hidangan()

            utils.bersihkan_layar()
            sukses, pesan = core.tambah_hidangan(*data_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

        # Ubah
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

            id_ubah: int = utils.input_angka("\nMasukkan ID yang ingin diubah: ")

            # Pastikan ID ada sebelum pengguna mengisi data baru
            if not core.id_ada(id_ubah):
                utils.bersihkan_layar()
                print(f"\nHidangan dengan ID {id_ubah} tidak ditemukan.")
                continue

            print("Masukkan data baru:")
            data_ubah = input_hidangan()

            utils.bersihkan_layar()
            sukses, pesan = core.ubah_hidangan(id_ubah, *data_ubah)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

        # Hapus
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

            id_hapus: int = utils.input_angka("\nMasukkan ID yang ingin dihapus: ")

            utils.bersihkan_layar()
            sukses, pesan = core.hapus_hidangan(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
            