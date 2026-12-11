from . import core
from kategori import core as kategori_core

def nama_kategori(id_kategori):
    for k in kategori_core.load():
        if k["id"] == id_kategori:
            return k["nama"]
    return "-"

def tampil():
    data = core.load()
    if not data:
        print("Belum ada data hidangan.")
        return
    for d in data:
        print(f"{d['id']}. {d['nama']} | Rp{d['harga']:,} | {nama_kategori(d['id_kategori'])}")

def tampil_kategori():
    for k in kategori_core.load():
        print(f"  {k['id']}. {k['nama']}")

def menu():
    while True:
        print("\n=== Hidangan ===")
        print("1. Lihat\n2. Tambah\n3. Ubah\n4. Hapus\n0. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            tampil()

        elif pilih == "2":
            if not kategori_core.load():
                print("Isi data Kategori dulu sebelum tambah hidangan.")
                continue
            nama = input("Nama hidangan: ").strip()
            try:
                harga = int(input("Harga: "))
                print("Pilih kategori:")
                tampil_kategori()
                id_kat = int(input("ID kategori: "))
            except ValueError:
                print("Harga dan ID harus berupa angka.")
                continue
            print("Berhasil ditambah." if core.tambah(nama, harga, id_kat) else "ID kategori tidak ditemukan.")

        elif pilih == "3":
            tampil()
            try:
                id_ = int(input("ID yang diubah: "))
                nama = input("Nama baru: ").strip()
                harga = int(input("Harga baru: "))
            except ValueError:
                print("Input harus angka untuk ID dan harga.")
                continue
            print("Berhasil diubah." if core.ubah(id_, nama, harga) else "ID tidak ditemukan.")

        elif pilih == "4":
            tampil()
            try:
                id_ = int(input("ID yang dihapus: "))
            except ValueError:
                print("ID harus angka.")
                continue
            print("Berhasil dihapus." if core.hapus(id_) else "ID tidak ditemukan.")

        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")
            