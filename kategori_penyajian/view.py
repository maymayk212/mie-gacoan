"""Tampilan modul Kategori Penyajian (hanya print dan input)."""

from kategori_penyajian import core

tipe_rincian = core.tipe_rincian
tipe_penyajian = core.tipe_penyajian


def tampilkan_daftar_penyajian(data: tipe_penyajian) -> None:
    print("\nDAFTAR KATEGORI PENYAJIAN:")
    print(f"{'ID':<3} | {'Keterangan':<20}")
    print("-" * 26)

    if not data:
        print("Data kategori penyajian masih kosong.")
        return

    for id_kat in sorted(data.keys()):
        info = data[id_kat]
        print(f"{id_kat:<3} | {info.get('keterangan', ''):<20}")


def tampilkan_detail_penyajian(id_kategori: int, info: tipe_rincian) -> None:
    print(f"\nDetail Kategori Penyajian ID {id_kategori}:")
    print(f"- Keterangan : {info.get('keterangan', '')}")


def tampilkan_menu_kategori_penyajian() -> None:
    while True:
        data = core.muat_data()
        print("\n=== MENU KATEGORI PENYAJIAN ===")
        print("1. Tampilkan daftar")
        print("2. Tampilkan detail berdasarkan ID")
        print("3. Tambah kategori penyajian")
        print("4. Ubah kategori penyajian")
        print("5. Hapus kategori penyajian")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_daftar_penyajian(data)
        elif pilihan == "2":
            try:
                id_kat = int(input("Masukkan ID: ").strip())
            except ValueError:
                print("ID harus berupa angka.")
                continue
            if id_kat in data:
                tampilkan_detail_penyajian(id_kat, data[id_kat])
            else:
                print("Data tidak ditemukan.")
        elif pilihan == "3":
            keterangan = input("Masukkan keterangan: ").strip()
            if not keterangan:
                print("Keterangan tidak boleh kosong.")
                continue
            next_id = max(data.keys(), default=0) + 1
            data[next_id] = {"keterangan": keterangan}
            if core.simpan_data(data):
                print("Data berhasil disimpan.")
            else:
                print("Gagal menyimpan data.")
        elif pilihan == "4":
            try:
                id_kat = int(input("Masukkan ID yang diubah: ").strip())
            except ValueError:
                print("ID harus berupa angka.")
                continue
            if id_kat not in data:
                print("Data tidak ditemukan.")
                continue
            keterangan = input("Masukkan keterangan baru: ").strip()
            if not keterangan:
                print("Keterangan tidak boleh kosong.")
                continue
            data[id_kat]["keterangan"] = keterangan
            if core.simpan_data(data):
                print("Data berhasil diubah.")
            else:
                print("Gagal mengubah data.")
        elif pilihan == "5":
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