# ☀️ Sunshine Logger · Compteur de soleil

**Quand le soleil atteint-il vraiment ce coin de la pièce ?**  
*When does the sun actually reach this spot?*

Un projet du **TRM Open Hardware Studio**, par [The Rebel Marketer](https://therebelmarketer00.wixsite.com/the-rebel-marketer). Nous publions les plans, les tests et leurs limites pour que d’autres puissent les vérifier et les améliorer.

> **L’objet imaginé :** pose-le là où tu voudrais mettre une plante ou prendre ton café. Son carnet te montre les créneaux où le soleil atteint cet endroit, pas simplement si le ciel est clair. Par exemple : **10 h 20 → 11 h 45 · 1 h 25** (illustration, pas un relevé).

**Aujourd’hui : banc v0.4, non prototypé.** Le programme enregistre les deux voies brutes en CSV via USB. L’écran, le carnet hebdomadaire et la détection automatique ne sont pas encore implémentés. Sept tests logiciels sur bus simulés ont réussi. Aucun essai derrière une fenêtre réelle.

## Explore the bench · Explorer le banc

- [Câblage et acquisition](BENCH.md) : deux capteurs VEML7700, un Pico et un petit disque d’ombre.
- [Programme MicroPython](main.py) et [tests](test_main.py) : deux voies brutes, sans caméra ni cloud.
- [Fiche d’essai pour un atelier](WINDOW-TEST.md) : lumière diffuse, rayon observé et reflet. Si les signaux se ressemblent, pas de verdict inventé.

**EN:** An open bench design for recording how light reaches a specific indoor spot. Two matched light sensors feed a Pico; one sits under a small shade. The current software logs readings, **not** sunshine hours. The key field question is whether contrast can separate direct sun from bright diffuse light and reflections through a real window. The tests only cover simulated sensor communication.

## Licences

- Plan optique et câblage : [CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0.txt).
- Documentation et fiche d’essai : [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt).
- Programme et tests : [MIT](LICENSE-MIT.txt).

[Découvrir The Rebel Marketer](https://therebelmarketer00.wixsite.com/the-rebel-marketer) · [Autre projet du Studio : Boussole à vibrations](https://github.com/jlkreiss/vibration-compass)
