"""Tampilan modul Kategori Perhitungan (hanya print dan input)."""
import utils
from kategori_perhitungan import core

tipe_rincian = dict[str, str]
tipe_perhitungan = dict[int, tipe_rincian]


def tampilkan_daftar_perhitungan(data: tipe_perhitungan) -> None:

    print("\nDAFTAR KATEGORI PERHITUNGAN:")
    print(f"{'ID':<3} | {'Keterangan':<20}")
    print("-" * 28)

    if not data:
        print("Data kategori perhitungan masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['keterangan']:<20}")


def tampilkan_detail_perhitungan(id_kategori: int, info: tipe_rincian) -> None:

    print(f"\nDetail Kategori Perhitungan ID {id_kategori}:")
    print(f"- Keterangan : {info['keterangan']}")
