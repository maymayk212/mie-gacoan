"""Tampilan modul Kategori Persentase (hanya print dan input)."""

from kategori_persentase import core

tipe_rincian = core.tipe_rincian
tipe_persentase = core.tipe_persentase


def tampilkan_daftar_persentase(data: tipe_persentase) -> None:
    print("\nDAFTAR KATEGORI PERSENTASE:")
    print(f"{'ID':<3} | {'ID KP':<5} | {'Kategori':<22} | {'Persen':>8}")
    print("-" * 49)

    if not data:
        print("Data kategori persentase masih kosong.")
        return

    for id_kat in sorted(data.keys()):
        info = data[id_kat]
        id_kp = info.get("id_kategori_perhitungan", 0)
        kategori = info.get("kategori", "")
        persen = info.get("persen", 0.0)
        print(f"{id_kat:<3} | {id_kp:<5} | {str(kategori):<22} | {float(persen):>8}")


def tampilkan_detail_persentase(id_kategori: int, info: tipe_rincian) -> None:
    print(f"\nDetail Kategori Persentase ID {id_kategori}:")
    print(f"- ID Kategori Perhitungan : {info.get('id_kategori_perhitungan', 0)}")
    print(f"- Kategori                 : {info.get('kategori', '')}")
    print(f"- Persen                   : {info.get('persen', 0.0)}%")


def tampilkan_menu_kategori_persentase() -> None:
    while True:
        data = core.muat_data()
        print("\n=== MENU KATEGORI PERSENTASE ===")
        print("1. Tampilkan daftar")
        print("2. Filter berdasarkan ID Kategori Perhitungan")
        print("3. Tampilkan detail berdasarkan ID")
        print("4. Tambah kategori persentase")
        print("5. Ubah kategori persentase")
        print("6. Hapus kategori persentase")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_daftar_persentase(data)
        elif pilihan == "2":
            try:
                id_kp = int(input("Masukkan ID Kategori Perhitungan: ").strip())
            except ValueError:
                print("ID harus berupa angka.")
                continue
            filtered = {
                k: v
                for k, v in data.items()
                if int(v.get("id_kategori_perhitungan", 0)) == id_kp
            }
            tampilkan_daftar_persentase(filtered)
        elif pilihan == "3":
            try:
                id_kat = int(input("Masukkan ID: ").strip())
            except ValueError:
                print("ID harus berupa angka.")
                continue
            if id_kat in data:
                tampilkan_detail_persentase(id_kat, data[id_kat])
            else:
                print("Data tidak ditemukan.")
        elif pilihan == "4":
            try:
                id_kp = int(input("Masukkan ID Kategori Perhitungan: ").strip())
                kategori = input("Masukkan nama kategori: ").strip()
                persen = float(input("Masukkan nilai persen: ").strip())
            except ValueError:
                print("Input angka tidak valid.")
                continue
            if not kategori:
                print("Kategori tidak boleh kosong.")
                continue
            next_id = max(data.keys(), default=0) + 1
            data[next_id] = {
                "id_kategori_perhitungan": id_kp,
                "kategori": kategori,
                "persen": persen,
            }
            if core.simpan_data(data):
                print("Data berhasil disimpan.")
            else:
                print("Gagal menyimpan data.")
        elif pilihan == "5":
            try:
                id_kat = int(input("Masukkan ID yang diubah: ").strip())
            except ValueError:
                print("ID harus berupa angka.")
                continue
            if id_kat not in data:
                print("Data tidak ditemukan.")
                continue
            id_kp_in = input("ID Kategori Perhitungan baru (kosongkan jika tetap): ").strip()
            kategori_in = input("Kategori baru (kosongkan jika tetap): ").strip()
            persen_in = input("Persen baru (kosongkan jika tetap): ").strip()
            try:
                if id_kp_in:
                    data[id_kat]["id_kategori_perhitungan"] = int(id_kp_in)
                if kategori_in:
                    data[id_kat]["kategori"] = kategori_in
                if persen_in:
                    data[id_kat]["persen"] = float(persen_in)
            except ValueError:
                print("Input angka tidak valid.")
                continue
            if core.simpan_data(data):
                print("Data berhasil diubah.")
            else:
                print("Gagal mengubah data.")
        elif pilihan == "6":
            try:
                id_kat = int(input("Masukkan ID yang dihapus: ").strip())
            except ValueError:
                print("ID harus berupa angka.")
                continue
            if id_kat not in data:
                print("Data tidak ditemukan.")
                continue
            del data[id_kat]
            if core.simpan_data(data):
                print("Data berhasil dihapus.")
            else:
                print("Gagal menghapus data.")
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")