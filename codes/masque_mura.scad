// ============================================================
// Masque MURA 1D Cylindrique (3 x 19 = 57 cases sur 360°)
// Composite PLA + époxy-plomb (alvéoles creuses pour les "0")
// ============================================================

// --- Paramètres géométriques (en mm) ---
pitch = 5.0;          // Entraxe entre 2 cases sur le périmètre (à caler sur tes BPW34)
repeats = 3;          // 3 répétitions = 57 cases sur 360° (sans couture)
height = 40.0;        // Hauteur utile des fentes/alvéoles (axe Z)
ring_height = 5.0;    // Hauteur des collerettes pleine en haut et en bas (rigidité)

wall_thick = 0.8;     // Épaisseur des cloisons verticales entre deux cases
base_thick = 0.8;     // Épaisseur du cylindre interne PLA (fond des alvéoles)
cavity_depth = 2.0;   // Profondeur des alvéoles pour le mélange époxy-plomb

// Si true, les cases "1" sont totalement percées (meilleure transparence X)
// Si false, le fond base_thick reste continu partout pour plus de solidité
open_through_holes = true;

// Résolution des courbes
$fn = 120;

// Séquence MURA 1D pour p = 19 (1 = ouvert aux X, 0 = alvéole plomb)
mura_19 = [0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0];

// --- Calculs automatiques ---
total_cells = len(mura_19) * repeats;               // 57 cases
angle_step = 360 / total_cells;                     // ~6.316° par case
circumference = total_cells * pitch;                // Périmètre à mi-épaisseur
r_inner = (circumference / (2 * PI)) - base_thick;  // Rayon intérieur du tube
r_outer = r_inner + base_thick + cavity_depth;      // Rayon extérieur du tube
total_height = height + 2 * ring_height;

// Affichage console des dimensions exactes lors du rendu
echo(str("Rayon interieur (r_inner) : ", round(r_inner*10)/10, " mm"));
echo(str("Rayon exterieur (r_outer) : ", round(r_outer*10)/10, " mm"));
echo(str("Diametre exterieur        : ", round(r_outer*20)/10, " mm"));
echo(str("Nb total de cases         : ", total_cells));

// Fonction pour récupérer le motif en boucle
function get_mura(idx) = mura_19[idx % len(mura_19)];

// --- Module utilitaire : secteur d'anneau (tranche angulaire) ---
module ring_sector(r1, r2, h, start_angle, sweep_angle) {
    linear_extrude(height = h) {
        polygon(concat(
            [for (a = [0 : 1 : 4])
                let (ang = start_angle + a * sweep_angle / 4)
                [r1 * cos(ang), r1 * sin(ang)]],
            [for (a = [4 : -1 : 0])
                let (ang = start_angle + a * sweep_angle / 4)
                [r2 * cos(ang), r2 * sin(ang)]]
        ));
    }
}

// --- Construction du cylindre ---
difference() {
    // 1. Tube plein de base
    cylinder(h = total_height, r = r_outer);

    // 2. Perçage central (intérieur creux)
    translate([0, 0, -0.1])
        cylinder(h = total_height + 0.2, r = r_inner);

    // 3. Découpe des 57 alvéoles / fenêtres sur le pourtour
    wall_angle = (wall_thick / circumference) * 360;
    slot_angle = angle_step - wall_angle;

    for (i = [0 : total_cells - 1]) {
        val = get_mura(i);
        a_start = i * angle_step + wall_angle / 2;

        if (val == 0) {
            // Case "0" : alvéole creuse ouverte vers l'extérieur pour couler l'époxy-plomb
            translate([0, 0, ring_height])
                ring_sector(r_inner + base_thick, r_outer + 0.2, height, a_start, slot_angle);
        } else {
            // Case "1" : zone ouverte aux rayons X
            if (open_through_holes) {
                // Complètement traversant
                translate([0, 0, ring_height])
                    ring_sector(r_inner - 0.2, r_outer + 0.2, height, a_start, slot_angle);
            } else {
                // Juste évidé en surface (garde base_thick en fond)
                translate([0, 0, ring_height])
                    ring_sector(r_inner + base_thick, r_outer + 0.2, height, a_start, slot_angle);
            }
        }
    }
}
