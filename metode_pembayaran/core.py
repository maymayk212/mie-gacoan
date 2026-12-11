import json
from pathlib import Path

FILE = Path("data/metode_pembayaran.json")

def load():
    if not FILE.exists():
        return []
    return json.loads(FILE.read_text(encoding="utf-8"))

def save(data):
    FILE.parent.mkdir(exist_ok=True)
    FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

def tambah(nama):
    data = load()
    new_id = max((d["id"] for d in data), default=0) + 1
    data.append({"id": new_id, "nama": nama})
    save(data)

def ubah(id_, nama_baru):
    data = load()
    for d in data:
        if d["id"] == id_:
            d["nama"] = nama_baru
            save(data)
            return True
    return False

def hapus(id_):
    data = load()
    baru = [d for d in data if d["id"] != id_]
    save(baru)
    return len(baru) != len(data)