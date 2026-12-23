"""Tampilan modul Transaksi (hanya print dan input)."""

from datetime import datetime

from transaksi import core

tipe_rincian = core.tipe_rincian
tipe_transaksi = core.tipe_transaksi


def tampilkan_daftar_transaksi(data: tipe_transaksi) -> None:
    print("\nDAFTAR TRANSAKSI:")
    print(
        f"{'ID':<3} | {'No Transaksi':<20} | {'Tanggal':<10} | "
        f"{'Waktu':<8} | {'Penyajian':<9} | {'Total Bayar':>12}"
    )
    print("-" * 76)

    if not data:
        print("Data transaksi masih kosong.")
        return

    for id_tr in sorted(data.keys()):
        info = data[id_tr]
        no_tr = str(info.get("no_transaksi", ""))
        tgl = str(info.get("tanggal", ""))
        wkt = str(info.get("waktu", ""))
        id_pen = info.get("id_kategori_penyajian", 0)
        total_bayar = float(info.get("total_bayar", 0.0))
        print(
            f"{id_tr:<3} | {no_tr:<20} | {tgl:<10} | "
            f"{wkt:<8} | {id_pen:<9} | {total_bayar:>12,.2f}"
        )


def tampilkan_detail_transaksi(id_transaksi: int, info: tipe_rincian) -> None:
    kembalian_val = float(info.get("kembalian", info.get("kembali", 0.0)))
    print(f"\nDetail Transaksi ID {id_transaksi}:")
    print(f"- No Transaksi          : {info.get('no_transaksi', '')}")
    print(f"- Tanggal               : {info.get('tanggal', '')}")
    print(f"- Waktu                 : {info.get('waktu', '')}")
    print(f"- ID User               : {info.get('id_user', 0)}")
    print(f"- ID Kategori Penyajian : {info.get('id_kategori_penyajian', 0)}")
    print(f"- Total Transaksi       : {float(info.get('total_transaksi', 0.0)):,.2f}")
    print(f"- Total Biaya Layanan   : {float(info.get('total_biaya_layanan', 0.0)):,.2f}")
    print(f"- Total Pajak Restoran  : {float(info.get('total_pajak_restoran', 0.0)):,.2f}")
    print(f"- Total Bayar           : {float(info.get('total_bayar', 0.0)):,.2f}")
    print(f"- ID Metode Pembayaran  : {info.get('id_metode_pembayaran', 0)}")
    print(f"- Uang                  : {float(info.get('uang', 0.0)):,.2f}")
    print(f"- Kembalian             : {kembalian_val:,.2f}")
    print(f"- Laba Kotor            : {float(info.get('laba_kotor', 0.0)):,.2f}")


