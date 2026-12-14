# Compteur de soleil TRM / Sunshine logger — bench v0.4
**Plan et programme non testés sur matériel.** TRM Open Hardware Studio.

| Connexion Pico (RP2040, non-W) | Module A | Module B |
|---|---|---|
| 3V3 OUT (broche 36) | alimentation du module 3,3 V | alimentation du module 3,3 V |
| GND (broche 8) | GND | GND |
| GP4 / GP5 (broches 6 / 7) | SDA / SCL | — |
| GP6 / GP7 (broches 9 / 10) | — | SDA / SCL |

Deux modules identiques compatibles 3,3 V, sans autre alimentation. Vérifier les résistances de tirage SDA/SCL à 3,3 V sur chaque bus ; certains modules les intègrent. Ne pas relier les deux paires SDA/SCL. USB pour l'alimentation du Pico et le port série ; aucun réseau. Adresse des deux capteurs : 0x10.

**Acquisition.** Exécuter main.py sous MicroPython sur le Pico. Capturer la sortie USB série dans un fichier CSV. Une ligne par seconde environ. Les fenêtres d'intégration internes ne sont pas synchronisées ; read_span_ms décrit seulement l'intervalle de lecture, pas l'écart réel entre intégrations. time_ms est un temps écoulé ; noter séparément l'heure de départ pour comparer aux observations. Au-delà du plein code ADC ou lors d'une erreur de lecture, ne pas interpoler. full_scale ne constitue pas un détecteur calibré de saturation optique. Les mesures restent en codes bruts et ne détectent pas à elles seules le soleil direct.

**Essai.** D'abord les deux capteurs sans disque, puis les intervertir sous le même éclairage. Ensuite, disque mat diamètre 24 mm centré sur B à hauteur 12 mm ; centres A/B espacés de 35 mm. Comparer les relevés à l'observation d'un carton mat sous ciel diffus, rayon direct et reflet. Noter aussi les zones ambiguës. Pas de boîtier final ni de seuil de classement avant mesures.

**Vérifications.** python3 -m unittest -v sous CPython : commandes envoyées et réponses de bus simulées, ordre des octets, zéro, code maximal, erreurs et format CSV. Aucun Pico, capteur ou résultat de mesure réel n'a été testé.

Sources : [Vishay VEML7700](https://www.vishay.com/docs/84286/veml7700.pdf), [brochage du Pico](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008309-DS-1-Pico-R3-A4-Pinout.pdf).

Documentation CC BY-SA 4.0 ; câblage CERN-OHL-S-2.0.
