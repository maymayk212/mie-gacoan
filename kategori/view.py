"""VIEW Kategori: menu, input, dan tampilan."""

from kategori import core
from shared.errors import DataError
from shared.helpers import (input_id, input_wajib, jalankan_menu, konfirmasi)


def _tabel(data):
    if not data:
        print("Belum ada data kategori.")
        return
    print(f"\n{'ID':<4}{'Nama Kategori':<25}Deskripsi")
    print("-" * 60)
    for d in data:
        print(f"{d['id']:<4}{d['nama_kategori'][:23]:<25}{d['deskripsi'] or '-'}")


def tampil():
    _tabel(core.semua())


def tambah():
    try:
        core.tambah(input_wajib("Nama kategori : "), input("Deskripsi     : "))
        print("Kategori berhasil ditambahkan.")
    except DataError as e:
        print(f"Gagal: {e}")


def ubah():
    tampil()
    id_ = input_id("\nID yang diubah: ")
    item = core.ambil(id_) if id_ is not None else None
    if not item:
        print("ID tidak ditemukan.")
        return
    print("(kosongkan untuk tidak mengubah)")
    nama = input(f"Nama kategori [{item['nama_kategori']}]: ").strip() or None
    deskripsi = input(f"Deskripsi [{item['deskripsi'] or '-'}]: ").strip() or None
    try:
        core.ubah(id_, nama, deskripsi)
        print("Data berhasil diubah.")
        print("Catatan: hidangan yang memakai nama lama perlu disesuaikan manual.")
    except DataError as e:
        print(f"Gagal: {e}")


def hapus():
    tampil()
    id_ = input_id("\nID yang dihapus: ")
    if id_ is None or not konfirmasi("Yakin hapus?"):
        print("Dibatalkan.")
        return
    try:
        core.hapus(id_)
        print("Kategori dihapus.")
    except DataError as e:
        print(f"Gagal: {e}")


def cari():
    hasil = core.cari(input_wajib("Cari nama kategori: "))
    _tabel(hasil) if hasil else print("Data tidak ditemukan.")


def menu():
    jalankan_menu("KATEGORI", [
        ("Tambah", tambah), ("Tampilkan", tampil), ("Ubah", ubah),
        ("Hapus", hapus), ("Cari", cari),
    ])
