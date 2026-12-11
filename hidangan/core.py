import json
from pathlib import Path
from kategori import core as kategori_core

FILE = Path("data/hidangan.json")

def load():
    if not FILE.exists():
        return []
    return json.loads(FILE.read_text(encoding="utf-8"))

def save(data):
    FILE.parent.mkdir(exist_ok=True)
    FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

def tambah(nama, harga, id_kategori):
    if not any(k["id"] == id_kategori for k in kategori_core.load()):
        return False  # kategori belum ada
    data = load()
    new_id = max((d["id"] for d in data), default=0) + 1
    data.append({"id": new_id, "nama": nama, "harga": harga, "id_kategori": id_kategori})
    save(data)
    return True