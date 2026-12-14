# Napoletana

Site bilingue (FR/EN) sur l'actualité mondiale de la pizza : https://napoletana.ca (GitHub Pages, branche `main`).

## Fonctionnement

- `content.fr.json` / `content.en.json` : **source du contenu** (actualités, recettes, techniques, tomates, fromages, farines, levures, autres ingrédients, cuisson). Les deux fichiers doivent rester alignés (mêmes nouvelles, mêmes `id` de recettes ; chaque recette a un `slug` propre à sa langue).
- `build.py` : génère le site statique à partir du contenu. À relancer après chaque modification :

  ```
  python3 build.py
  ```

- Fichiers générés (ne pas modifier à la main) : `index.html` (choix de langue), `fr/` (accueil, `ingredients/`, `cuisson/`, `recettes/`), `en/` (accueil, `ingredients/`, `baking/`, `recipes/`), `404.html`, `sitemap.xml`, `robots.txt`, `search.fr.json`, `search.en.json` (index du moteur de recherche).
- `illus.py` : illustrations SVG des ingrédients et des fours. Chaque élément de contenu peut avoir une clé `icon` (voir la liste `ICONS` dans `illus.py`).
- `assets/site.css`, `assets/site.js` : apparence, dessin de la pizza, filtre des actualités et calculatrice de pâte.
- `CNAME` : domaine personnalisé.

Une tâche planifiée Claude met le contenu à jour chaque matin, relance `build.py` et pousse le résultat.

## Réglages (`config.json`)

- `buttondown_username` : nom d'utilisateur Buttondown. Vide = pas de bloc d'inscription à l'infolettre.
- `goatcounter_code` : code GoatCounter (la partie avant `.goatcounter.com`). Vide = pas de statistiques.

## Illustrations des recettes

Chaque recette a une clé `art` (identique en FR et EN) : `base` (round, teglia, detroit, dough), `sauce` (tomato, white, none) et `toppings`
(voir `TOPPINGS` dans `illus.py`). `build.py` écrit `assets/recipes/<id>.svg` et, si le paquet Python `cairosvg` est installé, `assets/recipes/<id>.png`
(utilisé par Google et les réseaux sociaux). Flux RSS : `/fr/feed.xml` et `/en/feed.xml`.

## Indice du prix de la pizza (prices.json)

`prices.json` alimente les pages `/fr/prix/` et `/en/prices/`. Chaque entrée de `places` :
`{id, name, area{fr,en}, pizza{fr,en}, format (round|pan|halfmeter), size_in, size_src (menu|info|null), price, url, checked}`.
Les prix viennent uniquement du menu officiel ou de la page de commande propre au restaurant (jamais des applications de livraison).
`build.py` calcule la médiane et la moyenne, puis ajoute ou remplace le point de la date `updated` dans `history` (ne pas éditer `history` à la main).
La tâche planifiée revérifie les prix chaque mercredi ; un prix non revérifié depuis plus de 31 jours est signalé « à revérifier ».

## La pizza à Ottawa (ottawa.json)

`ottawa.json` alimente `/fr/ottawa/` et `/en/ottawa/` (sélection éditoriale par style) et l'encadré « Ottawa » de l'accueil.
Chaque pizzeria : `{id, style, name, area{fr,en}, address{fr,en}, url, price_id?, blurb{fr,en}}`. `price_id` relie la fiche à une entrée de `prices.json`.
Aucune note Google ni avis recopié ; les descriptions sont rédigées dans nos mots.

## IndexNow

`indexnow.py` signale à IndexNow (Bing et autres) les pages du sitemap modifiées le jour même (`--all` : toutes les pages).
La clé publique est dans `c0b04e655c08bc0bf62a30cdb0940268.txt`. Le script n'échoue jamais : sans accès réseau à api.indexnow.org, il l'indique et s'arrête.
