# Manuel utilisateur HydroPerf

HydroPerf est un petit boîtier qui se porte au poignet ou sur le guidon pendant la course à pied, le trail ou le vélo. Il estime l'eau que tu perds en transpirant et te prévient quand boire, combien de gorgées et dans quel bidon. Tu le règles depuis ton téléphone, sur le Wi-Fi du boîtier, sans Internet ni compte à créer.

> **HydroPerf n'est pas un dispositif médical.** Les quantités sont des estimations. Écoute toujours ton corps : en cas de malaise, de soif intense, de crampes, de vertiges ou de nausées, arrête l'effort. L'avertissement complet est à la fin de ce manuel.

## 1. Le boîtier

| Élément | Où | À quoi il sert |
|---|---|---|
| Écran | Dessus | Affiche les gorgées à boire et la boisson, puis s'éteint |
| LED rouge | Dessus | S'allume pendant une alerte |
| Vibreur | Au fond, contre le poignet | Vibre 3 fois à chaque alerte |
| Buzzer | Sous le petit trou du couvercle | Bipe 3 fois si tu l'as activé |
| Bouton marche/arrêt | Côté droit | Allume et éteint le boîtier |
| Prise USB | Côté gauche | Recharge et mise à jour |
| Passants | Devant et derrière | Pour passer un bracelet |

**Lire l'écran pendant une alerte.** À gauche, les barres pleines indiquent le nombre de gorgées à boire, de 1 à 3. À droite, la goutte et le nom de la boisson indiquent le bidon : EAU, ELECTRO (électrolytes), ISO (isotonique) ou MAISON. Sur l'exemple ci-dessous : 2 gorgées de boisson isotonique.

<div class="figs"><figure><img src="img/ecran_alerte.svg" style="width:62mm"><figcaption>L'écran pendant une alerte</figcaption></figure></div>

## 2. Avant la première sortie

### Charger le boîtier

Branche un câble USB sur la prise du côté gauche.

> **À compléter :** durée de charge, autonomie et voyant de charge.

### Allumer et se connecter

1. Appuie sur le bouton du côté droit : l'écran affiche « HydroPerf prêt ! ».
2. Sur ton téléphone, connecte-toi au Wi-Fi **HydroPerf**.
3. Ouvre **http://hydroperf.local** dans le navigateur. Si la page ne s'affiche pas, ouvre **http://192.168.4.1**.

Le téléphone peut signaler que ce Wi-Fi n'a pas accès à Internet. C'est normal : reste connecté. Tout se passe entre le téléphone et le boîtier.

L'appli a cinq onglets en bas de l'écran : **Accueil**, **Sortie**, **Test**, **Profil** et **Réglages**.

<div class="figs">
<figure><img src="img/01_accueil.png"><figcaption>Accueil</figcaption></figure>
<figure><img src="img/02_profil.png"><figcaption>Profil</figcaption></figure>
<figure><img src="img/14_reglages.png"><figcaption>Réglages</figcaption></figure>
</div>

### Remplir ton profil

Dans **Profil**, touche une valeur pour la modifier :

- ton **poids** et ta **taille**, et ton sexe si tu veux bien le donner ;
- **Mon équipement** : coche ce que tu as (montre cardio, capteur de puissance, vitesse GPS). Dans ce prototype, leurs données sont simulées ;
- **ton allure en sortie longue** ;
- **les traces blanches de sel** sur tes vêtements après l'effort : elles indiquent si ta sueur est plutôt salée.

La carte **Ta transpiration de référence** montre ce que le boîtier estime pour toi. Les pesées permettent de l'affiner (partie 6).

### Régler tes alertes

Dans **Réglages** :

- **Tes alertes** : vibration, buzzer, ou les deux, et leur intensité. Touche **Tester** pour essayer.
- **Écran allumé pendant** : de 5 à 60 secondes. Plus c'est court, plus la batterie dure.
- **Une gorgée, c'est** : 30 mL par défaut. Pour connaître la tienne, bois 5 gorgées dans un bidon gradué et divise par 5. Plus cette valeur est juste, plus les conseils le sont.
- **Je calcule pour toi** : laisse-le activé. Le boîtier choisit alors seul le moment et le nombre de gorgées. Désactivé, il te rappelle de boire à intervalle fixe.

## 3. Préparer une sortie

Dans l'onglet **Sortie** :

