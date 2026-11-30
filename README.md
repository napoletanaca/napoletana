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
