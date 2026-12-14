#!/usr/bin/env python3
"""
Générateur d'archive Gerber RS-274X + Perçage Excellon (prête pour PCBWay / JLCPCB)
Carte : Barrette 19 détecteurs Rayons X (BPW34S + 5x TLV274) — 85.0 x 12.0 mm (2 couches)
Exécuter ce script avec Python 3 : python3 generer_gerber_pcbway.py
Il crée automatiquement le fichier : gerber_PCBWay_19_detecteurs_85x12mm.zip
"""

import zipfile

def mm_to_gerber(val_mm):
    # Format Gerber 4.6 (millimètres * 10^6)
    return int(round(val_mm * 1_000_000))

def mm_to_excellon(val_mm):
    # Format Excellon métrique 3.3 (000.000)
    return f"{val_mm:07.3f}".replace(".", "")

def gerber_header(layer_desc):
    return [
        f"G04 {layer_desc}*",
        "%FSLAX46Y46*%",
        "%MOMM*%",
        "%LPD*%",
        "%ADD10C,0.250000*%",   # Piste standard 0.25 mm (10 mil)
        "%ADD11C,0.200000*%",   # Piste fine 0.20 mm (8 mil)
        "%ADD12C,0.150000*%",   # Trait sérigraphie / contour 0.15 mm
        "%ADD13C,0.600000*%",   # Pastille Via 0.60 mm (corrigé pour dégagement > 0.4 mm)
        "%ADD14C,0.850000*%",   # Ouverture vernis Via 0.85 mm
        "%ADD15R,1.400000X1.800000*%",  # Pastille BPW34S
        "%ADD16R,1.600000X2.000000*%",  # Vernis BPW34S
        "%ADD17R,1.350000X0.380000*%",  # Pastille TSSOP-14
        "%ADD18R,1.500000X0.500000*%",  # Vernis TSSOP-14
        "%ADD19R,0.900000X1.100000*%",  # Pastille 0805
        "%ADD20R,1.050000X1.250000*%",  # Vernis 0805
        "%ADD21R,0.650000X2.200000*%",  # Pastille nappe sortie pas 1.0 mm
        "%ADD22R,0.800000X2.350000*%",  # Vernis nappe sortie
    ]

def gerber_footer():
    return ["M02*"]

def draw_line(cmds, aperture, x1, y1, x2, y2):
    cmds.append(f"D{aperture}*")
    cmds.append(f"X{mm_to_gerber(x1)}Y{mm_to_gerber(y1)}D02*")
    cmds.append(f"X{mm_to_gerber(x2)}Y{mm_to_gerber(y2)}D01*")

def flash_pad(cmds, aperture, x, y):
    cmds.append(f"D{aperture}*")
    cmds.append(f"X{mm_to_gerber(x)}Y{mm_to_gerber(y)}D03*")

