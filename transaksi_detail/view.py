import utils
from hidangan import core as core_hidangan
from transaksi_detail import core

tipe_rincian = dict[str, int]
tipe_detail = dict[int, tipe_rincian]


# Mengambil nama hidangan dari modul Hidangan, "-" jika tidak ditemukan
def ambil_nama_hidangan(id_hidangan: int) -> str:

    info, _ = core_hidangan.cari_hidangan_id(id_hidangan)
    return str(info["nama_hidangan"]) if info else "-"


def tampilkan_daftar_detail(data: tipe_detail) -> None:

    print("\nDAFTAR DETAIL TRANSAKSI:")
    print(f"{'ID':<3} | {'Transaksi':^9} | {'Hidangan':<22} | {'Harga Jual':>10} | {'Qty':>3} | {'Sub Total':>10}")
    print("-" * 78)

    if not data:
        print("Data detail transaksi masih kosong.")
        return

    for id in data:
        info = data[id]
        print(
            f"{id:<3} | {info['id_transaksi']:^9} | {ambil_nama_hidangan(info['id_hidangan']):<22} | "
            f"{info['harga_jual']:>10} | {info['qty']:>3} | {info['sub_total']:>10}"
        )


def tampilkan_detail_satu(id_detail: int, info: tipe_rincian) -> None:

    print(f"\nDetail Transaksi Detail ID {id_detail}:")
    print(f"- ID Transaksi : {info['id_transaksi']}")
    print(f"- ID Hidangan  : {info['id_hidangan']}")
    print(f"- Nama Hidangan: {ambil_nama_hidangan(info['id_hidangan'])}")
    print(f"- Harga Jual   : {info['harga_jual']}")
    print(f"- Jumlah       : {info['qty']}")
    print(f"- Sub Total    : {info['sub_total']}")


def tampilkan_menu_detail() -> None:

    while True:
        print("\n=== MENU KELOLA DETAIL TRANSAKSI ===")
        print("1. Tampilkan Semua")
        print("2. Cari berdasarkan ID")
        print("3. Cari berdasarkan ID Transaksi")
        print("4. Tambah")
        print("5. Ubah Jumlah")
        print("6. Hapus")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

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

        # Tambah
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_detail(core.ambil_semua_detail())

            id_transaksi_baru: int = utils.input_angka("\nMasukkan ID Transaksi: ")

            # Kategori penyajian otomatis mengikuti transaksi, input manual hanya jika modul transaksi belum ada
            id_penyajian: int | None = None
            if not core.transaksi_tersedia():
                id_penyajian = utils.input_angka("Masukkan ID Kategori Penyajian: ")
            id_hidangan: int = utils.input_angka("Masukkan ID Hidangan: ")
            qty: int = utils.input_angka("Masukkan jumlah: ")

            utils.bersihkan_layar()
            sukses, pesan = core.tambah_detail(id_transaksi_baru, id_penyajian, id_hidangan, qty)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_detail(core.ambil_semua_detail())

        # Ubah jumlah
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_detail(core.ambil_semua_detail())

            id_ubah: int = utils.input_angka("\nMasukkan ID yang ingin diubah jumlahnya: ")
            hasil_cek, pesan_cek = core.cari_detail_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            qty_baru: int = utils.input_angka("Masukkan jumlah baru: ")

            utils.bersihkan_layar()
            sukses, pesan = core.ubah_qty_detail(id_ubah, qty_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_detail(core.ambil_semua_detail())

        # Hapus
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_detail(core.ambil_semua_detail())

            id_hapus: int = utils.input_angka("\nMasukkan ID yang ingin dihapus: ")

            utils.bersihkan_layar()
            sukses, pesan = core.hapus_detail(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_detail(core.ambil_semua_detail())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
