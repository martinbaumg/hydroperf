"""Boîtier HydroPerf imprimé en 3D : un palet rond (base + couvercle clipsé, sans vis).

Génère dans ce dossier :
  hydroperf_base.stl        à imprimer ouverture vers le haut
  hydroperf_couvercle.stl   à imprimer face du dessus contre le plateau (déjà orienté)
  hydroperf_boitier.step    les deux pièces, modifiables dans Fusion 360, Onshape...

Lancer :  uv run --python 3.12 --with cadquery python boitier/boitier.py

Toutes les cotes sont en millimètres. Les composants (mesures données) :
  écran OLED 25 x 25 x 10, ESP32 60 x 30 x 15, bouton 20 x 10 x 10,
  vibreur 20 x 20 x 5 (avec des pattes de fixation sur deux côtés), buzzer Ø15 x 10,
  batterie 60 x 35 x 10.

Agencement :
  - étage du bas : ESP32 et batterie côte à côte, posés librement ; seul le vibreur a un
    logement, contre le fond sous la batterie (la vibration se transmet mieux au poignet) ;
  - étage du haut, sous le couvercle : l'écran, glissé dans une glissière sous la fenêtre,
    et le buzzer, tenu par un anneau et tourné vers le haut, sous un trou rond du couvercle ;
  - côté droit (x+) : le bouton marche/arrêt ; côté gauche (x-) : la fente USB de l'ESP32 ;
  - devant et derrière (y+ et y-) : deux passants pour un bracelet. Le bracelet passe sous le
    boîtier et s'enroule autour de la barre de chaque passant (bracelet scratch par exemple).
"""
import math
from pathlib import Path

import cadquery as cq

DOSSIER = Path(__file__).resolve().parent

# ---------- Réglages d'impression ----------
JEU = 0.5          # jeu autour de chaque composant (dans chaque dimension)
JEU_COUVERCLE = 0.25  # jeu entre la lèvre du couvercle et la paroi de la base

# ---------- Composants (mm) ----------
ECRAN = (25, 25, 10)
ESP = (60, 30, 15)
BOUTON = (20, 10, 10)     # face visible 20 x 10, profondeur 10
VIBREUR = (20, 20, 5)
BUZZER_D, BUZZER_H = 15, 10
ARRET_VIBREUR = 3         # longueur des coins gardés sur les côtés y du cadre du vibreur
H_CADRE_VIBREUR = 5       # hauteur des murets autour du vibreur (la batterie peut se poser dessus)
BATTERIE = (60, 35, 10)

# Fenêtre de l'écran dans le couvercle. À vérifier sur ton écran : la zone qui affiche
# n'est pas toujours centrée sur le module (les broches sont d'un côté).
FENETRE = (23, 12)        # largeur x hauteur de la zone visible
FENETRE_DECALAGE_Y = 0    # décalage de la fenêtre par rapport au centre du module
# Glissière de l'écran : épaisseur verre + carte (à mesurer sur ton écran, avec ~0,2 mm de jeu),
# largeur du rebord qui passe sous la carte, et hauteur du cran qui la retient en fin de course
EP_PLAQUE_ECRAN = 3.6
LEVRE_GLISSIERE = 1.2
CRAN_ECRAN = 0.3

# Buzzer contre le couvercle, tourné vers le haut : trou rond au-dessus de lui
TROU_BUZZER_HAUT = 8
BUZZER_HAUT_XY = (-30.0, 0.0)

# ---------- Boîtier ----------
PAROI = 2.4
FOND = 2.4
EPAISSEUR_COUVERCLE = 2.4
R_INT = 47.0                   # rayon intérieur
R_EXT = R_INT + PAROI          # rayon extérieur (Ø 98,8 mm)
HAUTEUR_LEVRE = 4

# Hauteurs à l'intérieur (z = 0 au fond intérieur)
H_BAS = max(ESP[2], VIBREUR[2] + BATTERIE[2]) + JEU   # étage ESP32 / batterie
H_ECRAN = ECRAN[2] + 0.3
HAUSSE = 35                # place en plus demandée (câbles, composants réels plus hauts)
H_INT = H_BAS + 0.5 + H_ECRAN + HAUSSE                 # hauteur intérieure
H_BASE = FOND + H_INT                                  # hauteur de la base

