# Audit complet du tome 2 (V3.80, terminé)

Même méthode que `audit-t1.md` : LanguageTool 6.8 + hunspell, scripts (typographie, jours/dates, âges), lecture intégrale dans l'ordre.

## Résultats automatiques
- Orthographe : 454 alertes au total ; celles d'orthographe sont toutes des noms propres, du latin d'exorcisme (`23`) ou des mots rares (« méthodicité », « ébréchement »). « Zürich » gardé dans l'adresse allemande de Margrit (`13b`, `31b`), « Zurich » ailleurs.
- Grammaire : 93 alertes non triviales, 4 vraies fautes corrigées : « que Hélène » (`22`), « qu'il n'avait pas apprise à gérer » (`24`), « elle se sentit froid dans le dos » (`19b`), « qui n'a pas répondu à personne » (`09z`).
- Typographie : propre.
- Jours de la semaine : le script ne voit que « jour + date » accolés ; la lecture a trouvé deux erreurs qu'il ne pouvait pas voir (le 20 août 1958 est un **mercredi**, `09z`/`12` ; le 2 févr. 2050 un **mercredi**, `19`). Le 5 mai 2046 avait déjà été corrigé en 6 mai (`16b`, V3.78).
- Âges : tous cohérents (Hélène 66 ans en 2026, 76 en 2036, † 81 ans en 2041 ; Sophia 45 ans en 2033, 53 en 2041, † 57 en 2045 ; Bastien 55 en 2046, 72 en 2063 ; Étienne 66 → 85 ; Théo 34 en 2063, 36 en 2065 ; Lise 36 en 2063 ; Mathis 40 en 2057).
- Étienne : la prédiction de Théo (« à quatre-vingt-sept ans », `28`) est démentie par Théo lui-même ; T3 `41e` (mort en 2066, 85 ans) reste compatible.

## Avancement de la lecture
Lecture intégrale `01` → `33` terminée.