1. **Sport** et **type de séance** : footing, sortie longue ou fractionné en course et en trail ; balade, endurance, tempo ou fractionné à vélo.
2. **Fractionné** : active **Détailler mon fractionné** et choisis un modèle (10 × 400 m, 30/30…) ou saisis le tien. Le boîtier placera tes gorgées pendant les récupérations.
3. **Durée et distance** : remplis deux valeurs sur trois parmi durée, distance et allure, l'appli calcule la troisième. Si tu ne sais pas, active **On verra comment je me sens**.
4. **Météo** : saisis la **température ressentie** annoncée par ton appli météo. Ce champ est obligatoire, car la chaleur change beaucoup ce que tu transpires.
5. **Tes bidons** : choisis leur nombre, leur taille et leur contenu. Pour une boisson du commerce, touche **Je connais la composition** et recopie l'étiquette : le sel en g pour 100 mL et les glucides en g pour 100 mL.
6. Lis **Ta prévision** : la quantité à boire et le rythme des gorgées. Touche **Démarrer** au moment de partir.

Pour réutiliser ces réglages plus tard, touche **Enregistrer cette séance** : elle apparaîtra dans **Mes séances**.

<div class="figs">
<figure><img src="img/05_preparation.png"><figcaption>Préparer une sortie</figcaption></figure>
<figure><img src="img/07_bidons.png"><figcaption>Les bidons</figcaption></figure>
<figure><img src="img/06_prevision.png"><figcaption>La prévision</figcaption></figure>
</div>

Pars bien hydraté : bois un peu dans les heures qui précèdent la sortie.

## 4. Pendant la sortie

Fixe le boîtier au poignet, vibreur contre la peau, ou sur le guidon. Tu peux ranger le téléphone : le boîtier calcule tout seul.

**À chaque alerte**, le boîtier vibre (ou bipe), la LED s'allume et l'écran affiche le nombre de gorgées et le bidon. Bois, puis continue. L'écran s'éteint de lui-même.

- Une alerte demande en général **2 gorgées**, 1 quand l'effort est dur, et jusqu'à 3 pour rattraper un retard, par exemple après une fraction.
- Deux alertes sont séparées de **4 minutes au moins** et de **20 minutes au plus**.
- En fractionné, le boîtier attend la récupération pour te faire boire.
- Si tous les bidons sont vides, l'écran affiche « Bidons vides ! Pense à remplir ».

Si tu as le téléphone avec toi, l'écran de sortie montre la consigne, ce que tu as bu et ce que tu as perdu. Touche la tuile **ressenti** pour corriger la météo si le temps change. **Pause** arrête le calcul (l'écran affiche « En pause ») et **Terminer** clôt la sortie.

Si le boîtier s'éteint pendant une sortie, rallume-le : la sortie reprend en pause là où elle s'était arrêtée.

<div class="figs">
<figure><img src="img/08_en_sortie.png"><figcaption>Une alerte dans l'appli</figcaption></figure>
<figure><img src="img/09_suivi.png" style="width:78mm"><figcaption>Ce que tu as bu et ce qui reste à boire</figcaption></figure>
</div>

## 5. Après la sortie

1. **Vérifie ton bilan.** Le champ **Eau vraiment bue** est pré-rempli comme si tu avais bu à chaque alerte. Corrige-le si tu as bu plus ou moins. Indique la **distance parcourue**, et ton **poids après la sortie** si tu t'es pesé avant de partir. Touche **Valider et passer au questionnaire**.
2. **Réponds au questionnaire** en quelques secondes : as-tu bu comme demandé, et les rappels étaient-ils bien dosés ? Tes réponses aident l'équipe à améliorer HydroPerf. Tu peux aussi toucher **Passer**.
3. **Consulte ton résumé** : l'eau perdue, à boire et bue, tes alertes, ton allure, ton cœur et ta transpiration au fil de la sortie.

En haut du questionnaire, l'appli t'indique aussi combien boire dans les heures qui suivent pour compenser l'eau perdue.

<div class="figs">
<figure><img src="img/10_bilan.png"><figcaption>Le bilan à vérifier</figcaption></figure>
<figure><img src="img/11_questionnaire.png"><figcaption>Le questionnaire</figcaption></figure>
</div>

<div class="figs"><figure><img src="img/12_graphique.png" style="width:82mm"><figcaption>Eau perdue, à boire et bue (les points sont les alertes)</figcaption></figure></div>

## 6. Affiner avec les pesées

Chacun transpire différemment. En te pesant avant et après une sortie, tu permets au boîtier de mesurer **ta** transpiration au lieu d'utiliser une moyenne.

1. Dans **Profil**, active **Affiner mes réglages avec des pesées**.
2. En préparant une sortie d'au moins 30 minutes, coche **Je me pèse aujourd'hui** et saisis ton poids juste avant de partir.
3. Pèse-toi **dès ton retour**, sans tes affaires mouillées, et saisis ton poids dans le bilan. Indique si tu as bu autre chose ou si tu es allé aux toilettes.

