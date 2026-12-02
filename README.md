# HydroPerf

Boîtier de rappel d'hydratation pour la course, le trail et le vélo, à base d'ESP32.

Pendant la sortie, le boîtier estime l'eau perdue en transpirant et prévient quand boire : vibration et/ou bip, LED, et un écran qui affiche le nombre de gorgées et la boisson à prendre. Il se règle depuis une appli web servie par l'ESP32 sur son propre Wi-Fi, sans Internet.

| Documentation | |
|---|---|
| [Manuel utilisateur](docs/manuel_utilisateur.pdf) | Utiliser le boîtier et l'appli |
| [Documentation développeur](docs/developpeur.md) | Matériel, câblage, boîtier 3D, réparation, API, algorithme |
| [Algorithme d'hydratation](docs/algorithme_hydroperf_complet.pdf) | Formules, sources et exemples |

## Matériel

- ESP32 WROOM avec 16 Mo de flash (`esp32dev`, une FireBeetle ESP32 marche aussi)
- Écran OLED 0,96" SSD1306 128×64 en I2C
- LED rouge 3 mm et sa résistance
- Module vibreur Grove
- Buzzer
- Batterie LiPo, module de charge TP4056 et interrupteur
- Boîtier imprimé en 3D (`boitier/`)

Le schéma de câblage est dans [docs/cablage.svg](docs/cablage.svg), le schéma électrique du sprint 1 dans [docs/sprint1_schema_electrique.pdf](docs/sprint1_schema_electrique.pdf).

## Brochage

| Composant | ESP32 |
|---|---|
| LED | GPIO 26 |
| Vibreur (SIG) | GPIO 4 |
| Buzzer | GPIO 17 |
| OLED SDA / SCK | GPIO 21 / GPIO 22 |
| OLED VDD / GND | 3V3 / GND |

Les broches sont dans `src/hydroperf/brochage.h` et en haut de `src/ecran_oled.cpp`.

L'ancien écran ST7735 1,8" (SPI) marche toujours : remplacer `+<ecran_oled.cpp>` par `+<ecran.cpp>` dans l'environnement `hydroperf` de `platformio.ini`. Son brochage est en haut de `src/ecran.cpp`.

## Organisation

```
platformio.ini        environnements de compilation
src/
  hydroperf/          l'application
    hydroperf.cpp       Wi-Fi, hydroperf.local, serveur web et API
    sortie.cpp          algorithme d'hydratation, alertes, pesées, capteurs simulés
    stockage.cpp        profil, réglages, séances et historique (LittleFS)
    commandes.cpp       LED, vibreur, buzzer
  ecran_oled.cpp      affichage OLED (ecran.cpp : ancien écran ST7735)
  main.cpp            sprint 1
  diag*/, test*/      tests et diagnostics des écrans
web/index.html        appli web, intégrée au firmware
outils/
  faux_boitier.py     imite la carte pour tester l'appli sur l'ordinateur
  test_algo.py        tests de l'algorithme
boitier/              boîtier imprimé en 3D (STL, STEP et script qui les génère)
docs/                 manuel, documentation développeur, câblage, algorithme
archives/             anciennes versions, non compilées
```

## Compiler et téléverser

Avec [PlatformIO](https://platformio.org/) (extension VS Code ou ligne de commande ; sans installation : `uvx --from platformio pio`).

```sh
pio run -t upload -t monitor                  # application HydroPerf
pio run -e <environnement> -t upload          # autre programme
```

| Environnement | Carte | Rôle |
|---|---|---|
| `hydroperf` | ESP32 | l'application (par défaut) |
| `sprint1` | ESP32 | LED, vibreur et buzzer pilotés depuis une page web |
| `test_oled`, `test_oled_esp8266` | ESP32, ESP8266 | test de l'écran OLED et de son câblage |
| `diag`, `diag_xiao`, `diag_uno`, `diag_esp8266` | ESP32, XIAO nRF52840, UNO, ESP8266 | diagnostic de l'écran ST7735 |
| `test_uno`, `test_esp8266` | UNO, ESP8266 | test minimal de l'écran ST7735 |

La page web et les icônes sont intégrées au firmware : après une modification de `web/`, il suffit de le renvoyer. Un nouvel envoi n'efface pas les données enregistrées.

## Utilisation

1. Allumer le boîtier : il crée le Wi-Fi ouvert `HydroPerf` (mot de passe possible avec `AP_PASSWORD` dans `hydroperf.cpp`, 8 caractères minimum).
2. S'y connecter avec le téléphone et ouvrir http://hydroperf.local, ou http://192.168.4.1.
3. Remplir le profil, puis dans **Sortie** : sport, séance, durée ou distance, température ressentie et bidons. **Démarrer**.

Le boîtier calcule chaque seconde la sueur (`S_base × effort × météo`) et la part à boire, puis demande 1 à 3 gorgées au bon moment : 4 min au moins et 20 min au plus entre deux alertes, et pas en pleine fraction d'un fractionné. Il considère que l'utilisateur boit à chaque alerte ; le bilan de fin de sortie permet de corriger l'eau vraiment bue. Les pesées avant/après une sortie personnalisent la sueur de référence.

**Simulé dans le prototype** : les capteurs déclarés dans le profil (cardio, puissance, vitesse). La température ressentie est saisie à la main, car le Wi-Fi du boîtier n'a pas Internet.

**Enregistré dans la flash** : profil, réglages, séances, historique et retours. Une sortie en cours est sauvegardée chaque minute et reprend en pause après une coupure.

Les textes « Politique de confidentialité » et « Avertissement médical » de `web/index.html` sont des brouillons à remplacer par les versions définitives.

## Tester sans la carte

```sh
python3 outils/faux_boitier.py web/index.html 8765    # puis http://localhost:8765
python3 outils/test_algo.py
```

Le faux boîtier reprend l'API et l'algorithme de `sortie.cpp` : toute modification de l'algorithme se fait des deux côtés, puis se vérifie avec `test_algo.py`. `POST /test/avancer?s=600` fait avancer la sortie de 10 min.

## Sprint 1

`pio run -e sprint1 -t upload`, puis Wi-Fi `COUAD-ESP32` (mot de passe `couad2026`) et http://192.168.4.1. Brochage différent : LED sur GPIO 16, vibreur sur GPIO 4, buzzer sur GPIO 17.

## Problèmes courants

| Problème | Solution |
|---|---|
| L'OLED reste noir | Vérifier VDD et GND ; `test_oled` vérifie le câblage et cherche l'écran. |
| Le ST7735 reste blanc | Fil mal branché, ou carte 5 V (UNO) branchée en direct sur un écran 3,3 V. |
| L'écran devient blanc par moments | Faux contact : souder ou raccourcir les fils. |
| L'envoi échoue | Câble USB de charge seulement, ou maintenir BOOT pendant l'envoi. |
| La carte redémarre en boucle | Moins de 16 Mo de flash : adapter `board_upload.flash_size` et `board_build.partitions`. |
| hydroperf.local ne répond pas | « DNS privé » activé sur le téléphone : utiliser http://192.168.4.1. |

## Licence

Programme sous licence MIT ; plans du boîtier et documentation sous licence CC BY-SA 4.0. Voir [LICENSE](LICENSE).