# Positions (centre des composants dans le plan)
GAP = 1.6
esp_l, esp_w = ESP[0] + JEU, ESP[1] + JEU
bat_l, bat_w = BATTERIE[0] + JEU, BATTERIE[1] + JEU
largeur_totale = esp_w + GAP + bat_w
ESP_Y = -largeur_totale / 2 + esp_w / 2
BAT_Y = largeur_totale / 2 - bat_w / 2

# Passants du bracelet (devant et derrière)
LARGEUR_BRACELET = 25    # largeur du bracelet ; le passage fait 1 mm de plus
ECART_BARRE = 4          # passage entre la paroi et la barre (épaisseur du bracelet + marge)
BARRE = 3                # section carrée de la barre, posée sur le plateau à l'impression
EPAISSEUR_OREILLE = 3
HAUTEUR_OREILLE = 6

# Fermeture par clips : 4 bras souples sous le couvercle, avec un crochet qui s'enclenche
# dans une rainure creusée tout autour de la paroi intérieure de la base.
# On ferme en appuyant ; on ouvre en glissant un ongle ou une pièce dans l'encoche du bord.
ANGLES_CLIPS = (45, 135, 225, 315)  # en degrés (0 = côté bouton, x+)
L_CLIP = 14              # longueur du bras sous le couvercle (plus long = plus souple)
LARGEUR_CLIP = 8
EP_CLIP = 1.6            # épaisseur du bras
SAILLIE_CLIP = 0.5       # le crochet dépasse de 0,5 mm (réglage doux : plus = tient plus fort)
PROF_RAINURE = 0.85      # profondeur de la rainure dans la paroi
ANGLE_ENCOCHE = 0        # encoche pour ouvrir, entre deux clips
LARGEUR_ENCOCHE, PROF_ENCOCHE = 10, 1.5


def boite(lx, ly, lz, x=0.0, y=0.0, z=0.0):
    """Pavé posé sur le plan z, centré en (x, y)."""
    return cq.Workplane("XY").box(lx, ly, lz, centered=(True, True, False)).translate((x, y, z))


def tour(profil, angle):
    """Solide de révolution autour de l'axe z : profil = points (rayon, z), angle en degrés à partir de x+."""
    return cq.Workplane("XZ").polyline(profil).close().revolve(angle, (0, 0, 0), (0, 1, 0))


def cylindre(r, h, x=0.0, y=0.0, z=0.0):
    return cq.Workplane("XY").circle(r).extrude(h).translate((x, y, z))


def cadre(lx, ly, h, epaisseur, x=0.0, y=0.0, z=0.0, ouvert=None):
    """Petites cloisons autour d'un rectangle intérieur lx x ly ; ouvert : côté laissé libre."""
    e = epaisseur
    cotes = {
        "x+": boite(e, ly + 2 * e, h, x + lx / 2 + e / 2, y, z),
        "x-": boite(e, ly + 2 * e, h, x - lx / 2 - e / 2, y, z),
        "y+": boite(lx, e, h, x, y + ly / 2 + e / 2, z),
        "y-": boite(lx, e, h, x, y - ly / 2 - e / 2, z),
    }
    resultat = None
    for nom, piece in cotes.items():
        if nom == ouvert:
            continue
        resultat = piece if resultat is None else resultat.union(piece)
    return resultat


def passant(sens):
    """Passant de bracelet sur la face y+ (sens = 1) ou y- (sens = -1) : deux oreilles et une barre.

    La barre est au niveau du fond (z = 0) : elle s'imprime posée sur le plateau, sans support.
    """
    import math
    passage = LARGEUR_BRACELET + 1
    x_oreille = passage / 2 + EPAISSEUR_OREILLE / 2
    # les oreilles partent de l'intérieur de la paroi pour bien s'y accrocher
    y_debut = math.sqrt(R_EXT ** 2 - (x_oreille + EPAISSEUR_OREILLE / 2) ** 2) - 1.5
    y_barre = R_EXT + ECART_BARRE + BARRE / 2
    y_fin = y_barre + BARRE / 2
    longueur = y_fin - y_debut
    piece = boite(passage + 2 * EPAISSEUR_OREILLE, BARRE, BARRE, 0, y_barre, 0)
    for sx in (-1, 1):
        oreille = boite(EPAISSEUR_OREILLE, longueur, HAUTEUR_OREILLE, sx * x_oreille, y_debut + longueur / 2, 0)
        piece = piece.union(oreille.edges("|Z and >Y").fillet(1.2))
    return piece.mirror("XZ") if sens < 0 else piece


# ================= Base =================

