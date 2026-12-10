import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = PROJECT_DIR / "data"

def importar_fichero(nombre: str):
    file = DATA_DIR / f"{nombre}.json"
    try:
        with file.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        f.touch()
        return ""
    except json.decoder.JSONDecodeError:
        return ""

def exportar_fichero(nombre: str, data):
    file = DATA_DIR / f"{nombre}.json"
    with file.open("w") as f:
        json.dump(data, f, indent=4)