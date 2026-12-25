#!/usr/bin/env python3
import uuid

def uid():
    return str(uuid.uuid4())

# ==========================================================
# TABLE DES EMPREINTES KICAD 9.0
# ==========================================================
FOOTPRINTS = {
    "Custom:BPW34S": "OptoDevice:Osram_BPW34S-SMD",
    "Custom:R_0805": "Resistor_SMD:R_0805_2012Metric",
    "Custom:C_0805": "Capacitor_SMD:C_0805_2012Metric",
    "Custom:TLV274": "Package_SO:TSSOP-14_4.4x5mm_P0.65mm",
    "Custom:FPC_22": "Connector_FFC-FPC:TE_2-1734839-2_1x22-1MP_P0.5mm_Horizontal",
}

# ==========================================================
# DEFINITIONS DE SYMBOLES AUTONOMES (KiCad 9.0)
# ==========================================================
LIB_SYMBOLS = """
  (lib_symbols
    (symbol "Custom:BPW34S" (pin_numbers hide) (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "D" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "BPW34S" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "OptoDevice:Osram_BPW34S-SMD" (at 0 -5.08 0) (effects (font (size 1.27 1.27)) (hide yes)))
      (symbol "BPW34S_0_1"
        (polyline (pts (xy -1.27 -1.27) (xy -1.27 1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy 1.27 -1.27) (xy 1.27 1.27) (xy -1.27 0) (xy 1.27 -1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "BPW34S_1_1"
        (pin passive line (at -3.81 0 0) (length 2.54) (name "K" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 3.81 0 180) (length 2.54) (name "A" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Custom:R_0805" (pin_numbers hide) (pin_names (offset 0)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "R" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "Rf" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "Resistor_SMD:R_0805_2012Metric" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
      (symbol "R_0805_0_1"
        (rectangle (start -2.54 -1.016) (end 2.54 1.016) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "R_0805_1_1"
        (pin passive line (at -5.08 0 0) (length 2.54) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 5.08 0 180) (length 2.54) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Custom:C_0805" (pin_numbers hide) (pin_names (offset 0)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "C" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "Cf" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "Capacitor_SMD:C_0805_2012Metric" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
      (symbol "C_0805_0_1"
        (polyline (pts (xy -0.508 -1.524) (xy -0.508 1.524)) (stroke (width 0.3048) (type default)) (fill (type none)))
        (polyline (pts (xy 0.508 -1.524) (xy 0.508 1.524)) (stroke (width 0.3048) (type default)) (fill (type none)))
      )
      (symbol "C_0805_1_1"
        (pin passive line (at -3.81 0 0) (length 3.302) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 3.81 0 180) (length 3.302) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Custom:TLV274" (in_bom yes) (on_board yes)
      (property "Reference" "U" (at 0 11.43 0) (effects (font (size 1.27 1.27))))
      (property "Value" "TLV274" (at 0 -11.43 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "Package_SO:TSSOP-14_4.4x5mm_P0.65mm" (at 0 -13.97 0) (effects (font (size 1.27 1.27)) (hide yes)))
      (symbol "TLV274_0_1"
        (rectangle (start -7.62 10.16) (end 7.62 -10.16) (stroke (width 0.254) (type default)) (fill (type background)))
      )
      (symbol "TLV274_1_1"
        (pin output line (at -10.16 7.62 0) (length 2.54) (name "1OUT" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin input line (at -10.16 5.08 0) (length 2.54) (name "1IN-" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
        (pin input line (at -10.16 2.54 0) (length 2.54) (name "1IN+" (effects (font (size 1.27 1.27)))) (number "3" (effects (font (size 1.27 1.27)))))
        (pin power_in line (at -10.16 0 0) (length 2.54) (name "VDD" (effects (font (size 1.27 1.27)))) (number "4" (effects (font (size 1.27 1.27)))))
        (pin input line (at -10.16 -2.54 0) (length 2.54) (name "2IN+" (effects (font (size 1.27 1.27)))) (number "5" (effects (font (size 1.27 1.27)))))
        (pin input line (at -10.16 -5.08 0) (length 2.54) (name "2IN-" (effects (font (size 1.27 1.27)))) (number "6" (effects (font (size 1.27 1.27)))))
        (pin output line (at -10.16 -7.62 0) (length 2.54) (name "2OUT" (effects (font (size 1.27 1.27)))) (number "7" (effects (font (size 1.27 1.27)))))
        (pin output line (at 10.16 -7.62 180) (length 2.54) (name "3OUT" (effects (font (size 1.27 1.27)))) (number "8" (effects (font (size 1.27 1.27)))))
        (pin input line (at 10.16 -5.08 180) (length 2.54) (name "3IN-" (effects (font (size 1.27 1.27)))) (number "9" (effects (font (size 1.27 1.27)))))
        (pin input line (at 10.16 -2.54 180) (length 2.54) (name "3IN+" (effects (font (size 1.27 1.27)))) (number "10" (effects (font (size 1.27 1.27)))))
        (pin power_in line (at 10.16 0 180) (length 2.54) (name "GND" (effects (font (size 1.27 1.27)))) (number "11" (effects (font (size 1.27 1.27)))))
        (pin input line (at 10.16 2.54 180) (length 2.54) (name "4IN+" (effects (font (size 1.27 1.27)))) (number "12" (effects (font (size 1.27 1.27)))))
        (pin input line (at 10.16 5.08 180) (length 2.54) (name "4IN-" (effects (font (size 1.27 1.27)))) (number "13" (effects (font (size 1.27 1.27)))))
        (pin output line (at 10.16 7.62 180) (length 2.54) (name "4OUT" (effects (font (size 1.27 1.27)))) (number "14" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Custom:FPC_22" (in_bom yes) (on_board yes)
      (property "Reference" "J" (at 0 30.48 0) (effects (font (size 1.27 1.27))))
      (property "Value" "FPC_22" (at 0 -30.48 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "Connector_FFC-FPC:TE_2-1734839-2_1x22-1MP_P0.5mm_Horizontal" (at 0 -33.02 0) (effects (font (size 1.27 1.27)) (hide yes)))
      (symbol "FPC_22_0_1"
        (rectangle (start -5.08 29.21) (end 5.08 -29.21) (stroke (width 0.254) (type default)) (fill (type background)))
      )
      (symbol "FPC_22_1_1"
""" + "\n".join(
    f'        (pin passive line (at -7.62 {26.67 - i*2.54:.2f} 0) (length 2.54) (name "P{i+1}" (effects (font (size 1.27 1.27)))) (number "{i+1}" (effects (font (size 1.27 1.27)))))'
    for i in range(22)
) + """
      )
    )
  )
"""

