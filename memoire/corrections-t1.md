# Corrections du tome 1 — plan et suivi

Source : relecture externe de l'auteur (lecture du PDF, décembre 2026), complétée par la relecture V3.101. Contrainte de l'auteur : **ne pas réduire le nombre de pages** (on clarifie, on ne coupe pas).

Règle générale : ne rien modifier à l'intrigue, aux dates, aux règles du cristal ni aux émotions. Rendre le texte plus fluide, plus humain, plus limpide.

## 1. Ce qui fonctionne (à protéger)
- L'émotion par les objets : pommes, dentifrice, lentilles trop salées, 59 coups dans le mur, 44e fiole.
- L'interlude de Lyon (2033) : Anne nomme les étoiles ; le doute de Sophia (« de qui sa fille était la fille »).
- La boucle Épilogue / Coda : la Rouille revient par l'amour d'une mère (Iris B soulage les nuits d'Élise B), pas par un méchant.
- La mécanique du dénouement : inversion mère/fille en 2137, page déchirée glissée dans la boîte à chaussures (Coda), « la plus vieille » dans Anselme (cheveux longs, « maman ») = Élise B de 2164, fiole gardée par Sophia.

## 2. Zones de flou (narration)
| # | Problème | Solution | État |
|---|---|---|---|
| 1 | Chronologie : 1980 → 2026 → 2137 → 2026 sans repère sous les titres | Un repère **Lieu, date** sous chaque titre (`####` dans le fichier source, centré sous le titre dans le livre et l'EPUB) ; titres de parties de l'Épilogue et de la Coda complétés | fait (V3.103) |
| 2 | Épilogue (2137) : Iris est la mère, Élise la fille ; le lecteur croit à une erreur de prénom | Dire tout de suite le lien (« Sa mère s'appelait Iris ») et annoncer la tradition des prénoms tirés du carnet | fait (V3.103) |
| 3 | `31-le-premier-passeur.md` (ch. 27 affiché) : monologue d'Anselme trop dense (couches, tours, tour brisé, bocal envoyé à Kerr) | Découper avec des réactions courtes et directes d'Élise | fait (V3.103) |
| 4 | Annexe : « Hôte W. (1958) » trop cryptique | Rappel discret (la nuit de Rose, le chantier) sans rien révéler du tome 2 | fait (V3.103) |

## 3. Style : « dé-robotiser »
| Tic | Consigne | État |
|---|---|---|
| « Pas X. Y. » (négation puis correction), « Ce ne fut ni… ni… » | En supprimer la grande majorité, dire directement ce qu'est la chose. **Garder** le motif de la main levée (« Pas pour appeler. Pas pour chasser. ») | fait (V3.103), voir comptes |
| Phrases longues à incises multiples | Couper quand l'action ou la mécanique est complexe | fait sur les passages signalés |
| Dialogues sentencieux (maximes) | Répliques plus orales ; Mathis (9 ans) et Anne (6 ans) parlent comme des enfants | fait (V3.103) |
| « Mains à plat sur les cuisses » | Réservé à la lignée Varenne/Roch (Élise, Sophia, Anselme, Rose, Iris, Mathis) et aux scènes où le geste trahit une présence (Étienne habité par Noé, Ruben qui reprend la place d'Élise). Retiré ailleurs (Oriane) | fait (V3.103) |
| Anaphores « Elle pensa… Elle pensa… », « Elle lut… » | Alléger les séries | fait (V3.103) |

## 4. Mise en page et technique
- **Vérifié** : les fichiers source et l'EPUB sont propres. Tirets cadratins présents dans tous les chapitres, aucun caractère cyrillique, aucun résidu LaTeX (`$…$`), guillemets « » corrects. Les défauts relevés dans le PDF (`$\hat{E}.$`, `ligne В`, `<<<`, tirets absents, deux-points effacés, `C H A P I T R E`) viennent de la conversion du PDF, pas du texte. **Pour un PDF, l'exporter depuis l'EPUB** (Calibre) ou imprimer la page du lecteur en ligne.
- **Textes écrits** (carnet, lettres, mots laissés) : lignes préfixées par `> ` dans la source → bloc en retrait, en italique (livre en ligne et EPUB).
- **Archives** (rapports, registre, cahier noir de K.) : lignes préfixées par `>> ` → bloc en retrait, police sans empattement.
- **Repère de lieu/date** : ligne `#### Lieu, date` sous le titre.

## 5. Consigne réutilisable (pour une IA ou un correcteur)
> Révision stylistique, clarté et mise en page de *La Rouille*. Ne modifie rien à l'intrigue, aux dates, aux règles du cristal ni aux émotions. Ne raccourcis pas le texte. 1) Raccourcis les phrases trop chargées d'incises ; supprime la plupart des « Pas X. Y. » pour affirmer directement ; évite les anaphores mécaniques ; réserve « les mains à plat sur les cuisses » à la lignée Varenne/Roch. 2) Dialogues au tiret cadratin, moins solennels, adaptés à l'âge (Mathis 9 ans, Anne 6 ans). 3) Un repère Lieu, date sous chaque titre ; transitions limpides (cabine d'Anselme, inversion mère/fille de l'Épilogue). 4) Textes écrits en italique et en retrait ; archives en bloc distinct ; guillemets « », deux-points et tirets intacts.

## 6. Comptes (tome 1)
| Indicateur | Avant (V3.102) | Après (V3.103) |
|---|---|---|
| Phrases « Pas … . » (toutes formes) | 62 | 48 : les constructions « Pas X : Y » / « Ce n'était pas X. C'était Y » ont été réécrites (~25) ; restent les emplois naturels (« Pas encore », « Pas beaucoup », « Pas un grain », énumérations « Pas de Rouille, pas de refuge ») et le motif de la main levée |
| « à plat sur » | 22 | 21 (Oriane retirée ; les autres appartiennent à la lignée ou signalent une présence) |
| « Elle pensa » en série | séries dans `04`, `23`, `38`, `45` | séries cassées ; le compte à rebours de `42` est gardé (rythme voulu) |
| Mots (livre en ligne) | ~79 240 | ~79 570 (pas de perte de pages) |

## 7. Reste possible (non fait)
- Une passe plus profonde sur les phrases longues des chapitres les plus denses (`31`, `42`, `43`), si l'auteur la souhaite après relecture.
- Le même travail sur les tomes 2 et 3.
