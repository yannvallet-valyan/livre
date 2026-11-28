# La Rouille

Roman court de science-fiction (~250 pages) et version interactive jouable dans le navigateur.

> En 2137, l'humanité oublie. Élise Varenne part pour 2026, dans le corps de son arrière-arrière-grand-mère, afin d'empêcher la catastrophe. Elle va découvrir que la Rouille n'a pas d'origine. Elle a seulement un cycle.

## Organisation du dépôt

```
roman/
  bible/            Tout ce qui est « canon » : synopsis, personnages, univers, thèmes, style
  plan/             Plan chapitre par chapitre (24 chapitres, 3 actes)
  chapitres/        Les chapitres rédigés (un fichier par chapitre, en Markdown)
  notes/            Questions ouvertes, incohérences à résoudre, idées en vrac
  fiches/           Fiches personnages, lieux et objets : biographies et brief d'illustration
tome2/              Bible de travail du tome 2 (pitch, personnages, 1958, amorces posées dans le tome 1)
site/               Le livre interactif (HTML/CSS/JS purs, aucune dépendance)
  story.js          Toute l'histoire interactive : scènes, choix, variables
  engine.js         Le moteur (sauvegarde, carnet, retour arrière, effet « Rouille »)
scripts/
  build-book.js     Génère site/book.js (le livre linéaire) à partir de roman/chapitres/*.md
  build-epub.py     Génère site/la-rouille.epub (liseuses, Kindle) à partir de roman/chapitres/*.md
  cover.html        Ancienne source de la couverture (remplacée par couvertures/)
couvertures/        Couvertures des trois tomes (PNG 1024×1536) ; JPEG dans site/cover*.jpg
  check-story.js    Vérifie le graphe de l'histoire (liens cassés, impasses, scènes orphelines)
```

## Écrire le roman

- Un chapitre = un fichier `roman/chapitres/NN-titre.md`.
- Le suivi d'avancement est en tête de `roman/plan/plan-chapitres.md`.
- Avant d'écrire, relire `roman/bible/themes-et-style.md` (voix, temps, règles de ton).
- Ce qui reste flou ou contradictoire va dans `roman/notes/questions-ouvertes.md`.

## Le site : trois onglets

- **Roman interactif** : l'histoire à choix (`site/story.js`).
- **Le livre** : lecture linéaire, sommaire + chapitres, générés depuis `roman/chapitres/`.
  Après avoir écrit ou modifié un chapitre : `node scripts/build-book.js` (Vercel le lance aussi à chaque déploiement).
- **Chronologie** : schéma temporel des voyages et des lignées (`site/chrono.js`), dévoilé acte par acte pour éviter de gâcher la lecture.

## Version téléchargeable (EPUB / Kindle)

Le livre est disponible en **EPUB**, avec couverture, table des matières et tous les chapitres : `site/la-rouille.epub` (lien « Télécharger le livre » dans l'onglet *Le livre*).

- **Kindle :** envoyer le fichier avec *Envoyer vers Kindle* (amazon.fr/sendtokindle, application mobile ou extension) ou par e-mail à l'adresse Kindle personnelle. Amazon accepte l'EPUB directement.
- **Autres liseuses :** Kobo, Apple Livres, Calibre, etc., ouvrent le fichier tel quel.
- **Régénérer après avoir modifié un chapitre :**

```bash
python3 scripts/build-epub.py --author "Nom de l'auteur"
```

Le nom d'auteur par défaut est « L'auteur » : à changer avant toute diffusion.

## Lancer le livre interactif

```bash
python3 -m http.server 8080 -d site
```

Puis ouvrir http://localhost:8080. (Ouvrir `site/index.html` directement fonctionne aussi.)

## Écrire / modifier l'histoire interactive

Tout se passe dans `site/story.js`. Une scène ressemble à ceci :

```js
lac: {
  chapter: "Acte I — La greffe",
  title: "Le lac",
  pov: "elise",                       // "elise" | "sophia" | "neutre"
  text: [
    "Le froid vient avant tout le reste.",
    { if: "f.archives", t: "Tu repenses à la ligne des archives." }   // paragraphe conditionnel
  ],
  choices: [
    { label: "Rester immobile.", to: "ecoute", add: { discretion: 1 } },
    { label: "Marcher vers le barrage.", to: "barrage", if: "v.memoire > 2", flag: "a_marche" }
  ]
}
```

- `add` modifie les jauges (`confiance`, `memoire`, `discretion`, bornées de 0 à 5).
- `flag` pose un ou plusieurs drapeaux (accessibles dans les conditions via `f.nom`).
- `carnet` ajoute une entrée dans le carnet partagé d'Élise et Sophia.
- `if` est une condition JavaScript sur `v` (jauges) et `f` (drapeaux).
- Une scène avec `end: true` termine une branche.

Après toute modification : `node scripts/check-story.js`.

## État

- Roman : premier jet complet (~72 700 mots, environ 270 pages) : prologue, 37 chapitres, 7 interludes (Oriane, Hélène, Ruben, Kerr, Rose, Iris, Anne), épilogue, coda et annexe (amorce du tome 2). Trois époques entrelacées. Plan : `roman/plan/plan-chapitres.md`. Mécanique, nœud et carte des indices : `roman/bible/chronologie.md`.
- Interactif : histoire complète jouable (46 scènes, 5 fins : briser, rentrer, le nœud, la fin cachée « page blanche », l'oubli). Les choix des Actes I et II (compter avec le mur, parler à Sacha, garder le badge, la promesse…) débloquent des scènes et des fins.