def add_symbol(lib_id, ref, val, x, y, ref_dy=-4.0, val_dy=4.0):
    u = uid()
    fp = FOOTPRINTS[lib_id]
    return f"""
  (symbol (lib_id "{lib_id}") (at {x:.2f} {y:.2f} 0) (unit 1)
    (exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no)
    (uuid {u})
    (property "Reference" "{ref}" (at {x:.2f} {y+ref_dy:.2f} 0) (effects (font (size 1.27 1.27))))
    (property "Value" "{val}" (at {x:.2f} {y+val_dy:.2f} 0) (effects (font (size 1.27 1.27))))
    (property "Footprint" "{fp}" (at {x:.2f} {y:.2f} 0) (effects (font (size 1.27 1.27)) (hide yes)))
    (instances (project "v5" (path "/a283ff65-7dd3-4d79-9b14-f87772b997fe" (reference "{ref}") (unit 1))))
  )"""

def add_pin_label(name, x, y, side="left", stub=2.54):
    """Ajoute un petit fil horizontal puis un global_label oriente VERS L'EXTERIEUR."""
    if side == "left":
        lx = x - stub
        ang = 180
        justify = "(justify right)"
    else:
        lx = x + stub
        ang = 0
        justify = "(justify left)"

    return f"""
  (wire (pts (xy {x:.2f} {y:.2f}) (xy {lx:.2f} {y:.2f})) (stroke (width 0) (type default)) (uuid {uid()}))
  (global_label "{name}" (shape bidirectional) (at {lx:.2f} {y:.2f} {ang})
    (effects (font (size 1.0 1.0)) {justify})
    (uuid {uid()})
  )"""

body = []

