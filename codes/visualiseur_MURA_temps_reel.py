#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 VIEIL Thierry

"""
Reconstruction d'image X en temps réel (Déconvolution MURA 61 x 19)
Lit le flux USB-Série de l'ESP32-S3 (MicroPython / Thonny) et affiche l'image 2D en direct.

Installation des dépendances sur ton PC (Linux/Ubuntu) :
    pip install numpy matplotlib pyserial

Lancement :
    python3 visualiseur_MURA_temps_reel.py
"""

import time
import glob
import numpy as np
import matplotlib.pyplot as plt
import serial
import serial.tools.list_ports

P_COLS = 61  # Nombre premier 4k + 1 (circonférence : 61 angles)
Q_ROWS = 19  # Nombre premier 4k + 3 (hauteur : 19 détecteurs)
BAUDRATE = 115200  # Vitesse standard MicroPython USB

def find_esp32_port():
    """Détecte automatiquement le port USB de l'ESP32-S3 sous Linux/Windows/Mac."""
    ports = list(serial.tools.list_ports.comports())
    for p in ports:
        desc = (p.description or "").lower()
        dev = p.device
        if any(k in desc for k in ["esp32", "jtag", "cp210", "ch340", "usb serial"]) or "ttyACM" in dev or "ttyUSB" in dev:
            return dev
    return None

def generate_mura_matrix(p=61, q=19):
    """Génère la matrice binaire MURA (1 = trou ouvert, 0 = tuile plomb) et son décodeur G."""
    qr_p = set((x * x) % p for x in range(1, p))
    qr_q = set((y * y) % q for y in range(1, q))

    A = np.zeros((q, p), dtype=np.float64)
    for y in range(q):
        for x in range(p):
            if x == 0:
                A[y, x] = 0.0
            elif y == 0:
                A[y, x] = 1.0
            else:
                c_x = 1 if (x in qr_p) else -1
                c_y = 1 if (y in qr_q) else -1
                A[y, x] = 1.0 if (c_x * c_y == 1) else 0.0

    # Matrice de décodage G (+1 sur les trous, -1 sur le plomb, +1 en (0,0))
    G = np.where(A == 1.0, 1.0, -1.0)
    G[0, 0] = 1.0
    return A, G

def reconstruct_image(sinogram_61x19, fft_G_conj):
    """
    Déconvolution circulaire 2D par FFT.
    sinogram_61x19 : tableau numpy de forme (61 angles, 19 détecteurs)
    """
    # Transposition pour aligner (19 lignes, 61 colonnes) avec la matrice G
    data_19x61 = sinogram_61x19.T.astype(np.float64)
    fft_data = np.fft.fft2(data_19x61)
    reconstructed = np.real(np.fft.ifft2(fft_data * fft_G_conj))
    return np.maximum(reconstructed, 0.0)

def main():
    mask_A, decode_G = generate_mura_matrix(P_COLS, Q_ROWS)
    fft_G_conj = np.conj(np.fft.fft2(decode_G))

    port = find_esp32_port()
    if not port:
        print("Aucun ESP32-S3 détecté en USB.")
        print("Astuce : ferme Thonny (qui verrouille le port série) puis relance ce script.")
        return

    print(f"Connexion à l'ESP32-S3 sur {port} ({BAUDRATE} bauds)...")
    ser = serial.Serial(port, BAUDRATE, timeout=0.5)
    time.sleep(1.0)
    ser.reset_input_buffer()

    # Préparation de la fenêtre graphique temps réel
    plt.ion()
    fig, axes = plt.subplots(2, 1, figsize=(11, 6.5))
    fig.canvas.manager.set_window_title("Imagerie Rayons X — Collimateur Cylindrique MURA")

    sinogram = np.zeros((P_COLS, Q_ROWS), dtype=np.int64)
    image_2d = np.zeros((Q_ROWS, P_COLS), dtype=np.float64)

    im_raw = axes[0].imshow(sinogram.T, cmap="viridis", aspect="auto", origin="upper")
    axes[0].set_title("1. Sinogramme brut accumulé (Comptages par angle et par détecteur)")
    axes[0].set_ylabel("Détecteur (1 à 19)")
    cbar_raw = plt.colorbar(im_raw, ax=axes[0])

    im_rec = axes[1].imshow(image_2d, cmap="hot", aspect="auto", origin="upper", extent=[0, 360, 19, 1])
    axes[1].set_title("2. Image X reconstruite en direct (Déconvolution MURA)")
    axes[1].set_xlabel("Angle panoramique autour du cylindre (0° à 360°)")
    axes[1].set_ylabel("Élévation (Capteur 1 à 19)")
    cbar_rec = plt.colorbar(im_rec, ax=axes[1])

    plt.tight_layout()
    plt.show()

    in_frame = False
    frame_rows = []
    frame_count = 0

    print("En attente des trames START_FRAME / END_FRAME (Ctrl+C pour quitter et sauvegarder)...")

    try:
        while plt.fignum_exists(fig.number):
            raw_line = ser.readline()
            if not raw_line:
                plt.pause(0.05)
                continue

            line = raw_line.decode("utf-8", errors="ignore").strip()

            if line == "START_FRAME":
                in_frame = True
                frame_rows = []
            elif line == "END_FRAME" and in_frame:
                in_frame = False
                if len(frame_rows) == P_COLS:
                    sinogram = np.array(frame_rows, dtype=np.int64)
                    image_2d = reconstruct_image(sinogram, fft_G_conj)
                    frame_count += 1
                    total_photons = int(np.sum(sinogram))

                    # Mise à jour de l'affichage
                    im_raw.set_data(sinogram.T)
                    im_raw.set_clim(vmin=0, vmax=max(1, int(np.max(sinogram))))

                    im_rec.set_data(image_2d)
                    im_rec.set_clim(vmin=0, vmax=max(1.0, float(np.max(image_2d))))

                    axes[1].set_title(
                        f"2. Image X reconstruite — Trame #{frame_count} | Total coups : {total_photons}"
                    )
                    fig.canvas.draw_idle()
                    plt.pause(0.01)
            elif in_frame and line:
                parts = line.split(",")
                if len(parts) == Q_ROWS:
                    try:
                        frame_rows.append([int(v) for v in parts])
                    except ValueError:
                        pass

    except KeyboardInterrupt:
        print("\nArrêt demandé par l'utilisateur.")
    finally:
        ser.close()
        if frame_count > 0:
            np.savetxt("dernier_sinogramme_MURA.csv", sinogram, fmt="%d", delimiter=",")
            plt.ioff()
            fig.savefig("derniere_image_X_MURA.png", dpi=150)
            print("Données sauvegardées : dernier_sinogramme_MURA.csv et derniere_image_X_MURA.png")

if __name__ == "__main__":
    main()
