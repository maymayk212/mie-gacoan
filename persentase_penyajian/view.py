from . import core
from hidangan import core as hidangan_core
from kategori_penyajian import core as penyajian_core

def nama_hidangan(id_):
    for h in hidangan_core.load():
        if h["id"] == id_:
            return h["nama"]
    return "-"

def nama_penyajian(id_):
    for p in penyajian_core.load():
        if p["id"] == id_:
            return p["nama"]
    return "-"

def tampil():
    data = core.load()
    if not data:
        print("Belum ada data persentase penyajian.")
        return
    for d in data:
        print(
            f"{d['id']}. {nama_hidangan(d['id_hidangan'])} | "
            f"{nama_penyajian(d['id_penyajian'])} | {d['persentase']}%"
        )

def menu():
    while True:
        print("\n=== Persentase Penyajian ===")
        print("1. Lihat\n2. Tambah\n3. Ubah\n4. Hapus\n0. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            tampil()

        elif pilih == "2":
            if not hidangan_core.load() or not penyajian_core.load():
                print("Isi data Hidangan dan Kategori Penyajian dulu.")
                continue
            print("Pilih hidangan:")
            for h in hidangan_core.load():
                print(f"  {h['id']}. {h['nama']}")
            print("Pilih kategori penyajian:")
            for p in penyajian_core.load():
                print(f"  {p['id']}. {p['nama']}")
            try:
                id_h = int(input("ID hidangan: "))
                id_p = int(input("ID penyajian: "))
                persen = float(input("Persentase (%): "))
            except ValueError:
                print("Input harus berupa angka.")
                continue
            error = core.tambah(id_h, id_p, persen)
            print(error if error else "Berhasil ditambah.")

        elif pilih == "3":
            tampil()
            try:
                id_ = int(input("ID yang diubah: "))
                persen = float(input("Persentase baru (%): "))
            except ValueError:
                print("Input harus berupa angka.")
                continue
            error = core.ubah(id_, persen)
            print(error if error else "Berhasil diubah.")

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