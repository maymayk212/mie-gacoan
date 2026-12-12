import utils
from transaksi_detail import core

tipe_rincian = dict[str, int]
tipe_detail = dict[int, tipe_rincian]


def tampilkan_daftar_detail(data: tipe_detail) -> None:

    print("\nDAFTAR DETAIL TRANSAKSI:")
    print(f"{'ID':<3} | {'Transaksi':^9} | {'Hidangan':^8} | {'Harga Jual':>10} | {'Qty':>3} | {'Sub Total':>10}")
    print("-" * 60)

    if not data:
        print("Data detail transaksi masih kosong.")
        return

    for id in data:
        info = data[id]
        print(
            f"{id:<3} | {info['id_transaksi']:^9} | {info['id_hidangan']:^8} | "
            f"{info['harga_jual']:>10} | {info['qty']:>3} | {info['sub_total']:>10}"
        )


def tampilkan_detail_satu(id_detail: int, info: tipe_rincian) -> None:

    print(f"\nDetail Transaksi Detail ID {id_detail}:")
    print(f"- ID Transaksi : {info['id_transaksi']}")
    print(f"- ID Hidangan  : {info['id_hidangan']}")
    print(f"- Harga Jual   : {info['harga_jual']}")
    print(f"- Jumlah       : {info['qty']}")
    print(f"- Sub Total    : {info['sub_total']}")


def tampilkan_menu_detail() -> None:

    while True:
        print("\n=== MENU KELOLA DETAIL TRANSAKSI ===")
        print("1. Tampilkan Semua")
        print("2. Cari berdasarkan ID")
        print("3. Cari berdasarkan ID Transaksi")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-3): ").strip()

        # Tampilkan semua
        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar_detail(core.ambil_semua_detail())

        # Cari berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_detail(core.ambil_semua_detail())
            id_cari: int = utils.input_angka("\nMasukkan ID: ")

            utils.bersihkan_layar()
            hasil, pesan = core.cari_detail_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_satu(id_cari, hasil)

        # Cari berdasarkan ID transaksi
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_detail(core.ambil_semua_detail())
            id_transaksi: int = utils.input_angka("\nMasukkan ID Transaksi: ")

            utils.bersihkan_layar()
            hasil_transaksi, pesan = core.cari_detail_transaksi(id_transaksi)

            if not hasil_transaksi:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_detail(hasil_transaksi)
                print(f"\nTotal sub total transaksi {id_transaksi}: {core.jumlah_sub_total(id_transaksi)}")

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-3.")