## Lecture intégrale : corrections (au fil des chapitres)
- `03a` (ajout V3.76) recalé sur `03b` : Paul né et mort en 1954 (« aurait eu quatre ans »), enterré « sous un carré de lauze ».
- `03b` : revenu du pain de Rose cohérent avec le prix de la miche (40 F, `01b`) : 80 F par jour.
- `04c` : Odette rentre par « la rue de l'église » (la rue des Fontaines est à Vallorce-le-Haut, en 2026).
- T3 `14` : au premier lavoir (fin juillet 1958), Rose a encore ses tresses (elle les coupe le lendemain, `05b`).
- `05c` : anachronisme « taper à la machine » (Iris a grandi à Lyon dans les années 2030-2040) → « ni écran ni imprimante, pas même une machine à écrire ».
- `07` : Vallorce-Lyon ≈ 200 km (et non 260 ; Vallorce est à une heure de Grenoble).
- `09a` : déplacé en hiver 2034 (Sophia 45 ans, Iris 6 ans ; en mars 2033 elles avaient 44 et 5 ans) ; `canon.md` aligné.
- `09b` : Hélène a bien été mariée (T1 `10`) : « elle disait encore "mon mari", quarante-cinq ans après » ; visite à Rose au printemps **1986** (rencontre d'Anselme le 14 juillet 1985) ; « une enfant qui ressemblait à son grand-père ».
- `09y` : en 2041, Sophia a les cheveux longs et gris (la chimiothérapie commence en 2042, `14`).
- `09z`, `12`, `canon.md` : Orsini boit le **mercredi** ; le sabotage a lieu dans la nuit du mercredi 20 au jeudi 21 août 1958.
- `10` : à l'hôpital, la description de Moretti endormi venait avant qu'Iris ne monte l'escalier ; paragraphe remis à sa place.
- `13` : Jean « rentra du chef-lieu à pied » (et non « traversa les rues… quatorze kilomètres »).
- `13b` : la lettre est du 14 sept. et le dossier du 12 : « Avant-hier » (et non « Il y a une semaine ») ; Walther, fils de pasteur zurichois, est « protestant » (le curé, `23`, peut dire « luthérien »).
- `13c` : le notaire ne pouvait pas recevoir Jean le 25 sept. (il était en cellule du 9 au 30) → **jeudi 2 octobre**, « trois jours après sa libération » ; « la casquette à la main ».
- Fioles : 43 en 2026 (T1), puis une **44e**, Chartreuse, 12/11/2038, le jour des 50 ans de Sophia (née le 12 nov. 1988) : `14` « Quarante-quatre fioles… Il en manque une », `32` « Quarante-quatre » ; `06` elle « croyait ne jamais revoir » les fioles restées à Vallorce (elle les a récupérées).
- `16` : « dans le lac d'Annecy ».
- `17` : Grenoble n'a plus de tramways depuis 1952 → **trolleybus** ; photo du barrage « prise d'avion » (et non d'hélicoptère).
- `19` : Sacha naît le 3 févr. 2050 ; le travail commence le **mercredi** 2 (et non un dimanche) ; « Elle continua d'apprendre » (elle avait déjà appris le métier en six mois, `16c`).
- `19c` : « Cinquante-quatre quoi ? » ; Étienne **tutoie** Iris partout (comme dans `16c`, `19`, `19d`).
- `19d` : un gigot de deux kilos (et non 500 g).
- `21` : Odette révèle le baiser du canal (13 oct.) « trois jours après l'accident », et non « le jour de son retour » (30 sept.).
- `22b` : Mathis a commencé son cahier à **Vallorce**, au dos de la carte postale de Marseille de son père (T1 `21`).
- `22z` : Walther ne se signe pas (« il inclina seulement la tête, à la façon des protestants »).
- `23` : délai de la préfecture « avant le 14 novembre » (la messe de requiem est le 13) ; « casquette à la main ».
- **Dernière semaine de 1958 recalée sur T1 `32` (qui fait foi)** : le grand convoi vide le village du mardi 4 au jeudi 6 nov. (« vides depuis une semaine » le 13) ; Rose n'emballe qu'ensuite ; Odette part « vendredi, à l'aube, après la vanne » (elle frappe chez Rose le 13 à 23 h 45) ; le dernier camion du 13 (21 h) emporte des outils, « vide, à une maison près » (`26z`). Dernière exhumation (Eugénie, médaillon) le **matin du 11**, pendant les cloches de l'Armistice, et « Reste » le soir du 11, Jean endormi (`25`) : le 13 à 16 h Rose est chez elle (maire, gendarme, Walther). Jean part « dans le camion » (`27`), Walther « repasse » vers 1 h ; la pluie cesse vers 2 h, la boue durcit (T1 : « terre gelée »).
- `27`, `29`, `29b` : départ vers **3 h**, quand les lumières du chantier s'éteignent sauf une (T1), arrivée au mur vers 3 h 30 ; dans `29` la maison est vide (Jean et Anselme sont au Haut depuis 16 h : plus de geste vers Jean, le galet gris reste dans la poche) ; K. porte un **chapeau** et tient le boîtier de la main gauche (T1).
- `31` : à 8 h l'eau « passe le seuil » de la troisième maison (Walther y meurt 36 h plus tard, `31b`), elle ne la « noie » pas.
- `31b` : la lettre à Margrit reste dans le tiroir de la baraque (retrouvée à Genève en 2026, `13b`) ; Walther n'a donc pas la lettre sur lui ; « un jour d'octobre, sur le palier d'un notaire ».
- `33` : le soir du 14, les toits dépassent encore de l'eau ; Hélène vient voir Rose au **printemps 1986** et l'épouse « quelques mois plus tard » (aligné sur `09b`).

## Points laissés en l'état
- `19b` : Hugo « n'en veut pas » (d'enfants) en 2058 dans le tour brisé, alors qu'il est l'ancêtre de Noé dans le tour 47 (T3 `37d`). Ce n'est pas une contradiction (les deux tours divergent après 2026), mais c'est à garder en tête.
- `24` : Iris habite rue des Fontaines à partir de 2051 environ (après « quatre ans dans la maison d'en haut », `19`) ; le cabanon de 2049 est donc antérieur au déménagement. C'est vraisemblable, mais ce n'est jamais dit.
