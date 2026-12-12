import utils
from transaksi_detail import core

tipe_rincian = dict[str, int]
tipe_detail = dict[int, tipe_rincian]


def tampilkan_daftar_detail(data: tipe_detail) -> None:

    print("\nDAFTAR DETAIL TRANSAKSI:")
    print(f"{'ID':<3} | {'Transaksi':^9} | {'Hidangan':^8} | {'Harga Jual':>10} | {'Qty':>3} | {'Sub Total':>10}")
    print("-" * 60)

    if not data:
        print("Data detail transaksi masih kosong.")
        return

    for id in data:
        info = data[id]
        print(
            f"{id:<3} | {info['id_transaksi']:^9} | {info['id_hidangan']:^8} | "
            f"{info['harga_jual']:>10} | {info['qty']:>3} | {info['sub_total']:>10}"
        )


def tampilkan_detail_satu(id_detail: int, info: tipe_rincian) -> None:

    print(f"\nDetail Transaksi Detail ID {id_detail}:")
    print(f"- ID Transaksi : {info['id_transaksi']}")
    print(f"- ID Hidangan  : {info['id_hidangan']}")
    print(f"- Harga Jual   : {info['harga_jual']}")
    print(f"- Jumlah       : {info['qty']}")
    print(f"- Sub Total    : {info['sub_total']}")