# 1. Placement des 5 TLV274 (U1..U5)
ch = 1
for i in range(5):
    ux = 185.0
    uy = 45.0 + i * 38.0
    body.append(add_symbol("Custom:TLV274", f"U{i+1}", "TLV274", ux, uy, ref_dy=-12.0, val_dy=12.0))

    # Alimentations et V_ref
    body.append(add_pin_label("+3.3V", ux - 10.16, uy,        side="left"))
    body.append(add_pin_label("GND",   ux + 10.16, uy,        side="right"))
    body.append(add_pin_label("V_ref", ux - 10.16, uy - 2.54, side="left"))
    body.append(add_pin_label("V_ref", ux - 10.16, uy + 2.54, side="left"))
    body.append(add_pin_label("V_ref", ux + 10.16, uy + 2.54, side="right"))
    body.append(add_pin_label("V_ref", ux + 10.16, uy - 2.54, side="right"))

    # 4 canaux (1, 2, 3, 4)
    pin_map = [
        (-10.16, -7.62, -10.16, -5.08, "left"),
        (-10.16,  7.62, -10.16,  5.08, "left"),
        ( 10.16,  7.62,  10.16,  5.08, "right"),
        ( 10.16, -7.62,  10.16, -5.08, "right"),
    ]
    for ox, oy, ix, iy, side in pin_map:
        if ch <= 19:
            body.append(add_pin_label(f"OUT_{ch}", ux + ox, uy + oy, side=side))
            body.append(add_pin_label(f"PD_{ch}",  ux + ix, uy + iy, side=side))
            ch += 1

# 2. Placement des 19 Photodiodes BPW34S + 19 Rf + 19 Cf
for k in range(19):
    idx = k + 1
    col = k // 10
    row = k % 10
    bx = 38.0 + col * 72.0
    by = 30.0 + row * 19.0

    # Photodiode
    body.append(add_symbol("Custom:BPW34S", f"D{idx}", "BPW34S", bx, by, ref_dy=-3.2, val_dy=3.2))
    body.append(add_pin_label("+3.3V",     bx - 3.81, by, side="left"))
    body.append(add_pin_label(f"PD_{idx}", bx + 3.81, by, side="right"))

    # Resistance Rf
    rx, ry = bx + 34.0, by - 4.0
    body.append(add_symbol("Custom:R_0805", f"R{idx}", "100k", rx, ry, ref_dy=-2.5, val_dy=2.5))
    body.append(add_pin_label(f"PD_{idx}",  rx - 5.08, ry, side="left"))
    body.append(add_pin_label(f"OUT_{idx}", rx + 5.08, ry, side="right"))

    # Condensateur Cf
    cx, cy = bx + 34.0, by + 4.0
    body.append(add_symbol("Custom:C_0805", f"C{idx}", "10pF", cx, cy, ref_dy=-2.5, val_dy=2.5))
    body.append(add_pin_label(f"PD_{idx}",  cx - 3.81, cy, side="left"))
    body.append(add_pin_label(f"OUT_{idx}", cx + 3.81, cy, side="right"))

# 3. Connecteur FPC 22 broches (J1)
jx, jy = 265.0, 95.0
body.append(add_symbol("Custom:FPC_22", "J1", "FPC_22", jx, jy, ref_dy=-31.5, val_dy=31.5))
fpc_nets = ["GND", "+3.3V", "V_ref"] + [f"OUT_{i}" for i in range(1, 20)]
for i, net in enumerate(fpc_nets):
    body.append(add_pin_label(net, jx - 7.62, jy - 26.67 + i * 2.54, side="left"))

# ==========================================================
# ECRITURE DU FICHIER v5.kicad_sch (format KiCad 9.0)
# ==========================================================
sch_content = f"""(kicad_sch
  (version 20250114)
  (generator "eeschema")
  (generator_version "9.0")
  (uuid a283ff65-7dd3-4d79-9b14-f87772b997fe)
  (paper "A3")
{LIB_SYMBOLS}
{''.join(body)}
  (sheet_instances
    (path "/"
      (page "1")
    )
  )
  (embedded_fonts no)
)
"""

with open("v5.kicad_sch", "w", encoding="utf-8") as f:
    f.write(sch_content)

print("OK : v5.kicad_sch regenere avec les 63 empreintes assignees.")