**Deux pesées à des températures très différentes** (au moins 8 °C d'écart, par exemple 18 °C puis 28 °C) apprennent au boîtier comment la chaleur te fait transpirer. Ses conseils s'adaptent alors mieux à la météo du jour.

Tu as déjà fait des pesées sans le boîtier ? Ajoute-les avec **Ajouter une pesée déjà faite**.

<div class="figs">
<figure><img src="img/03_profil_pesees.png" style="width:78mm"><figcaption>Ta transpiration de référence</figcaption></figure>
<figure><img src="img/04_pesee_manuelle.png"><figcaption>Ajouter une pesée déjà faite</figcaption></figure>
</div>

## 7. Tester le boîtier

L'onglet **Test** vérifie chaque élément : allumer et éteindre le vibreur ou le buzzer, déclencher une alerte complète, afficher une alerte ou un message sur l'écran. C'est la première chose à faire si une alerte ne se déclenche pas.

<div class="figs"><figure><img src="img/13_test.png"><figcaption>Test du boîtier</figcaption></figure></div>

## 8. Tes données

Tout reste **dans le boîtier** : profil, réglages, séances, historique des sorties et réponses aux questionnaires. Rien n'est envoyé sur Internet. Dans **Réglages**, rubrique **Confidentialité et RGPD**, tu peux :

- arrêter l'enregistrement de l'historique ;
- télécharger tes données au format CSV ;
- effacer l'historique.

**Limites du prototype.** Les données des capteurs (cardio, puissance, vitesse) sont simulées, et la météo est saisie à la main, car le Wi-Fi du boîtier n'a pas Internet. Les liaisons avec Strava, Garmin Connect et le GPS sont prévues mais pas encore disponibles.

## 9. Entretien, réparation et fin de vie

- **Le boîtier n'est pas étanche.** Il supporte la sueur et quelques gouttes, mais ne le passe pas sous l'eau et ne l'utilise pas sous une forte pluie.
- **Après la sortie**, essuie-le avec un chiffon légèrement humide.
- **Ne le laisse pas au soleil**, derrière un pare-brise ou près d'une source de chaleur : la batterie n'aime pas la chaleur.
- **Réparation.** Le couvercle est clipsé, sans vis. À l'intérieur, tous les composants sont courants et se remplacent un par un : carte ESP32, écran, vibreur, buzzer, LED et batterie. Les plans du boîtier, le schéma de câblage et le programme sont libres et se trouvent dans la documentation développeur.
- **Mise à jour.** Le programme se met à jour par la prise USB, sans effacer tes données.
- **Fin de vie.** Ne le jette pas à la poubelle. Donne les composants qui marchent encore à un fablab ou à un atelier de réparation. Sinon, dépose le boîtier dans un point de collecte des déchets électriques, en séparant la batterie.

## 10. Problèmes courants

| Problème | Solution |
|---|---|
| hydroperf.local ne s'ouvre pas | Ouvre http://192.168.4.1. Si ça ne marche toujours pas, désactive le « DNS privé » du téléphone. |
| Le téléphone se déconnecte du Wi-Fi HydroPerf | Il cherche Internet : choisis de rester connecté à ce réseau. |
| Je ne sens pas les alertes | Augmente l'intensité du vibreur, active le buzzer, et place le vibreur contre la peau. Vérifie avec **Test**. |
| Trop ou pas assez d'alertes | Vérifie ta taille de gorgée et la température ressentie, puis affine avec les pesées. Signale-le dans le questionnaire. |
| L'écran reste noir | C'est normal en sortie : il ne s'allume que pour les alertes. Sinon, vérifie la charge et utilise **Test**. |
| « Bidons vides ! » | Remplis tes bidons. Le boîtier considère qu'ils sont vides quand tu as bu leur contenu. |

## Avertissement médical

HydroPerf est une aide à l'hydratation pour le sport, pas un dispositif médical.

Les quantités conseillées sont des estimations calculées à partir de ton profil, de la météo et de capteurs simulés. Elles ne remplacent pas l'avis d'un médecin ou d'un professionnel de santé.

Écoute toujours ton corps : en cas de malaise, de soif intense, de crampes, de vertiges ou de nausées, arrête l'effort et demande de l'aide.

Si tu as une maladie (cœur, reins, diabète…) ou un traitement, demande conseil à ton médecin avant de suivre les recommandations de l'appli.

*Projet étudiant HydroPerf, IMT Atlantique, 2026. Documentation développeur : README du dépôt GitHub.*
