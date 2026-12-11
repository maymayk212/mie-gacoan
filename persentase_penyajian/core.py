import json
from pathlib import Path
from hidangan import core as hidangan_core
from kategori_penyajian import core as penyajian_core

FILE = Path("data/persentase_penyajian.json")

def load():
    if not FILE.exists():
        return []
    return json.loads(FILE.read_text(encoding="utf-8"))

def save(data):
    FILE.parent.mkdir(exist_ok=True)
    FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

def total_hidangan(id_hidangan, kecuali_id=None):
    """Total persentase yang sudah terpakai untuk satu hidangan."""
    return sum(
        d["persentase"] for d in load()
        if d["id_hidangan"] == id_hidangan and d["id"] != kecuali_id
    )

def tambah(id_hidangan, id_penyajian, persentase):
    if not any(h["id"] == id_hidangan for h in hidangan_core.load()):
        return "Hidangan tidak ditemukan."
    if not any(p["id"] == id_penyajian for p in penyajian_core.load()):
        return "Kategori penyajian tidak ditemukan."
    if not 0 < persentase <= 100:
        return "Persentase harus antara 1 sampai 100."
    if any(d["id_hidangan"] == id_hidangan and d["id_penyajian"] == id_penyajian for d in load()):
        return "Kombinasi hidangan dan penyajian ini sudah ada, pakai menu Ubah."
    if total_hidangan(id_hidangan) + persentase > 100:
        sisa = 100 - total_hidangan(id_hidangan)
        return f"Total melebihi 100%. Sisa yang boleh dipakai: {sisa}%."

    data = load()
    new_id = max((d["id"] for d in data), default=0) + 1
    data.append({
        "id": new_id,
        "id_hidangan": id_hidangan,
        "id_penyajian": id_penyajian,
        "persentase": persentase,
    })
    save(data)
    return None  # None = sukses

def ubah(id_, persentase_baru):
    data = load()
    for d in data:
        if d["id"] == id_:
            if not 0 < persentase_baru <= 100:
                return "Persentase harus antara 1 sampai 100."
            if total_hidangan(d["id_hidangan"], kecuali_id=id_) + persentase_baru > 100:
                return "Total melebihi 100%."
            d["persentase"] = persentase_baru
            save(data)
            return None
    return "ID tidak ditemukan."

def hapus(id_):
    data = load()
    baru = [d for d in data if d["id"] != id_]
    save(baru)
    return len(baru) != len(data)