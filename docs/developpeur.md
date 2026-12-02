# Documentation développeur HydroPerf

Ce document complète le [README](../README.md) (compiler, téléverser, tester sans la carte). Il explique comment le boîtier est construit, comment le réparer et comment faire évoluer le programme.

## 1. Vue d'ensemble

```
téléphone (navigateur)  ── Wi-Fi « HydroPerf », sans Internet ──  ESP32
                                                                    ├─ serveur web : appli web/index.html + API /api/...
                                                                    ├─ algorithme d'hydratation, recalculé chaque seconde
                                                                    ├─ écran OLED, LED, vibreur, buzzer
                                                                    └─ mémoire flash (LittleFS) : profil, réglages, historique
```

- **Aucune dépendance extérieure** : pas de cloud, pas de compte, pas d'appli à installer. Le téléphone ouvre une page servie par le boîtier.
- **L'appli web** (`web/index.html`, un seul fichier HTML, CSS et JavaScript, sans bibliothèque) est intégrée au firmware au moment de la compilation.
- **Le téléphone donne l'heure** au boîtier (`/api/heure`), car l'ESP32 n'a pas d'horloge sauvegardée.
- **Pendant la sortie, le téléphone n'est pas nécessaire** : le boîtier calcule et alerte seul.

## 2. Matériel

| Composant | Référence | Rôle | Prix | Où le trouver |
|---|---|---|---|---|
| Carte ESP32 | ESP32 WROOM, 16 Mo de flash (`esp32dev`) ; une FireBeetle ESP32 marche aussi | Calcul, Wi-Fi, serveur web | *à compléter* | Fournisseurs d'électronique, fablab |
| Écran | OLED 0,96" SSD1306, 128 × 64, I2C | Gorgées et boisson | *à compléter* | |
| LED | Rouge 3 mm et résistance de 150 à 220 Ω | Signal visuel des alertes | *à compléter* | |
| Vibreur | Module vibrant Grove | Alerte au poignet | *à compléter* | |
| Buzzer | Buzzer Ø 15 mm | Alerte sonore (optionnelle) | *à compléter* | |
| Batterie | LiPo 1S 3,7 V (350 mAh au sprint 1 ; le boîtier prévoit 60 × 35 × 10 mm) | Alimentation | *à compléter* | |
| Chargeur | Module TP4056 avec protection | Charge USB, protection de la batterie | *à compléter* | |
| Interrupteur | Interrupteur à glissière | Marche/arrêt | *à compléter* | |
| Boîtier | Impression 3D, 2 pièces clipsées | Protection, fixation au bracelet | *à compléter* | Fablab |
| Bracelet | Scratch, 25 mm de large | Fixation au poignet ou au guidon | *à compléter* | |

> **À compléter :** références exactes, prix, fournisseurs, capacité de la batterie retenue, autonomie mesurée, filament et temps d'impression.

Tous ces composants sont **courants, standards et vendus séparément**. Aucun n'est propre à HydroPerf : chacun se remplace par un équivalent.

## 3. Câblage

![Schéma de câblage](cablage.svg)

| Composant | Broche du composant | ESP32 |
|---|---|---|
| Écran OLED | VDD / GND / SDA / SCK | 3V3 / GND / GPIO 21 / GPIO 22 |
| LED | anode, par la résistance / cathode | GPIO 26 / GND |
| Vibreur Grove | SIG / VCC / GND | GPIO 4 / 3V3 / GND |
| Buzzer | + / − | GPIO 17 / GND |
| Alimentation | batterie → TP4056 → interrupteur | VIN / GND |

- Les broches se changent dans `src/hydroperf/brochage.h` (LED, vibreur, buzzer) et en haut de `src/ecran_oled.cpp` (écran).
- **Résistance de la LED :** la broche sort 3,3 V. Avec environ 2 V aux bornes de la LED et 10 mA, (3,3 − 2) / 0,01 ≈ 130 Ω, d'où 150 à 220 Ω. Le calcul à 390 Ω du sprint 1 supposait une alimentation de 5 V.
- **L'alimentation** reprend le schéma du sprint 1 ([docs/sprint1_schema_electrique.pdf](sprint1_schema_electrique.pdf)) : batterie, module de charge TP4056, interrupteur sur la sortie OUT+, puis VIN de l'ESP32.

> **À vérifier sur le montage final :** l'alimentation du vibreur (3V3 ou 5 V) et la prise USB utilisée pour recharger (celle du TP4056 ou celle de l'ESP32).

## 4. Le boîtier imprimé en 3D

Le dossier `boitier/` contient :

| Fichier | Contenu |
|---|---|
| `boitier.py` | Le script qui génère le boîtier. Toutes les cotes sont réglables au début du fichier. |
| `hydroperf_base.stl` | La base, à imprimer ouverture vers le haut |
| `hydroperf_couvercle.stl` | Le couvercle, à imprimer face du dessus contre le plateau (déjà orienté) |
| `hydroperf_boitier.step` | Les deux pièces, modifiables dans Fusion 360, Onshape, FreeCAD… |

Pour le régénérer après avoir modifié une cote :

