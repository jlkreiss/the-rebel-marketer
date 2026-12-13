# 3D-PAWS Rain Gauge Maintenance Check / Carnet de contrôle du pluviomètre

TRM Open Hardware Studio · v0.1 · **Independent, not field-tested / Indépendant, non testé sur station réelle** · [Français](#français)

## English

Use this log to compare a tipping-bucket gauge before and after cleaning, repair or replacement. It complements the [3D-PAWS manual][manual] and its [calibration spreadsheet][official-sheet]; it does not prescribe a setting or acceptance threshold.

**Header:** station and gauge IDs; date; work done and part replaced; effective inside diameter of the circular collector; configured millimetres per tip; component/software revisions; water delivery method and flow. If diameter or configuration changed, record the old and new values separately.

| State | Run | Input (mL) | Duration | Logged tips | Manual tips if available | Residual water, leaks or other notes |
| --- | --- | --- | --- | --- | --- | --- |
| Before | 1 | | | | | |
| Before | 2 | | | | | |
| Before | 3 | | | | | |
| After | 1 | | | | | |
| After | 2 | | | | | |
| After | 3 | | | | | |

Follow the official manual. Keep the start condition, end rule and delivery rate comparable. Record actual input volume rather than confusing it with the mass collected in the official calibration procedure. Keep manual and electronic counts separate. If no pre-service test exists, mark **baseline unavailable**; do not infer a change.

For a circular opening with measured diameter *D* in mm: **reference depth (mm) = 1,000 × input volume (mL) ÷ [π × (D/2)²]**. Indicated depth = logged tips × configured mm per tip. Percent error = 100 × (indicated depth − reference depth) ÷ reference depth. Do not compute a result with missing or nonpositive diameter, volume or coefficient, or with a missing count. Zero logged tips in an otherwise valid run is a result to investigate, not a missing value. Compare mean indicated depths and ranges only for comparable runs; investigate leaks, residual water and missed or duplicate pulses before attributing an observed change.

**Fictional worked example.** With *D* = 190 mm, 2,835 mL per run and 0.2 mm/tip, the reference is approximately 100.0 mm. Counts of 500, 499 and 501 give a mean of 100.0 mm (99.8–100.2); counts of 485, 486 and 484 give a mean of 97.0 mm (96.8–97.2). The approximately −3.0 mm change calls for a repeat check; it is not proof that the replaced part caused it.

## Français

Ce carnet sert à comparer les mesures avant et après nettoyage, réparation ou remplacement. Il complète le [manuel du projet][manual] et son [tableur d’étalonnage][official-sheet], sans prescrire de réglage ni de seuil d’acceptation.

**En-tête :** identifiants de la station et du pluviomètre, date, intervention et pièce changée, diamètre intérieur utile du collecteur circulaire, coefficient configuré en mm par basculement, versions des pièces et du logiciel, méthode et débit de versement. Si le diamètre ou le réglage change, relever les valeurs avant et après.

| État | Essai | Volume introduit (mL) | Durée | Basculements enregistrés | Comptage manuel si disponible | Résidu, fuites et autres notes |
| --- | --- | --- | --- | --- | --- | --- |
| Avant | 1 | | | | | |
| Avant | 2 | | | | | |
| Avant | 3 | | | | | |
| Après | 1 | | | | | |
| Après | 2 | | | | | |
| Après | 3 | | | | | |

Suivre le manuel officiel. Garder le même état de départ, la même règle de fin et un débit comparable. Mesurer le volume introduit ; ne pas le confondre avec la masse recueillie pour l’étalonnage officiel. Noter séparément les comptages manuel et électronique. Sans mesure préalable, écrire **référence précédente indisponible**.

Pour une ouverture circulaire de diamètre mesuré *D* en mm : **hauteur de référence (mm) = 1 000 × volume introduit (mL) ÷ [π × (D/2)²]**. Hauteur indiquée = basculements enregistrés × coefficient configuré. Écart signé (%) = 100 × (hauteur indiquée − hauteur de référence) ÷ hauteur de référence. Ne pas calculer si diamètre, coefficient ou volume sont manquants ou non positifs, ou si le comptage est absent. Zéro basculement enregistré dans un essai par ailleurs valable est un résultat à examiner, pas une valeur manquante. Comparer moyennes et plages sur des essais comparables ; vérifier les fuites, résidus ou impulsions manquantes ou doublées avant d’attribuer un changement.

**Exemple fictif vérifié.** Collecteur de 190 mm, 2 835 mL par essai et 0,2 mm par basculement : référence ≈ 100,0 mm. Avant : 500, 499 et 501 basculements, moyenne 100,0 mm (99,8 à 100,2). Après : 485, 486 et 484, moyenne 97,0 mm (96,8 à 97,2). L’écart d’environ −3,0 mm justifie de refaire le contrôle ; il ne prouve pas que la pièce changée est en cause.

## License / Licence

© 2026 [The Rebel Marketer](https://therebelmarketer00.wixsite.com/the-rebel-marketer), TRM Open Hardware Studio. Original text and tables / Texte et tableaux originaux : [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The linked manual, spreadsheet and hardware retain their own terms.

[manual]: https://3dpaws.comet.ucar.edu/building-3d-paws/building-the-core-instruments/tipping-bucket-rain-gauge
[official-sheet]: https://docs.google.com/spreadsheets/d/1zfsArjV74BdeZ6WYWBsjU9aRDrJ3M1A3qX7iNRu8XcM/view
