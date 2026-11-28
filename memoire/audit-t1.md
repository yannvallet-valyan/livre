# Audit complet du tome 1 (V3.79)

Méthode : (1) LanguageTool 6.8 (fr) + hunspell fr sur les 50 fichiers ; (2) scripts : typographie, jours/dates, âges ; (3) lecture intégrale dans l'ordre, chapitre par chapitre (cohérence interne, canon, T2/T3, saisons, objets, lune, heures).

## Résultats automatiques
- Orthographe : 205 alertes, toutes des noms propres (Vallorce, Varenne, Ménard, Pradel…). Aucune faute.
- Grammaire : 685 alertes LanguageTool, triées à la main ; ≈ 95 % de faux positifs (« Élise lut » pris pour une confusion nom/verbe, « s'était dit », italiques, dialogues d'enfants « Je sais pas » voulus). Corrigé : « pour leurs un an de mariage » (`11`) ; « de Élise Varenne » → « d'Élise » (`03`, `12`, `16`) ; « pour ne pas qu'on le punisse » (`41`).
- Typographie : propre (espaces insécables, guillemets « », tirets, aucun « ,, »).
- Jours de la semaine / dates : tous justes. Âges : tous cohérents avec le canon (Anselme 24 ans en 1980, Ruben 20 ans en 2137, Oriane 80 ans, Iris B 61 ans en 2164, etc.).
- Phases de lune : nouvelle lune 11 sept. 2026 (`01` « pas de lune ») ; dernier quartier ≈ 3 oct. (`12`) : justes.

## Lecture intégrale : corrections
- `05` : tilleul « nu » mi-septembre → « déjà jaunissant ».
- `09a` (ajout V3.75) : première fiole datée de l'été des 12 ans (Paladru), pas 2009 ; Élise mange la pomme entière, trognon compris (cohérent avec `05`).
- `36a` (ajout V3.77) recalé sur `02`-`04` : Noé sollicité **avant** Élise (raison officielle : « on n'a pas le droit de toucher au passé de ceux qui nous ont faits »), neuf jours de préparation, lentilles **à midi**.
- Inter-tomes : cabinet d'Étienne « au premier étage, au-dessus de la pharmacie, volets verts » (T1 `08`) → T2 `16c` corrigé ; refuge de 140 personnes en 2137 → T3 `11a` : 160 en 2158 (au lieu de 300).

## Avancement de la lecture
`00` → `47` lus : **lecture intégrale terminée**.
- Inter-tomes : T3 `41c` — Élise arrive le 15 sept. (pas le 17), Noé dès le début du mois (parti deux jours après elle) ; T3 `41g` — la règle du mètre naît sur le parapet en octobre (T1 `14`), pas « devant un lavoir » ; Élise comprend « quand il a dit ton nom » (le lavoir appartient au tour 47, 7 nov.).
- `19` : « une vieille femme l'avait entendue soixante-huit ans plus tôt » → « une jeune femme » (Rose a 26 ans en 1958).
- `24` : l'écharpe rendue par Nadia puis « oubliée » deux jours plus tard : le prétexte de Sophia est rendu explicite.
- Lac en novembre 2026 : une flaque noire **contre le mur** au milieu d'une plaine de vase (T1 `12`, `29`, `34`, `35`) ; T3 `38` et `canon.md` recalés (V3.78 avait écrit « à deux cents mètres du mur »).
- `40` : le 13 nov., le clocher perce « au milieu de la vase » (cohérent avec `34`, l'eau ne tenant plus qu'au pied du mur).
- Cahier noir : le compte « J + n » part de l'arrivée d'Élise (**15 sept. = J + 0**) : J + 33 mi-oct. (`18`), J + 37 ≈ 22 oct. (`19`), J + 61 = 15 nov. (`47`). T3 `13` rétabli à **J + 52** le 6 nov. (la V3.73 avait mis J + 50 à tort).

## Verdict
Le tome 1 est très cohérent : dates, jours, âges, cotes du lac, phases de lune, objets (fioles, badges, lampe, mouche, dessin) et chaînes de causes se tiennent d'un bout à l'autre. Les corrections concernent surtout des **ajouts récents** (V3.75-V3.77 : `09a`, `36a`) et des **raccords avec les tomes 2 et 3**, qui faisaient foi moins bien que le tome 1. Aucune faute d'orthographe ; une poignée de fautes de grammaire, corrigées.

## Pistes non corrigées (décision d'auteur)
- `01` porte encore la mention « *(premier jet — ~1 500 mots)* » (les autres : « *(premier jet)* »). Sans effet sur l'EPUB.
- Les tics restent nombreux (« il y avait », « comme on ») : à traiter dans la passe de style, pas dans l'audit.
