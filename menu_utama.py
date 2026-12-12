"""Menu utama mie-gacoan."""

from hidangan import view as hidangan_view
from kategori import view as kategori_view
from kategori_penyajian import view as kategori_penyajian_view
from kategori_persentase import view as kategori_persentase_view
from metode_pembayaran import view as metode_pembayaran_view
from persentase_penyajian import view as persentase_penyajian_view
from shared.helpers import jalankan_menu
from transaksi import view as transaksi_view


def menu_utama():
    jalankan_menu("MENU UTAMA MIE GACOAN", [
        ("Kategori Persentase", kategori_persentase_view.menu),
        ("Transaksi", transaksi_view.menu),
        ("Hidangan", hidangan_view.menu),
        ("Kategori", kategori_view.menu),
        ("Metode Pembayaran", metode_pembayaran_view.menu),
        ("Persentase Penyajian", persentase_penyajian_view.menu),
        ("Kategori Penyajian", kategori_penyajian_view.menu),
    ])