```sh
uv run --python 3.12 --with cadquery python boitier/boitier.py
```

**Conception :**
- **Forme** : un palet rond de Ø 98,8 mm et environ 66 mm de haut. La hauteur contient 35 mm de marge pour les câbles du prototype. Une version soudée et sans câbles Dupont pourrait être bien plus fine (variable `HAUSSE`).
- **Couvercle clipsé, sans vis** : 4 bras souples s'enclenchent dans une rainure de la base.
- **Étage du bas** : l'ESP32 et la batterie, posés librement. Le vibreur est dans un logement contre le fond, pour mieux transmettre la vibration au poignet.
- **Étage du haut** : l'écran glisse dans une glissière sous la fenêtre du couvercle. Le buzzer, tenu par un anneau, est tourné vers un trou du couvercle.
- **Côtés** : à droite l'interrupteur, à gauche la fente USB de l'ESP32.
- **Passants** devant et derrière pour un bracelet de 25 mm.
- **Jeu de 0,5 mm** autour de chaque composant (`JEU`) et de 0,25 mm pour le couvercle (`JEU_COUVERCLE`), à adapter à l'imprimante.

## 5. Démonter et réparer

1. **Éteindre** le boîtier avec l'interrupteur.
2. **Ouvrir** : déclipser le couvercle en le tirant doucement vers le haut, sans outil.
3. **Identifier la panne** avec l'onglet **Test** de l'appli (vibreur, buzzer, écran, alerte complète), ou avec `pio run -e test_oled -t upload` pour l'écran.
4. **Remplacer le composant** : chacun est un module séparé, relié par des fils. Respecter le brochage de la partie 3.
5. **Si le programme est en cause**, le renvoyer par USB : `pio run -t upload`. Les données de l'utilisateur sont conservées.
6. **Refermer** : remettre l'écran dans sa glissière, puis clipser le couvercle.

| Symptôme | Cause probable | Réparation |
|---|---|---|
| Rien ne s'allume | Batterie vide ou interrupteur | Recharger, contrôler l'interrupteur et la sortie OUT+ du TP4056 |
| L'écran reste noir | Fil VDD/GND, I2C ou écran | `test_oled` vérifie le câblage et cherche l'écran ; remplacer l'écran |
| L'écran devient blanc par moments | Faux contact | Souder ou raccourcir les fils |
| Pas de vibration | Fil SIG ou module | Onglet Test ; remplacer le module Grove |
| La carte redémarre en boucle | Moins de 16 Mo de flash | Adapter `board_upload.flash_size` et `board_build.partitions` dans `platformio.ini` |
| La pièce imprimée a cassé | Clip ou passant | Réimprimer la pièce seule à partir du STL |

**Fin de vie** : les modules (ESP32, écran, vibreur, buzzer, TP4056) se réutilisent tels quels dans d'autres montages. La batterie se dépose dans un point de collecte des piles et batteries, et le reste de l'électronique dans un point de collecte des déchets électriques (DEEE).

## 6. Le programme

| Fichier | Rôle |
|---|---|
| `src/hydroperf/hydroperf.cpp` | Démarrage, Wi-Fi en point d'accès, `hydroperf.local` (mDNS et DNS), serveur web et routes de l'API |
| `src/hydroperf/sortie.cpp` | Algorithme d'hydratation, alertes, phases du fractionné, pesées, capteurs simulés, sauvegarde de la sortie en cours |
| `src/hydroperf/stockage.cpp` | Lecture et écriture des fichiers dans la flash |
| `src/hydroperf/commandes.cpp` | LED, vibreur et buzzer (intensité du vibreur et du buzzer en PWM) |
| `src/hydroperf/brochage.h` | Les broches |
| `src/ecran_oled.cpp` | Affichage OLED : barres de gorgées, goutte, type de boisson, messages |
| `web/index.html` | L'appli web complète |
| `outils/faux_boitier.py` | Le même serveur et le même algorithme en Python, pour tester sans la carte |
| `outils/test_algo.py` | Tests de l'algorithme (22 tests) |

