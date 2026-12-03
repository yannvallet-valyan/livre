# Révision stylistique — consignes et suivi (réutilisable pour les tomes 2 et 3)

Consigne de l'auteur (décembre 2026). On travaille **dans les fichiers source** (`*/chapitres/*.md`) : le livre en ligne, l'EPUB et les exports HTML/TXT en sont générés (`node scripts/build-book.js`, `python3 scripts/build-epub.py [--tome N]`, `python3 scripts/export-tome.py [--tome N]`).

## Ce qu'on ne touche pas
- Intrigue, dates, lieux, règles du cristal, prénoms, révélations. Aucune scène coupée, aucun résumé.
- Structure et marqueurs : titre `#`, ligne `*(premier jet)*`, repère `#### Lieu, date`, séparateurs `---`, intertitres `##`, textes écrits `> `, archives `>> `, tirets cadratins `— ` en tête de chaque réplique.
- Longueur : on ne raccourcit pas (l'auteur tient au nombre de pages).
- Les motifs de `memoire/style.md` (compte jusqu'à 59, lentilles trop salées, table pour cinq, craie, grain de beauté, « C'est qui ? / C'est toi », « Tu es en avance, cette fois », la main levée paume ouverte « comme on salue quelqu'un qu'on attendait »…). On garde le motif, pas forcément la tournure qui l'entoure.

## Ce qu'on fait (réécriture active)
1. **Tics de syntaxe IA**
   - Supprimer au moins 80 % des « Pas X. Y. » / « Pas X : Y » / « Ce n'était pas X. C'était Y » / « Ni X, ni Y. Ce fut Z » : dire directement ce que la chose est. (La main levée devient « Il leva la main, lentement, paume ouverte, comme on salue quelqu'un qu'on attendait », sans « Pas pour appeler. Pas pour chasser ».)
   - Casser les anaphores mécaniques (« Elle pensa… Elle pensa… », « Il raconta… Il raconta… », « Elle lut… »). Varier les attaques ; préférer un geste, une réaction.
2. **Phrases longues** : découper celles de plus de ~25 mots chargées d'incises, surtout dans les explications (cristal, tours, lignées, voyages). Remplacer l'abstrait par le concret.
3. **Dialogues** : plus oraux, plus courts, hésitations naturelles ; pas de maximes (sauf rares moments clés). Voix : Mathis (9 ans) et Anne (6 ans) parlent comme des enfants (« c'est pas », « faut », phrases simples) ; Corinne vive et familière ; Sophia et Étienne comme des adultes d'aujourd'hui ; Anselme bref ; Oriane froide ; Noé pudique.
4. **Geste « mains à plat sur les cuisses »** : réservé à la lignée Varenne/Roch (Rose, Anselme, Sophia, Élise, Iris, y compris Iris dans le corps de Mathis). Ailleurs (Étienne, Ruben, Noé, Oriane, Kerr…) : autre attitude naturelle.
5. **Technique** : pas de résidu de code ; guillemets « » ; deux-points présents ; chaque réplique commence par « — ». Les espaces insécables avant `: ; ? ! »` sont ajoutées automatiquement à la génération.
6. **Pronoms** (règle V3.101) : nommer dès qu'un « elle » peut hésiter entre deux femmes, ou entre une femme et un nom féminin (la voix, l'écriture, la paroi…).

## Vérifications après chaque tome
```bash
cd roman/chapitres   # ou tome2/chapitres, tome3/chapitres
grep -o "\(^\|[.!?] \)Pas [^.]*\." *.md | wc -l       # « Pas X. »
grep -c "Ce n'était pas .*\. C'était" *.md | grep -v ":0"
grep -n "à plat sur" *.md                               # vérifier le personnage
grep -c "Elle pensa\|Il pensa" *.md | sort -t: -k2 -rn | head
cat *.md | wc -w                                        # longueur
```

## Suivi — tome 1 (V3.105) : terminé
Les 50 fichiers de `roman/chapitres/` ont été relus et réécrits (sauf `47-annexe.md`, archive laissée telle quelle, et `99-note-de-lauteur.md`).

| Fichier | Fait | Notes |
|---|---|---|
| `00` → `09a` | oui | Prologue : « le village réapparut ». `01` : salut final direct (sans « Pas pour… »). `07` : post-it → « feuille arrachée au bloc ». `08` : Étienne serre ses mains entre ses genoux (plus « à plat »). |
| `10` → `19` | oui | `16` (Ruben) : mains nouées autour des genoux. Mathis/Corinne : « ne » tombé à l'oral. |
| `20` → `29` | oui | `24` : la dispute passe au dialogue direct. `26` (Noé) : mains refermées sur le drap. Sacha/Noé parlent jeune. |
| `30` → `39` | oui | `30` : fin « Elle n'a pas d'origine… Elle n'a que toi. » ; Sacha « se fige » (plus « à plat »). `36a` : front contre le mur. |
| `40` → `42` | oui | `42` : anaphores « Elle pensa » allégées (compte à rebours et « Elle ne dit pas soixante » gardés) ; Noé oral (« on peut plus rien abîmer »). |
| `43` | oui | Anselme et Kerr parlent oral ; Mathis enfantin (« Elle fait dodo, tranquille ») ; dernière main levée sans « Pas pour appeler. Pas pour retenir. » |
| `44` | oui | Anne (6 ans) : « Papa ! Regarde, le chasseur ! », « le chien à tatie Corinne », « Non ! Je les ai pas inventées. » |
| `45`, `46` | oui | Phrases longues découpées ; Élise (7 ans) « Il chante, là-dedans » ; Iris garde « à plat sur ses cuisses » (lignée). |
| `47` | non (voulu) | Archive `>>` du cahier noir : style télégraphique conservé. |

### Comptes (avant V3.105 → après)
| Mesure | Avant | Après |
|---|---|---|
| « Pas X. Pas Y. » | 5 | 2 (dialogue de `26`, conséquence « Pas de registre Marle. Pas d'Iris. » en `35`) |
| « Pas pour X. Pas pour Y. » | 2 | 0 |
| « Elle pensa » | 51 | 11 |
| « Il y avait » | 35 | 26 |
| « à plat sur » | — | 17, tous Rose / Anselme / Sophia / Élise / Iris, ou sur un objet (page, drap, papier peint, pierre) |
| Mots | 78 089 | 75 013 (−4 %, découpage des incises et suppression des redites ; rien de l'intrigue coupé) |

### Pour les tomes 2 et 3
Reprendre exactement la même méthode : un chapitre à la fois, remplacements ciblés (ancien → nouveau, chaque ancien passage unique), puis les commandes de vérification ci-dessus. Voix à surveiller en T2/T3 : les enfants (âge réel), Iris adulte (archiviste, phrases nettes), Kerr (froid, technique). Garder intacts les blocs `> ` et `>> `.

## Règle de clarté (V3.106-3.107) : qui parle, dans quel corps
Le livre fait partager un même corps à deux personnes (Élise/Sophia, Sacha-Noé/Étienne, Iris/Mathis…). Le lecteur doit toujours savoir qui agit.
- Début de chapitre ou reprise après `---` : nommer le sujet (« Sophia », « Élise », « Sacha »), jamais un « il / elle » seul.
- Après un paragraphe où Élise **et** Sophia sont nommées, le paragraphe suivant reprend par le prénom, pas par « Elle ».
- Un « il » ne doit jamais renvoyer à une chose (le froid, le nœud) quand un personnage masculin peut être compris : répéter le nom de la chose.
- À chaque arrivée dans un corps, dire tout de suite que ce corps n'est pas le sien (le nom peut venir plus tard).
- Outils : le script de repérage des débuts de scène et des « Elle » après « Élise + Sophia » (voir journal V3.107) se refait sur `tome2/chapitres` et `tome3/chapitres`.


## Suivi — tomes 2 et 3 (V3.111) : passe ciblée
Même méthode que le tome 1, mais par tic plutôt que chapitre par chapitre (≈ 160 000 mots). Blocs `> ` / `>> ` et cahiers de K. en italique laissés tels quels.

| Mesure | T2 avant → après | T3 avant → après | T1 (repère) |
|---|---|---|---|
| « Elle/Il pensa » | 82 → 15 | 86 → 18 | 14 |
| « Pas X. » (narration, regex large) | 25 → 16 | 38 → 20 | 49 |
| « Il y avait » | 145 → 78 | 111 → 62 | 61 |
| « ne bougea pas » | 27 → 12 | 23 → 9 | 9 |
| « Il se dit » en doublet | — | 30 → 14 | 2 |
| Phrases ≥ 45 mots (narration) | 35 → 14 | 31 → 17 | 4 |
| « à plat » hors lignée | Kerr, Étienne, Walther, Lise corrigés (mains jointes, croisées, poings appuyés) ; reste : Rose, Sophia, Iris, Sacha, Odette-Iris, objets | | |

- **Clarté (règle V3.106)** : 28 débuts de scène du T2 (1958 : Iris ou Rose ? Odette ou celle qui l'habite ?) et 27 débuts de chapitre du T3 (Kerr, Sacha, Iris, Agathe, Élise) nomment maintenant le personnage. `18-la-riviere` : « ce fils qui n'était pas le sien ».
- **Voix d'enfants** : Kerr à 4 et 6 ans (`21`, `23`), Sacha à 7 ans (`24b`) et 11 ans (T2 `22a`) laissent tomber le « ne ».
- **Reste possible** : une relecture complète chapitre par chapitre (dialogues adultes, incises moyennes, « quelque chose » ≈ 75 par tome, « très bas » ≈ 35).

## Suivi — tomes 2 et 3 (V3.114) : relecture complète
| Mesure | T2 V3.111 → V3.114 | T3 V3.111 → V3.114 | T1 (repère) |
|---|---|---|---|
| « quelque chose » | 74 → 49 | 80 → 51 | — |
| « très bas » | ≈ 35 → 30 | ≈ 35 → 26 | — |
| Paragraphes avec 5 phrases ou plus de suite ouvertes par « Il »/« Elle » | 239 → 138 → 91 (deux tomes ensemble) | T2 : 52 · T3 : 39 | 3 |
| … dont séries de 6 ou plus | 37 → 9 (deux tomes ensemble) | T2 : 4 · T3 : 5 | 0 |

- **Anaphores** : 378 fusions de phrases courtes de même sujet (« Il ouvrit la porte. Il entra. » → « Il ouvrit la porte et entra. »), puis une reprise à la main d'une soixantaine de paragraphes (sujet nommé, participe, ellipse, énumération). Les fusions fautives (temps différents, plus-que-parfait) ont été annulées.
- **Anaphores gardées volontairement** : le notaire (T2 `13c`, « Il dit que… »), la préfecture (T2 `17`, « Elle dit "cristal" »), Jean (T2 `21-jean`), la colère d'Iris (T3 `12`), les tours de K. (T3 `08`), la chambre de Sacha (T3 `28-la-nuit-de-decembre`), Walther (T3 `35c`, « Il avait cinquante ans. Il en avait cent. »), « Il pleura sur… » (T3 `28`).
- « Il/Elle dit, très bas : » alterne désormais avec « murmura : » et « dit à mi-voix : ».
- Fragments « à » / « Et à » laissés par des reprises antérieures réparés (T3 `33`, `34`, `35`, `37d`, `38`, `41`, `41g` ; T2 `32`).
- T3 `39` : « un garçon irait à l'école…, et qui ne saurait jamais » (relative sans antécédent) → « un garçon partait pour l'école, ce matin-là, qui ne saurait jamais ».
