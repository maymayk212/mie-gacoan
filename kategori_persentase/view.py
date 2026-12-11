from kategori_persentase import core

def tampilkan_kategori_persentase() -> None:
    print(f"\nKATEGORI PERSENTASE")
    print(f"{'ID':<3} | {'ID Perhitungan':<15} | {'Kategori':<20} | {'Persen':<8}")
    print("-" * 54)
    for id_d, info in data.items():
        print(f"{id_d:<3} | {info['id_kategori_perhitungan']:<15} | {info['kategori']:<20} | {info['persen']:<8}")