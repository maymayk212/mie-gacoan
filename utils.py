"""Fungsi bantu bersama untuk semua modul."""
import os


def bersihkan_layar() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def input_angka(pesan: str) -> int:
    """Minta input sampai pengguna memasukkan angka bulat."""
    while True:
        try:
            return int(input(pesan).strip())
        except ValueError:
            print("Input harus berupa angka.")


def input_ya_tidak(pesan: str) -> bool:
    """Minta input y/n, kembalikan True untuk y."""
    while True:
        jawab: str = input(pesan).strip().lower()
        if jawab in ("y", "n"):
            return jawab == "y"
        print("Masukkan y atau n.")
