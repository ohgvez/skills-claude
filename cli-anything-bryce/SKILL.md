---
name: cli-anything-bryce
description: Bryce 3D 6.3 dalla riga di comando - genera terreni (heightmap PGM/PNG, mesh OBJ) da importare in Bryce e apre il programma. Usa quando l'utente chiede paesaggi, terreni, montagne, isole o altro per Bryce.
---

# Bryce 3D (CLI parziale)

**Limite:** Bryce non ha scripting, API o opzioni da riga di comando. Questo CLI **non lo comanda**: prepara i file e apre il programma. Camera, luci, materiali e render si fanno a mano nell'interfaccia (o con il computer use, a clic).

## Comandi

```powershell
bryce-cli info
bryce-cli terrain montagne -o "D:\PROGETTI AI\bryce\monti" --size 512 --seed 7 --obj
bryce-cli open "percorso\scena.br6"
```

- Tipi: `montagne`, `isola`, `canyon`, `colline`, `vulcano`. Stesso `--seed` = stesso terreno.
- `--size` 128, 256, 512, 1024. `--obj` scrive anche la mesh (lato massimo 256).
- `--json` prima del sottocomando per un risultato leggibile da programma.
- Se `bryce-cli` non e' nel PATH: `python <cartella di questa skill>\bryce_cli.py ...`
- Bryce in un altro percorso: variabile `BRYCE_EXE`.

## Portare il terreno in Bryce (a mano)

- **OBJ:** File > Import Object, scegli il `.obj`.
- **Heightmap:** crea un terreno, aprilo nel Terrain Editor e carica il `.png` (o il `.pgm` a 16 bit) come immagine.

L'importazione in Bryce non e' ancora stata verificata: alla prima prova controlla il risultato e aggiorna questa nota.