def fabriquer_base():
    base = cq.Workplane("XY").circle(R_EXT).extrude(H_BASE)
    base = base.faces("<Z").edges().fillet(1.6)
    base = base.union(passant(1)).union(passant(-1))
    base = base.cut(cylindre(R_INT, H_BASE, z=FOND))

    z0 = FOND  # fond intérieur

    # Seul le vibreur a un logement dans le fond : l'ESP32 et la batterie sont posés librement.
    # Vibreur : cadre bas contre le fond. Les côtés y+ et y- sont ouverts au milieu
    # (seuls les coins restent) pour laisser passer les pattes de fixation du vibreur.
    vib = VIBREUR[0] + JEU
    base = base.union(cadre(vib, vib, H_CADRE_VIBREUR, 1.2, 0, BAT_Y, z0, ouvert="y+"))
    base = base.cut(boite(vib - 2 * ARRET_VIBREUR, 4, H_CADRE_VIBREUR + 1, 0, BAT_Y - vib / 2 - 0.6, z0))
    for sx in (-1, 1):
        base = base.union(boite(ARRET_VIBREUR, 1.2, H_CADRE_VIBREUR, sx * (vib / 2 - ARRET_VIBREUR / 2), BAT_Y + vib / 2 + 0.6, z0))

    # Rainure des clips, tout autour de la paroi : son dessus est incliné à 45° (s'imprime sans
    # support, et laisse ressortir le crochet quand on tire assez fort pour ouvrir)
    L, S, r_bras = L_CLIP, SAILLIE_CLIP, R_INT - JEU_COUVERCLE
    z_haut = -L + 2 * S + 0.8 + (r_bras - R_INT) + 0.3   # dessus de la rainure contre la paroi
    rainure = [(R_INT - 0.01, -L + 0.2), (R_INT + PROF_RAINURE, -L + 0.2),
               (R_INT + PROF_RAINURE, z_haut - PROF_RAINURE), (R_INT - 0.01, z_haut + 0.01)]
    base = base.cut(tour(rainure, 360).translate((0, 0, H_BASE)))

    # Encoche dans le bord, pour soulever le couvercle avec un ongle ou une pièce
    a = math.degrees(LARGEUR_ENCOCHE / R_INT)
    encoche = tour([(R_INT - 0.5, -PROF_ENCOCHE), (R_EXT + 1, -PROF_ENCOCHE), (R_EXT + 1, 1), (R_INT - 0.5, 1)], a)
    base = base.cut(encoche.rotate((0, 0, 0), (0, 0, 1), ANGLE_ENCOCHE - a / 2).translate((0, 0, H_BASE)))

    # Bouton marche/arrêt : ouverture rectangulaire dans le flanc droit (x+)
    zc_bouton = z0 + 10
    base = base.cut(boite(20, BOUTON[0] + 0.3, BOUTON[1] + 0.3, R_INT + 5, 0, zc_bouton - (BOUTON[1] + 0.3) / 2))

    # Prise USB de l'ESP32 : fente arrondie dans le flanc gauche, en face de l'ESP32
    zc_usb = z0 + 10
    fente = (cq.Workplane("YZ", origin=(-R_EXT - 5, ESP_Y, zc_usb))
             .slot2D(14, 10).extrude(R_EXT - esp_l / 2))
    base = base.cut(fente)

    return base


# ================= Couvercle =================