**Boucle principale** (`loop`) : DNS, requêtes web, `sortieTick()` (calcul de la seconde écoulée et alertes), `ecranTick()` (extinction de l'écran).

**Fichiers dans la flash (LittleFS)** : `/profil.json`, `/reglages.json`, `/courses.json` (séances enregistrées), `/historique.jsonl` et `/retours.jsonl` (une ligne JSON par sortie et par questionnaire), `/en_cours.json` (la sortie en cours, sauvegardée chaque minute pour reprendre après une coupure).

**Bibliothèques** : Adafruit SSD1306, Adafruit GFX, Adafruit ST7735 (ancien écran) et ArduinoJson 7. PlatformIO les installe seul.

## 7. API du boîtier

Toutes les routes répondent en JSON. Les requêtes `POST` envoient un corps JSON.

| Route | Méthode | Rôle |
|---|---|---|
| `/` | GET | L'appli web |
| `/api/etat` | GET | État de la sortie en cours (chrono, consigne, eau bue et perdue, capteurs) et des sorties LED/vibreur/buzzer |
| `/api/config` | GET | Profil, réglages et séances enregistrées |
| `/api/historique` | GET | Sorties terminées |
| `/api/retours` | GET | Questionnaires de fin de sortie |
| `/api/profil` | POST | Modifie le profil (poids, taille, capteurs, sel…) |
| `/api/reglages` | POST | Modifie les réglages (alertes, gorgée, écran…) |
| `/api/heure` | POST | `?t=` heure Unix donnée par le téléphone |
| `/api/seance`, `/api/bidons` | POST | Mémorise la dernière configuration de sortie |
| `/api/prevision` | POST | Ce qu'il faudra boire pour une configuration de sortie |
| `/api/courses`, `/api/courses/supprimer?id=` | POST | Enregistre ou supprime une séance |
| `/api/sortie/demarrer` | POST | Démarre une sortie avec sa configuration |
| `/api/sortie/pause`, `/api/sortie/terminer` | POST | Pause ou reprise, fin de sortie |
| `/api/sortie/meteo` | POST | `{"ressenti": 27}` : change la température pendant la sortie |
| `/api/sortie/bilan` | POST | `{"bu", "distance", "pesee"}` : bilan corrigé par l'utilisateur |
| `/api/retour` | POST | Questionnaire de fin de sortie |
| `/api/pesee` | POST | Pesée faite sans le boîtier |
| `/api/pesees/effacer`, `/api/historique/effacer`, `/api/retours/effacer` | POST | Effacements |
| `/api/commandes` | POST | `{"led":1,"vibreur":0,"buzzer":0}` : boutons de test |
| `/api/alerte/tester` | POST | Joue une alerte avec les réglages |
| `/api/ecran` | POST | `{"message":"..."}`, `{"gorgees":2,"boisson":1}` ou `{"effacer":true}` |
| `/api/sortie/vitesse`, `/api/sortie/simuler` | POST | Démo : accélère le temps ou simule la fin de la sortie |

Le format exact de chaque corps est commenté au-dessus de la route dans `hydroperf.cpp`.

## 8. L'algorithme

```
Sueur    = min(S_base × R_effort × R_météo, 2,5 L/h)
À boire  = min(f × Sueur, plafond)      f entre 0,5 et 0,8 selon la durée prévue
```

- Chaque seconde, « À boire » s'ajoute à un compteur.
- **Alerte** quand le compteur atteint les gorgées visées (2, ou 1 si l'effort est dur), au moins 4 min après la précédente, ou au bout de 20 min. Nombre de gorgées : 1 à 3.
- **Pesées** : une pesée avant et après une sortie personnalise `S_base`. Deux pesées à au moins 8 °C d'écart donnent l'effet personnel de la chaleur.

L'explication complète, avec les sources (ACSM, EFSA, Barnes…), est dans [docs/algorithme_hydroperf_complet.pdf](algorithme_hydroperf_complet.pdf). Les constantes sont en haut de `src/hydroperf/sortie.cpp`.

**Modifier l'algorithme :**
1. Changer `src/hydroperf/sortie.cpp`.
2. Faire **le même changement** dans `outils/faux_boitier.py`.
3. Lancer `python3 outils/test_algo.py` : les deux versions doivent donner les mêmes résultats.
4. Tester dans l'appli avec le faux boîtier, puis sur la carte.

## 9. Adapter HydroPerf

| Envie | Où |
|---|---|
| Changer une broche | `src/hydroperf/brochage.h`, `src/ecran_oled.cpp` |
| Utiliser l'ancien écran couleur ST7735 | Remplacer `+<ecran_oled.cpp>` par `+<ecran.cpp>` dans `platformio.ini` |
| Protéger le Wi-Fi par un mot de passe | `AP_PASSWORD` dans `hydroperf.cpp` (8 caractères minimum) |
| Changer le nom du réseau ou l'adresse | `AP_SSID` et `NOM_RESEAU` dans `hydroperf.cpp` |
| Ajouter une boisson ou une séance | `BOISSONS` et `SEANCES` dans `web/index.html` ; leurs valeurs (effort, sodium, glucides) dans `sortie.cpp` et `faux_boitier.py` ; pour une boisson, son nom court dans `NOMS` de `ecran_oled.cpp` |
| Régler l'alerte (durée, nombre d'impulsions) | `IMPULSIONS`, `IMPULSION_MS`, `PAUSE_MS` dans `sortie.cpp` |
| Changer la forme du boîtier | Les cotes en haut de `boitier/boitier.py` |

## 10. Limites du prototype

- **Capteurs simulés** : cardio, puissance et vitesse sont générés par `sortie.cpp` selon le profil. Il faudrait ajouter de vrais capteurs Bluetooth.
- **Météo saisie à la main** : le Wi-Fi du boîtier n'a pas Internet.
- **Niveau de batterie estimé** à partir du temps écoulé, pas mesuré : il faudrait relier la batterie à une broche analogique par un pont diviseur.
- **Un seul utilisateur** par boîtier.

## Licence

Le programme est sous licence MIT. Les plans du boîtier et la documentation sont sous licence CC BY-SA 4.0. Voir [LICENSE](../LICENSE).
