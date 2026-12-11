import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str]
tipe_perhitungan = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/kategori_perhitungan.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_perhitungan) -> bool:

    try:
        os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            # Konversi dictionary ke json (key int otomatis menjadi string)
            json.dump(data, file, indent=4)
    except OSError:
        return False
    return True


# Memuat data dari file JSON
def muat_data() -> tipe_perhitungan:

    # Jika file data/kategori_perhitungan.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json, jika isinya rusak maka dianggap kosong
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data_mentah: dict[str, tipe_rincian] = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}

    hasil: tipe_perhitungan = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        try:
            hasil[int(id_str)] = data_mentah[id_str]
        except ValueError:
            continue
    return hasil


# Variable yang berisi daftar kategori perhitungan -> dimuat dari file json
daftar_perhitungan: tipe_perhitungan = muat_data()


# Mengambil semua data kategori perhitungan untuk ditampilkan ke view
def ambil_semua_perhitungan() -> tipe_perhitungan:
    return daftar_perhitungan


# Mengecek apakah ID terdaftar, dipakai modul lain (Kategori Persentase)
def id_ada(id_perhitungan: int) -> bool:
    return id_perhitungan in daftar_perhitungan


# Mengembalikan data tertentu ke view berdasarkan ID
def cari_perhitungan_id(id_perhitungan: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_perhitungan not in daftar_perhitungan:
        return None, f"Kategori perhitungan dengan ID {id_perhitungan} tidak ditemukan."
    else:
        return daftar_perhitungan[id_perhitungan], "Data ditemukan."


# Mengembalikan data tertentu ke view berdasarkan keterangan
def cari_perhitungan_nama(keterangan: str) -> tuple[tipe_perhitungan, str]:

    hasil: tipe_perhitungan = {}

    # Menghilangkan spasi lebih di awal atau akhir teks
    kata_bersih: str = keterangan.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian berdasarkan keterangan
    for id in daftar_perhitungan:
        info: tipe_rincian = daftar_perhitungan[id]
        nama: str = info["keterangan"]
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Kategori perhitungan dengan keterangan {keterangan} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."
