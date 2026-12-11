from . import core

def tampil():
    data = core.load()
    if not data:
        print("Belum ada data.")
        return
    for d in data:
        print(f"{d['id']}. {d['nama']}")

def menu():
    while True:
        print("\n=== Metode Pembayaran ===")
        print("1. Lihat\n2. Tambah\n3. Ubah\n4. Hapus\n0. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            tampil()
        elif pilih == "2":
            core.tambah(input("Nama: ").strip())
            print("Berhasil ditambah.")
        elif pilih == "3":
            tampil()
            id_ = int(input("ID yang diubah: "))
            ok = core.ubah(id_, input("Nama baru: ").strip())
            print("Berhasil diubah." if ok else "ID tidak ditemukan.")
        elif pilih == "4":
            tampil()
            id_ = int(input("ID yang dihapus: "))
            print("Berhasil dihapus." if core.hapus(id_) else "ID tidak ditemukan.")
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")
            