def tampilkan_menu_transaksi() -> None:
    while True:
        data = core.muat_data()
        print("\n=== MENU TRANSAKSI ===")
        print("1. Tampilkan daftar transaksi")
        print("2. Tampilkan detail transaksi berdasarkan ID")
        print("3. Tambah transaksi")
        print("4. Ubah transaksi")
        print("5. Hapus transaksi")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_daftar_transaksi(data)
        elif pilihan == "2":
            try:
                id_tr = int(input("Masukkan ID transaksi: ").strip())
            except ValueError:
                print("ID harus berupa angka.")
                continue
            if id_tr in data:
                tampilkan_detail_transaksi(id_tr, data[id_tr])
            else:
                print("Data transaksi tidak ditemukan.")
        elif pilihan == "3":
            now = datetime.now()
            default_tgl = now.strftime("%Y-%m-%d")
            default_wkt = now.strftime("%H:%M:%S")
            next_id = max(data.keys(), default=0) + 1
            default_no = f"TR-20261209-{next_id:03d}"

            no_tr = input(f"No transaksi [{default_no}]: ").strip() or default_no
            tgl = input(f"Tanggal (YYYY-MM-DD) [{default_tgl}]: ").strip() or default_tgl
            wkt = input(f"Waktu (HH:MM:SS) [{default_wkt}]: ").strip() or default_wkt

            try:
                id_user = int(input("ID User: ").strip())
                id_penyajian = int(input("ID Kategori Penyajian: ").strip())
                total_tr = float(input("Total transaksi: ").strip())
                biaya_layanan = float(input("Total biaya layanan: ").strip())
                pajak_restoran = float(input("Total pajak restoran: ").strip())
                id_metode = int(input("ID Metode Pembayaran: ").strip())
                uang = float(input("Uang diterima: ").strip())
            except ValueError:
                print("Input angka tidak valid.")
                continue

            total_bayar = round(total_tr + biaya_layanan + pajak_restoran, 2)
            kembalian = round(uang - total_bayar, 2)
            laba_kotor = total_bayar

            data[next_id] = {
                "no_transaksi": no_tr,
                "tanggal": tgl,
                "waktu": wkt,
                "id_user": id_user,
                "id_kategori_penyajian": id_penyajian,
                "total_transaksi": round(total_tr, 2),
                "total_biaya_layanan": round(biaya_layanan, 2),
                "total_pajak_restoran": round(pajak_restoran, 2),
                "total_bayar": total_bayar,
                "id_metode_pembayaran": id_metode,
                "uang": round(uang, 2),
                "kembalian": kembalian,
                "laba_kotor": laba_kotor,
            }
            if core.simpan_data(data):
                print("Data transaksi berhasil disimpan.")
            else:
                print("Gagal menyimpan data transaksi.")
        elif pilihan == "4":
            try:
                id_tr = int(input("Masukkan ID transaksi yang diubah: ").strip())
            except ValueError:
                print("ID harus berupa angka.")
                continue
            if id_tr not in data:
                print("Data transaksi tidak ditemukan.")
                continue

            info = data[id_tr]
            no_tr_in = input("No transaksi baru (kosongkan jika tetap): ").strip()
            tgl_in = input("Tanggal baru (kosongkan jika tetap): ").strip()
            wkt_in = input("Waktu baru (kosongkan jika tetap): ").strip()
            id_user_in = input("ID User baru (kosongkan jika tetap): ").strip()
            id_pen_in = input("ID Kategori Penyajian baru (kosongkan jika tetap): ").strip()
            total_tr_in = input("Total transaksi baru (kosongkan jika tetap): ").strip()
            layanan_in = input("Total biaya layanan baru (kosongkan jika tetap): ").strip()
            pajak_in = input("Total pajak restoran baru (kosongkan jika tetap): ").strip()
            metode_in = input("ID Metode Pembayaran baru (kosongkan jika tetap): ").strip()
            uang_in = input("Uang baru (kosongkan jika tetap): ").strip()
            laba_in = input("Laba kotor baru (kosongkan jika ikut total bayar): ").strip()

            try:
                if no_tr_in:
                    info["no_transaksi"] = no_tr_in
                if tgl_in:
                    info["tanggal"] = tgl_in
                if wkt_in:
                    info["waktu"] = wkt_in
                if id_user_in:
                    info["id_user"] = int(id_user_in)
                if id_pen_in:
                    info["id_kategori_penyajian"] = int(id_pen_in)
                if total_tr_in:
                    info["total_transaksi"] = round(float(total_tr_in), 2)
                if layanan_in:
                    info["total_biaya_layanan"] = round(float(layanan_in), 2)
                if pajak_in:
                    info["total_pajak_restoran"] = round(float(pajak_in), 2)
                if metode_in:
                    info["id_metode_pembayaran"] = int(metode_in)
                if uang_in:
                    info["uang"] = round(float(uang_in), 2)

                total_bayar = round(
                    float(info.get("total_transaksi", 0.0))
                    + float(info.get("total_biaya_layanan", 0.0))
                    + float(info.get("total_pajak_restoran", 0.0)),
                    2,
                )
                info["total_bayar"] = total_bayar
                info["kembalian"] = round(float(info.get("uang", 0.0)) - total_bayar, 2)
                if laba_in:
                    info["laba_kotor"] = round(float(laba_in), 2)
                else:
                    info["laba_kotor"] = total_bayar
            except ValueError:
                print("Input angka tidak valid.")
                continue

            if core.simpan_data(data):
                print("Data transaksi berhasil diubah.")
            else:
                print("Gagal mengubah data transaksi.")
        elif pilihan == "5":
            try:
                id_tr = int(input("Masukkan ID transaksi yang dihapus: ").strip())
            except ValueError:
                print("ID harus berupa angka.")
                continue
            if id_tr not in data:
                print("Data transaksi tidak ditemukan.")
                continue
            del data[id_tr]
            if core.simpan_data(data):
                print("Data transaksi berhasil dihapus.")
            else:
                print("Gagal menghapus data transaksi.")
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")


def tampilkan_menu() -> None:
    """Alias agar kompatibel jika dipanggil dengan nama tampilkan_menu."""
    tampilkan_menu_transaksi()