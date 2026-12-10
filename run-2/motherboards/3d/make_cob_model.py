#!/usr/bin/env python3
"""Rebuild the COB 3D model that sits on the motherboard's mezzanine receptacle (J102).

Exports a run-2 COB board to STEPZ with its copper, silkscreen and solder mask,
origin at the COB's plug centre, then swaps KiCad's default export colours for
dark green mask and ENIG gold so it looks like the real part.

    python make_cob_model.py [COB.kicad_pcb] [OUT.stpz]

Defaults: ../../1x1-cob/1x1-mezzanine.kicad_pcb -> cob_1x1-mezzanine.stpz (this folder).
The plug's own 3D model comes from KICAD9_3DMODEL_DIR (the kicad_lib repo); set it
before running or the plug is left out of the export.

J102 places the model at offset (0, 0, 3.0) mm (the 3.0 mm mated stack height),
rotation Z 90 deg, so the COB sits upright with its pin-1 hole at the bottom-left.
"""
import gzip
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "../../1x1-cob/1x1-mezzanine.kicad_pcb"
out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "cob_1x1-mezzanine.stpz"

KICAD_CLI = shutil.which("kicad-cli") or r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe"

# Old colour -> new colour (KiCad 10 STEP export defaults).
SWAP = {
    (0.854, 0.803, 0.0): (0.80, 0.64, 0.24),    # copper
    (0.735, 0.735, 0.735): (0.86, 0.70, 0.30),  # pad finish -> ENIG
    (0.313, 0.484, 0.410): (0.07, 0.24, 0.15),  # solder mask
    (0.679, 0.701, 0.574): (0.05, 0.17, 0.10),  # board body (seen through the mask)
}


def plug_centre(pcb_text):
    """Position of the 70-pin plug footprint (PBB40C) in board mm."""
    m = re.search(r'\(footprint "[^"]*PBB40C[^"]*"(?:.|\n)*?\(at ([-\d.]+) ([-\d.]+)', pcb_text)
    return float(m.group(1)), float(m.group(2))


def recolour(text):
    def repl(m):
        rgb = tuple(float(v) for v in m.group(2, 3, 4))
        for old, new in SWAP.items():
            if all(abs(a - b) < 0.002 for a, b in zip(rgb, old)):
                return f"{m.group(1)}{new[0]},{new[1]},{new[2]})"
        return m.group(0)
    return re.sub(r"(COLOUR_RGB\('[^']*',)([-\d.E+]+),([-\d.E+]+),([-\d.E+]+)\)", repl, text)


def main():
    x, y = plug_centre(src.read_text(encoding="utf-8"))
    if "KICAD9_3DMODEL_DIR" not in os.environ:
        print("warning: KICAD9_3DMODEL_DIR not set; the plug connector model may be missing")
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / "cob.stpz"
        subprocess.run([KICAD_CLI, "pcb", "export", "stpz", "--force",
                        "--user-origin", f"{x}x{y}mm",
                        "--include-tracks", "--include-pads", "--include-zones",
                        "--include-silkscreen", "--include-soldermask",
                        "-o", str(raw), str(src)], check=True)
        text = gzip.open(raw, "rt").read()
    with gzip.open(out, "wt") as f:
        f.write(recolour(text))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
