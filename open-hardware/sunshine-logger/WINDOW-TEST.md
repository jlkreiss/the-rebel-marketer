# Fiche d’essai derrière une fenêtre / Window test

**Non testé sur matériel.** Comparer des observations réelles, pas mesurer des heures d’ensoleillement certifiées.

1. Sans disque, installer A et B côte à côte, dans le même sens. Sous lumière diffuse stable, relever deux séquences d’une minute en intervertissant les modules et en conservant leurs étiquettes A/B.
2. Remettre A et B en place. Disque mat Ø24 mm, parallèle et centré sur B, à 12 mm au-dessus du plan sensible ; entraxe A/B 35 mm. Placer un carton mat près des capteurs sans les ombrager.
3. Enregistrer lumière diffuse, rayon direct observé sur le carton et reflet identifiable. Viser deux séquences d’une minute par situation si elle se produit. Noter les cas ambigus ou absents ; éviter l’ombre de l’opérateur.
4. Retour : CSV brut, heure locale de départ, orientation approximative, changements de réglage et intervalles annotés en secondes. Indiquer si B est à l’ombre. Ignorer les lignes en erreur ou au plein code pour la comparaison. Si les cas se recouvrent, ne pas fixer de seuil.

`debut_s,fin_s,situation_observee,ombre_sur_B,remarque`

**Geometry / Géométrie.** Pour une surface utile supposée de 3 mm de diamètre, ce modèle idéal donne une ombre totale jusqu’à ~41°, partielle jusqu’à ~48°, puis aucune ombre. Angles mesurés par rapport à la normale au disque. Ces valeurs ne sont pas des mesures.

**EN:** Log matched sensors without shade first, swap positions once, then mount the shade over B. Annotate observed direct sun, diffuse light and identifiable reflections; retain ambiguous intervals. Return raw CSV and time-aligned observations. Do not infer direct sun if the cases overlap.

Documentation CC BY-SA 4.0 ; géométrie du montage CERN-OHL-S-2.0. Crédit : TRM Open Hardware Studio.
