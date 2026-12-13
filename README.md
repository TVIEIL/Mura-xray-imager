# 📡 mura-xray-imager

**Imageur panoramique à rayons X / gamma (15–100 keV) basé sur un masque codé cylindrique rotatif MURA (`61 × 19`) et une barrette linéaire de 19 photodiodes PIN `BPW34S`.**

---

## 🎯 Principe de fonctionnement

Les rayons X ne pouvant pas être focalisés par des lentilles classiques, ce système utilise une **ouverture codée cylindrique en rotation** (*Cylindrical Coded Aperture*) couplée à une **déconvolution circulaire 2D (FFT)** :

1. **Masque codé rotatif (`61 × 19`) :** Un cylindre de `Ø 80 mm` portant une matrice mathématique **MURA** (*Modified Uniformly Redundant Array*) composée de pixels de `4,12 × 4,12 mm` (tuiles de plomb de `1,5–2 mm` collées sur support transparent aux rayons X).
2. **Détection linéaire blindée :** Une barrette fixe de **19 photodiodes PIN silicium `BPW34S`** (pas de `4,12 mm`, hauteur totale `78,3 mm`) logée au centre dans un **sarcophage en U (PCB cuivré + plomb)** qui bloque les rayonnements arrière et latéraux.
3. **Acquisition angulaire temps réel :** Un microcontrôleur **ESP32-S3** compte simultanément les impacts des 19 voies (via des préamplificateurs de charge `TLV274` et comparateurs `LM339`) et l'angle exact de rotation grâce à un codeur optique incrémental `ABZ` (avec top tour `Z` à `0°`).
4. **Reconstruction d'image 2D :** Un script Python côté PC applique en direct la corrélation circulaire avec la matrice inverse de décodage `G` (`+1` / `-1`), éliminant automatiquement le bruit de fond instrumental pour restituer une carte 2D panoramique sur `360°`.

---

## 📂 Structure du dépôt

```text
mura-xray-imager/
├── hardware-pcb/
│   ├── generer_gerber_pcbway.py               # Générateur des 8 fichiers Gerber/Excellon (85 × 12 mm)
│   ├── BOM_LCSC_19_detecteurs_X_v2.csv        # Nomenclature composants CMS & traversants (LCSC)
│   ├── dossier_PCB_19_detecteurs_X.pdf        # Schéma préamplis de charge TLV274 & typons
│   └── schema_comparateurs_LM339_ESP32.pdf    # Carte d'interface externe (allongement 22 µs)
│
├── mechanics-3d/
│   ├── patron_masque_MURA_cylindrique.pdf     # Patron MURA 61×19 à l'échelle 1:1 (tube Ø 80 mm)
│   ├── flasque_superieur_80mm.stl             # Flasque haut (logement roulement 608ZZ)
│   ├── flasque_inferieur_poulie_80mm.stl      # Flasque bas avec gorge courroie GT2 + 608ZZ
│   ├── poulie_codeur_80mm.stl                 # Poulie de renvoi 1:1 pour codeur optique (axe Ø 6 mm)
│   ├── support_codeur_optique_ABZ.stl         # Équerre de fixation codeur optique 38 mm
│   └── support_moteur_JGA25_370.stl           # Équerre de fixation motoréducteur 12 V 30 tr/min
│
├── firmware-esp32/
│   └── main.py                                # Code MicroPython (Thonny) d'acquisition 19 voies + ABZ
│
├── software-pc/
│   └── visualiseur_MURA_temps_reel.py         # Lecture USB-Série & déconvolution FFT temps réel
│
└── docs/
    ├── guide_calibration_et_tests_MURA.pdf    # Procédure de réglage seuil LM339 & test optique LED
    ├── mecanique_moteur_et_codeur_MURA.pdf    # Schéma d'entraînement & câblage codeur 3,3 V
    ├── couplage_mecanique_axe_cylindre_MURA.pdf # Montage axe central fixe vs potence
    └── dossier_mecanique_et_achats_MURA.pdf   # Plans cotés & liste des fournitures atelier
```

---

## 🛠️ Spécifications matérielles clés

| Sous-système | Composants principaux | Caractéristiques |
| :--- | :--- | :--- |
| **Capteurs X** | 19 × `BPW34S` (CMS) | Polarisation inverse `+24 V` (`MT3608`), peinture noire mate + blindage alu `GND` |
| **Préamplification** | 5 × `TLV274IPWR` (TSSOP-14) | Carte `85 × 12 mm` 2 couches, boucle `10 MΩ` + `1 pF C0G/NP0` |
| **Mise en forme** | 5 × `LM339N` (DIP-14) | Seuil réglable (`~1,56 V`), allongement d'impulsion `22 µs` (`2,2 nF` / `10 kΩ`) |
| **Acquisition** | `ESP32-S3` + Codeur `ABZ` | 19 interruptions GPIO + top tour `Z` (`GPIO 40`) et pas `A` (`GPIO 39`) |
| **Mécanique** | Tube `Ø 80 mm` + Axe `Ø 8 mm` | Roulements `608ZZ`, entraînement courroie `GT2` (`JGA25-370` 30 tr/min) |

---

## 🚀 Démarrage rapide

### 1. Flasher l'ESP32-S3 (via Thonny)
1. Ouvrir **Thonny** et sélectionner l'interpréteur **MicroPython (ESP32)**.
2. Copier le contenu de `firmware-esp32/main.py` et l'enregistrer sur la carte sous le nom **`main.py`**.
3. Ajuster `ENCODER_PULSES_PER_REV` (`360` ou `600`) selon la référence du codeur optique utilisé, puis fermer Thonny pour libérer le port série.

### 2. Lancer l'imagerie en temps réel sur PC (Linux / Ubuntu)
```bash
pip install numpy matplotlib pyserial
python3 software-pc/visualiseur_MURA_temps_reel.py
```
À la fermeture de la fenêtre graphique (`Ctrl+C`), le script sauvegarde automatiquement le sinogramme brut (`dernier_sinogramme_MURA.csv`) et l'image X reconstruite (`derniere_image_X_MURA.png`).

---

## ⚠️ Sécurité et radioprotection
* **Manipulation du plomb :** Porter des gants lors de la découpe/collage des tuiles et du blindage en U, ou se laver soigneusement les mains après manipulation.
* **Tests de calibration :** Effectuer d'abord la validation géométrique en lumière visible (avec une simple LED avant d'opacifier les `BPW34S`), puis utiliser uniquement des sources de calibration domestiques exemptées à très faible activité (ex. baguette de soudure TIG thoriée `WT20` conservée en boîte métallique fermée hors essai).
