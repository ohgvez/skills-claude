"""Installa in Blender gli zip di blender-addons/zip. Lo lancia AGGIORNA-BLENDER.bat.

Uso a mano: blender --background --python installa.py
Gli zip gia' installati e non cambiati vengono saltati.
"""
import hashlib
import json
import sys
import zipfile
from pathlib import Path

import bpy
import addon_utils  # dopo bpy: esiste solo dentro Blender

QUI = Path(__file__).resolve().parent
STATO = Path(bpy.utils.user_resource("CONFIG", create=True)) / "blender-addons-installati.json"
# Add-on gia' inclusi in Blender: non hanno zip, vanno solo attivati.
INCLUSI = ["node_wrangler"]


def id_estensione(percorso):
    """Id se lo zip e' un'estensione (Blender 4.2+), None se e' un add-on vecchio stile."""
    import tomllib
    with zipfile.ZipFile(percorso) as z:
        nomi = [n for n in z.namelist() if n.split("/")[-1] == "blender_manifest.toml" and n.count("/") <= 1]
        if not nomi:
            return None
        return tomllib.loads(z.read(min(nomi, key=len)).decode("utf-8"))["id"]


def modulo_vecchio_stile(percorso):
    with zipfile.ZipFile(percorso) as z:
        radici = {n.split("/")[0] for n in z.namelist() if n.strip("/") and not n.startswith("__MACOSX")}
    if len(radici) != 1:
        raise RuntimeError("zip non valido: deve contenere una sola cartella o un solo file .py")
    return radici.pop().removesuffix(".py")


def installa(percorso):
    ident = id_estensione(percorso)
    if ident:
        modulo = f"bl_ext.user_default.{ident}"
        bpy.ops.extensions.package_install_files(
            filepath=str(percorso), repo="user_default", enable_on_install=True, overwrite=True)
    else:
        modulo = modulo_vecchio_stile(percorso)
        bpy.ops.preferences.addon_install(filepath=str(percorso), overwrite=True)
        bpy.ops.preferences.addon_enable(module=modulo)
    if not addon_utils.check(modulo)[1]:
        raise RuntimeError("copiato ma non si attiva: forse non e' compatibile con questa versione")
    return modulo


def main():
    try:
        stato = json.loads(STATO.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        stato = {}
    zips = sorted((QUI / "zip").glob("*.zip"))
    errori = 0
    print(f"\nBlender {bpy.app.version_string}: {len(zips)} plugin nella cartella")
    for z in zips:
        impronta = hashlib.sha256(z.read_bytes()).hexdigest()
        if stato.get(z.name) == impronta:
            print(f"  =  {z.name}: gia' installato")
            continue
        try:
            modulo = installa(z)
        except Exception as e:
            errori += 1
            print(f"  X  {z.name}: {e}")
        else:
            stato[z.name] = impronta
            print(f"  OK {z.name} ({modulo})")
    for modulo in INCLUSI:
        if not addon_utils.check(modulo)[1]:
            addon_utils.enable(modulo, default_set=True)
        if addon_utils.check(modulo)[1]:
            print(f"  OK {modulo} (incluso in Blender)")
        else:
            errori += 1
            print(f"  X  {modulo}: incluso in Blender ma non si attiva")
    bpy.ops.wm.save_userpref()
    STATO.write_text(json.dumps(stato, indent=1), encoding="utf-8")
    print(f"Fine. Errori: {errori}")
    return 1 if errori else 0


if __name__ == "__main__":
    codice = main()
    sys.stdout.flush()
    if codice:
        sys.exit(codice)
