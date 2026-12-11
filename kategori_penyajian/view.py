import core

def tampilkan_kategori_penyajian(data) -> None:
    print(f"\nKATEGORI PENYAJIAN")
    print(f"{'ID:<3'} | {'Keterangan':<20}")
    print("-" * 30)
    for id_d, info in data.items():
        print(f"{id_d:<3} | {info['keterangan']:<20}")