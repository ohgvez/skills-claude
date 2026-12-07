"""CLI per Bryce 3D 6.3: prepara file che Bryce importa e apre il programma.

Bryce non ha scripting ne' opzioni da riga di comando: questo strumento NON lo comanda.
Solo libreria standard di Python.
"""
import argparse
import json
import math
import os
import random
import struct
import subprocess
import sys
import zlib
from pathlib import Path

BRYCE = Path(os.environ.get("BRYCE_EXE", r"E:\BRYCE 3D\Bryce6.exe"))
KINDS = ("montagne", "isola", "canyon", "colline", "vulcano")


def _noise_layer(size, cells, rng):
    grid = [[rng.random() for _ in range(cells + 1)] for _ in range(cells + 1)]
    axis = []
    for i in range(size):
        f = i * cells / size
        c = int(f)
        t = f - c
        axis.append((c, t * t * (3 - 2 * t)))
    out = []
    for cy, ty in axis:
        a, b = grid[cy], grid[cy + 1]
        row = [a[x] + (b[x] - a[x]) * ty for x in range(cells + 1)]
        out.append([row[cx] + (row[cx + 1] - row[cx]) * tx for cx, tx in axis])
    return out


def terrain(kind, size, seed):
    """Griglia size x size con altezze tra 0 e 1."""
    rng = random.Random(seed)
    height = [[0.0] * size for _ in range(size)]
    amp, cells = 1.0, 4
    while cells <= size // 2:
        layer = _noise_layer(size, cells, rng)
        for y in range(size):
            h, n = height[y], layer[y]
            for x in range(size):
                v = n[x]
                if kind in ("montagne", "canyon"):  # creste affilate
                    v = (1 - abs(2 * v - 1)) ** 2
                h[x] += v * amp
        amp *= 0.35 if kind == "colline" else 0.5
        cells *= 2

    _normalize(height)
    for y in range(size):
        for x in range(size):
            r = math.hypot(x / (size - 1) - 0.5, y / (size - 1) - 0.5) * 2  # 0 centro, 1 bordo
            v = height[y][x]
            if kind == "isola":
                v *= max(0.0, 1 - r ** 2)
            elif kind == "vulcano":
                cone = max(0.0, 1 - r)
                crater = max(0.0, 1 - r / 0.18)
                v = cone ** 1.4 - 0.5 * crater + 0.4 * (v - 0.5) * cone  # fianchi rocciosi
            elif kind == "canyon":
                v = round(v * 6) / 6 * 0.8 + v * 0.2  # terrazze
            else:  # montagne e colline: sfumano ai bordi
                v *= min(1.0, max(0.0, (1 - r) * 2.5))
            height[y][x] = v
    _normalize(height)
    return height


def _normalize(grid):
    lo = min(map(min, grid))
    span = (max(map(max, grid)) - lo) or 1.0
    for row in grid:
        row[:] = [(v - lo) / span for v in row]


def write_pgm16(path, grid):
    size = len(grid)
    with open(path, "wb") as f:
        f.write(f"P5\n{size} {size}\n65535\n".encode("ascii"))
        for row in grid:
            f.write(struct.pack(f">{size}H", *(int(v * 65535 + 0.5) for v in row)))


def write_png(path, grid):
    size = len(grid)
    raw = b"".join(b"\x00" + bytes(int(v * 255 + 0.5) for v in row) for row in grid)

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))

    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 0, 0, 0, 0)))
        f.write(chunk(b"IDAT", zlib.compress(raw, 9)))
        f.write(chunk(b"IEND", b""))


def write_obj(path, grid, width=100.0, height=25.0):
    size = len(grid)
    step = width / (size - 1)
    with open(path, "w", encoding="ascii", newline="\n") as f:
        f.write("o terreno\n")
        for z, row in enumerate(grid):
            for x, v in enumerate(row):
                f.write(f"v {x * step - width / 2:.4f} {v * height:.4f} {z * step - width / 2:.4f}\n")
        for z in range(size - 1):
            for x in range(size - 1):
                a = z * size + x + 1
                b, c, d = a + 1, a + size, a + size + 1
                f.write(f"f {a} {c} {b}\nf {b} {c} {d}\n")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="bryce-cli", description=__doc__.splitlines()[0])
    ap.add_argument("--json", action="store_true", help="risultato in JSON")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("info", help="dove sta Bryce")
    t = sub.add_parser("terrain", help="genera un terreno (PGM 16 bit + PNG, OBJ a richiesta)")
    t.add_argument("kind", choices=KINDS)
    t.add_argument("-o", "--out", required=True, help="percorso senza estensione")
    t.add_argument("--size", type=int, choices=(128, 256, 512, 1024), default=512)
    t.add_argument("--seed", type=int, default=1)
    t.add_argument("--obj", action="store_true", help="scrive anche la mesh OBJ (max 256 di lato)")
    o = sub.add_parser("open", help="apre Bryce, con una scena se indicata")
    o.add_argument("scene", nargs="?")
    args = ap.parse_args(argv)

    if args.cmd == "info":
        result = {"bryce": str(BRYCE), "installato": BRYCE.is_file()}
    elif args.cmd == "terrain":
        base = Path(args.out).resolve()
        base.parent.mkdir(parents=True, exist_ok=True)
        grid = terrain(args.kind, args.size, args.seed)
        files = [f"{base}.pgm", f"{base}.png"]
        write_pgm16(files[0], grid)
        write_png(files[1], grid)
        if args.obj:
            step = max(1, args.size // 256)
            write_obj(f"{base}.obj", [row[::step] for row in grid[::step]])
            files.append(f"{base}.obj")
        result = {"tipo": args.kind, "lato": args.size, "seed": args.seed, "file": files}
    else:
        if not BRYCE.is_file():
            sys.exit(f"Bryce non trovato: {BRYCE} (imposta BRYCE_EXE)")
        command = [str(BRYCE)]
        if args.scene:
            scene = Path(args.scene).resolve()
            if not scene.is_file():
                sys.exit(f"Scena non trovata: {scene}")
            command.append(str(scene))
        subprocess.Popen(command, cwd=str(BRYCE.parent))
        result = {"avviato": command}

    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        for key, value in result.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