def fabriquer_couvercle():
    """Modélisé tel qu'il est monté (face du dessus en z = EPAISSEUR_COUVERCLE)."""
    couvercle = cq.Workplane("XY").circle(R_EXT).extrude(EPAISSEUR_COUVERCLE)
    couvercle = couvercle.faces(">Z").edges().chamfer(1.2)

    # Fenêtre de l'écran, chanfreinée côté dessus
    fw, fh = FENETRE
    couvercle = couvercle.cut(boite(fw, fh, 10, 0, FENETRE_DECALAGE_Y, -5))
    couvercle = couvercle.cut(
        cq.Workplane("XY").workplane(offset=EPAISSEUR_COUVERCLE)
        .rect(fw + 2.4, fh + 2.4).workplane(offset=-1.2).rect(fw, fh).loft(combine=True)
        .translate((0, FENETRE_DECALAGE_Y, 0)))

    # Lèvre qui rentre dans la base et centre le couvercle, coupée là où passent les clips
    r_levre = R_INT - JEU_COUVERCLE
    levre = (cq.Workplane("XY").circle(r_levre).circle(r_levre - 1.6).extrude(HAUTEUR_LEVRE)
             .translate((0, 0, -HAUTEUR_LEVRE)))
    a_trou = math.degrees((LARGEUR_CLIP + 2) / r_levre)
    a_clip = math.degrees(LARGEUR_CLIP / r_levre)
    for angle in ANGLES_CLIPS:
        trou = tour([(r_levre - 2, -HAUTEUR_LEVRE - 1), (r_levre + 1, -HAUTEUR_LEVRE - 1), (r_levre + 1, 0.01), (r_levre - 2, 0.01)], a_trou)
        levre = levre.cut(trou.rotate((0, 0, 0), (0, 0, 1), angle - a_trou / 2))
    couvercle = couvercle.union(levre)

    # Clips : un bras souple et son crochet (pente à 45° dessous pour entrer, à 45° dessus pour ressortir)
    r_ext, r_int, L, S = r_levre, r_levre - EP_CLIP, L_CLIP, SAILLIE_CLIP
    profil = [(r_int, 0.01), (r_ext, 0.01), (r_ext, -L + 2 * S + 0.8), (r_ext + S, -L + S + 0.8),
              (r_ext + S, -L + S), (r_ext, -L), (r_int, -L)]
    for angle in ANGLES_CLIPS:
        couvercle = couvercle.union(tour(profil, a_clip).rotate((0, 0, 0), (0, 0, 1), angle - a_clip / 2))

    # Glissière de l'écran, sous la fenêtre : deux rails le long des côtés x, avec un rebord qui
    # tient la carte par-dessous, une butée côté y- et l'entrée côté y+ (côté broches).
    # On glisse l'écran pour le mettre ou le sortir ; un petit cran à l'entrée le retient.
    e = ECRAN[0] + JEU
    h = EP_PLAQUE_ECRAN + LEVRE_GLISSIERE   # profondeur des rails sous le couvercle
    debut, fin = -e / 2 - 1.2, e / 2 + 3    # les rails dépassent de 3 mm à l'entrée pour porter le cran
    longueur, milieu = fin - debut, (fin + debut) / 2
    for sx in (-1, 1):
        mur = boite(1.2, longueur, h, sx * (e / 2 + 0.6), milieu, -h)
        rebord = boite(LEVRE_GLISSIERE, longueur, LEVRE_GLISSIERE, sx * (e / 2 - LEVRE_GLISSIERE / 2), milieu, -h)
        cran = boite(LEVRE_GLISSIERE, 1.5, CRAN_ECRAN, sx * (e / 2 - LEVRE_GLISSIERE / 2), e / 2 + 0.45, -h + LEVRE_GLISSIERE)
        couvercle = couvercle.union(mur).union(rebord).union(cran)
    couvercle = couvercle.union(boite(e + 2.4, 1.2, h, 0, -e / 2 - 0.6, -h))  # butée

    # Buzzer tourné vers le haut : ouverture ronde pour le son, et anneau dessous pour le tenir
    bx, by = BUZZER_HAUT_XY
    r_buzzer = BUZZER_D / 2 + JEU / 2
    anneau = cylindre(r_buzzer + 1.2, 4, bx, by, -4).cut(cylindre(r_buzzer, 4, bx, by, -4))
    couvercle = couvercle.union(anneau)
    couvercle = couvercle.cut(cylindre(TROU_BUZZER_HAUT / 2, EPAISSEUR_COUVERCLE + 2, bx, by, -1))
    return couvercle


def main():
    base = fabriquer_base()
    couvercle = fabriquer_couvercle()

    cq.exporters.export(base, str(DOSSIER / "hydroperf_base.stl"), tolerance=0.02, angularTolerance=0.1)
    # Couvercle retourné pour l'impression : face du dessus sur le plateau
    a_imprimer = couvercle.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, EPAISSEUR_COUVERCLE))
    cq.exporters.export(a_imprimer, str(DOSSIER / "hydroperf_couvercle.stl"), tolerance=0.02, angularTolerance=0.1)

    assemblage = cq.Assembly()
    assemblage.add(base, name="base")
    assemblage.add(couvercle.translate((0, 0, H_BASE)), name="couvercle")
    assemblage.export(str(DOSSIER / "hydroperf_boitier.step"))

    print(f"Diamètre extérieur : {2 * R_EXT:.1f} mm")
    print(f"Hauteur totale     : {H_BASE + EPAISSEUR_COUVERCLE:.1f} mm (base {H_BASE:.1f} + couvercle {EPAISSEUR_COUVERCLE})")
    return base, couvercle


if __name__ == "__main__":
    main()