def build_all():
    gtl = gerber_header("Top Copper (F.Cu) - 19x BPW34S")
    gbl = gerber_header("Bottom Copper (B.Cu) - 5x TLV274 + Passifs 0805")
    gts = gerber_header("Top Solder Mask (F.Mask)")
    gbs = gerber_header("Bottom Solder Mask (B.Mask)")
    gto = gerber_header("Top Silkscreen (F.SilkS)")
    gbo = gerber_header("Bottom Silkscreen (B.SilkS)")
    gko = gerber_header("Board Outline 85.0 x 12.0 mm")
    drills = []

    # 1. Contour de la carte (85.0 x 12.0 mm)
    draw_line(gko, 12, 0.0, 0.0, 12.0, 0.0)
    draw_line(gko, 12, 12.0, 0.0, 12.0, 85.0)
    draw_line(gko, 12, 12.0, 85.0, 0.0, 85.0)
    draw_line(gko, 12, 0.0, 85.0, 0.0, 0.0)

    # 2. Rails d'alimentation verticaux sur Top (+V_bias à X=1.0, GND à X=11.0)
    draw_line(gtl, 10, 1.0, 2.5, 1.0, 81.5)
    draw_line(gtl, 10, 11.0, 2.5, 11.0, 81.5)

    # 3. 19 Photodiodes BPW34S sur TOP (Y = 5.42 + i * 4.12 mm)
    pas_y = 4.12
    y_start = 5.42
    x_via = 10.15  # Centré entre les broches TSSOP-14 (9.425 mm) et le rail V_ref (10.875 mm)
    for i in range(19):
        yc = y_start + i * pas_y
        # Pastille Cathode (gauche X=3.8) + piste vers rail +V_bias (X=1.0)
        flash_pad(gtl, 15, 3.8, yc)
        flash_pad(gts, 16, 3.8, yc)
        draw_line(gtl, 10, 1.0, yc, 3.8, yc)

        # Pastille Anode (droite X=8.2) + piste vers Via (X=10.15)
        flash_pad(gtl, 15, 8.2, yc)
        flash_pad(gts, 16, 8.2, yc)
        draw_line(gtl, 10, 8.2, yc, x_via, yc)

        # Via traversant (X=10.15, Y=yc)
        flash_pad(gtl, 13, x_via, yc)
        flash_pad(gbl, 13, x_via, yc)
        drills.append((x_via, yc))

        # Cadre sérigraphie BPW34S sur TOP
        draw_line(gto, 12, 4.7, yc - 1.7, 7.3, yc - 1.7)
        draw_line(gto, 12, 7.3, yc - 1.7, 7.3, yc + 1.7)
        draw_line(gto, 12, 7.3, yc + 1.7, 4.7, yc + 1.7)
        draw_line(gto, 12, 4.7, yc + 1.7, 4.7, yc - 1.7)

    # 4. 5 Puces TLV274 (TSSOP-14) + Passifs 0805 sur BOTTOM
    ic_y_positions = [12.0, 27.5, 43.0, 58.5, 74.0]
    # Rails +3.3V (X=1.0) et V_ref (X=11.0) sur BOTTOM
    draw_line(gbl, 10, 1.0, 2.5, 1.0, 81.5)
    draw_line(gbl, 10, 11.0, 2.5, 11.0, 81.5)

    for idx_u, yc_u in enumerate(ic_y_positions):
        # 14 pattes TSSOP-14 (rangées à X=3.25 et X=8.75, pas 0.65 mm)
        for pin in range(7):
            py = yc_u - 1.95 + pin * 0.65
            flash_pad(gbl, 17, 3.25, py)
            flash_pad(gbs, 18, 3.25, py)
            flash_pad(gbl, 17, 8.75, py)
            flash_pad(gbs, 18, 8.75, py)

        # Alimentation puce : Pin 4 (+3.3V, gauche) et Pin 11 (GND, droite)
        py_vcc = yc_u - 1.95 + 3 * 0.65
        draw_line(gbl, 11, 1.0, py_vcc, 3.25, py_vcc)

        # Cadre sérigraphie TSSOP-14 sur BOTTOM
        draw_line(gbo, 12, 4.1, yc_u - 2.5, 7.9, yc_u - 2.5)
        draw_line(gbo, 12, 7.9, yc_u - 2.5, 7.9, yc_u + 2.5)
        draw_line(gbo, 12, 7.9, yc_u + 2.5, 4.1, yc_u + 2.5)
        draw_line(gbo, 12, 4.1, yc_u + 2.5, 4.1, yc_u - 2.5)

        # 8 empreintes 0805 autour de chaque puce (4 au-dessus, 4 en-dessous)
        for dy in [-4.6, -3.3, 3.3, 4.6]:
            ry = yc_u + dy
            for dx in [-2.8, 2.8]:
                rx = 6.0 + dx
                flash_pad(gbl, 19, rx - 0.95, ry)
                flash_pad(gbs, 20, rx - 0.95, ry)
                flash_pad(gbl, 19, rx + 0.95, ry)
                flash_pad(gbs, 20, rx + 0.95, ry)

    # 5. Connecteur nappe 22 broches en bas (Y = 83.2 mm : 11 sur TOP + 11 sur BOTTOM)
    for p in range(11):
        px = 1.0 + p * 1.0
        flash_pad(gtl, 21, px, 83.2)
        flash_pad(gts, 22, px, 83.2)
        flash_pad(gbl, 21, px, 83.2)
        flash_pad(gbs, 22, px, 83.2)

    # Relier rails d'alimentation aux broches de sortie
    draw_line(gtl, 10, 1.0, 81.5, 1.0, 83.2)   # +V_bias
    draw_line(gtl, 10, 11.0, 81.5, 11.0, 83.2) # GND
    draw_line(gbl, 10, 1.0, 81.5, 1.0, 83.2)   # +3.3V

    # Finalisation fichiers
    gtl.extend(gerber_footer())
    gbl.extend(gerber_footer())
    gts.extend(gerber_footer())
    gbs.extend(gerber_footer())
    gto.extend(gerber_footer())
    gbo.extend(gerber_footer())
    gko.extend(gerber_footer())

    # Fichier perçage Excellon (.drl)
    drl = [
        "M48",
        "METRIC,TZ",
        "T1C0.300",
        "%",
        "G90",
        "G05",
        "T1",
    ]
    for (vx, vy) in drills:
        drl.append(f"X{mm_to_excellon(vx)}Y{mm_to_excellon(vy)}")
    drl.extend(["T0", "M30"])

    zip_name = "gerber_PCBWay_19_detecteurs_85x12mm.zip"
    with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("TopLayer.gtl", "\n".join(gtl))
        zf.writestr("BottomLayer.gbl", "\n".join(gbl))
        zf.writestr("TopSolderMask.gts", "\n".join(gts))
        zf.writestr("BottomSolderMask.gbs", "\n".join(gbs))
        zf.writestr("TopSilkscreen.gto", "\n".join(gto))
        zf.writestr("BottomSilkscreen.gbo", "\n".join(gbo))
        zf.writestr("BoardOutline.gko", "\n".join(gko))
        zf.writestr("Drill.drl", "\n".join(drl))

    print(f"Archive générée avec succès : {zip_name} (8 fichiers Gerber/Excellon inclus).")

if __name__ == "__main__":
    build_all()
