#!/usr/bin/env python3
"""Génère le site statique Napoletana à partir de content.fr.json et content.en.json.

Sortie : index.html (choix de langue), fr/, en/, une page par recette,
sitemap.xml, robots.txt et 404.html. À relancer après chaque modification
du contenu :  python3 build.py
"""
import datetime
import hashlib
import html
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import illus  # noqa: E402

SITE = "https://napoletana.ca"
ROOT = os.path.dirname(os.path.abspath(__file__))
LANGS = ("fr", "en")


def asset_v(name):
    with open(os.path.join(ROOT, "assets", name), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Bodoni+Moda:opsz,wght@6..96,700&family=EB+Garamond:ital,wght@1,400;1,500&family=Figtree:wght@400;600;700&display=swap" rel="stylesheet">'

T = {
    "fr": {
        "dir": "recettes", "locale": "fr_CA",
        "menu": [("Actualités", "/fr/#news", []), ("Recettes", "/fr/#recipes", []),
                 ("Ingrédients", "/fr/ingredients/", [("Tomates", "tomates"), ("Fromages", "fromages"), ("Farines", "farines"), ("Levures", "levures")]),
                 ("Cuisson", "/fr/cuisson/", [("Bois", "bois"), ("Électrique", "electrique"), ("Gaz", "gaz")]),
                 ("Techniques", "/fr/#techniques", []), ("Calculatrice", "/fr/#calculator", []), ("Ottawa", "/fr/ottawa/", [("Pizzerias", "pizzerias"), ("Indice des prix", "/fr/prix/")])],
        "ingPath": "/fr/ingredients/", "bakePath": "/fr/cuisson/", "pricePath": "/fr/prix/", "ottPath": "/fr/ottawa/",
        "otT": "La pizza à Ottawa", "otShort": "Les pizzerias d'Ottawa", "otL": "Où manger une bonne pizza à Ottawa et dans la région : notre sélection, style par style.",
        "otSite": "Site officiel", "otPrice": "Pizza de base :", "otIdx": "voir l'indice", "otUpd": "Sélection revue le",
        "homeOtT": "Ottawa", "homeOtL": "La pizza près de chez nous : les prix de la semaine et nos adresses.",
        "homeIdx": "Prix médian d'une pizza de base cette semaine", "homeIdxN": lambda n: f"Relevé sur {n} pizzerias d'Ottawa et de la région.",
        "homeGuide": "Notre sélection de pizzerias, de la napolitaine au four à bois à la Detroit.", "homeGuideBtn": "Voir les pizzerias",
        "prT": "Indice Napoletana du prix de la pizza", "prShort": "Prix de la pizza à Ottawa",
        "prL": "Combien coûte une pizza de base à Ottawa et dans la région ? Le prix affiché de la Margherita ou de la pizza au fromage, relevé chaque semaine sur les menus en ligne des pizzerias.",
        "prMed": "Prix médian", "prMin": "La moins chère", "prMax": "La plus chère", "prN": "Pizzerias suivies",
        "prRank": "Classement", "prRankL": "Du prix affiché le plus bas au plus élevé. L'équivalent 12 pouces ramène le prix à une même surface quand le diamètre est connu.",
        "prH": ["Pizzeria", "Secteur", "Pizza", "Format", "Prix", "Équiv. 12 po", "Vérifié le"],
        "prFmt": {"round": "Ronde", "pan": "Plaque", "halfmeter": "Demi-mètre"}, "prNoSize": "taille non indiquée",
        "prOld": "à revérifier", "prHist": "Évolution du prix médian", "prHistOne": "Premier relevé : la courbe se dessinera à partir de la deuxième semaine.",
        "prMethT": "Méthode",
        "prMeth": ["On retient la pizza de base de chaque pizzeria (Margherita ou fromage) dans le plus petit format entier proposé.", "Les prix viennent du menu en ligne de la pizzeria ou de sa propre page de commande, jamais des applications de livraison, dont les prix sont souvent plus élevés.", "Les prix sont avant taxes et pourboire. Les promotions et les heures de rabais ne sont pas comptées.", "Le signe ~ indique un diamètre tiré d'une autre source que le menu : l'équivalent 12 pouces est alors approximatif.", "Chaque mercredi, les prix sont revérifiés sur les menus et la date de vérification est mise à jour. Un prix non revérifié depuis plus d'un mois est signalé."],
        "prWarn": "Prix relevés sur les menus en ligne : vérifiez auprès de la pizzeria avant de commander.", "prSrc": "Voir le menu",
        "prTeaser": "Le prix médian d'une pizza de base à Ottawa et le classement des pizzerias, mis à jour chaque semaine.", "prOpen": "Voir l'indice", "otherId": "autres", "otherT": "Huile, basilic et autres",
        "ingPageT": "Ingrédients", "ingPageL": "Tomates, fromages, farines et levures : bien les choisir et bien les préparer.",
        "bakePageT": "Cuisson", "bakePageL": "Four à bois, électrique ou au gaz : températures, temps de cuisson et gestes pour chaque type de four.",
        "tomT": "Les tomates", "cheT": "Les fromages", "keep": "À retenir",
        "specTemp": "Température", "specTime": "Cuisson", "specPre": "Préchauffage",
        "guidesT": "Guides", "guidesL": "Tout ce qui se passe avant et pendant la cuisson.", "explore": "Ouvrir le guide",
        "illus": "Illustration :", "nlT": "L'infolettre Napoletana", "nlL": "Les nouvelles recettes et l'essentiel de l'actualité de la pizza, directement dans votre boîte courriel. Désabonnement en un clic.", "nlPh": "votre@courriel.ca", "nlBtn": "S'abonner", "nlLabel": "Adresse courriel", "rss": "Flux RSS", "feedT": "Napoletana : actualité de la pizza et recettes", "tickT": "Dernières nouvelles", "tickS": "Infos", "tickPause": "Mettre le défilement en pause", "tickPlay": "Reprendre le défilement",
        "sOpen": "Rechercher", "sPh": "Recette, fromage, farine, nouvelle…", "sClose": "Fermer", "sNone": "Aucun résultat pour cette recherche.", "sHint": "Tapez au moins 2 lettres.",
        "kinds": {"place": "Pizzeria", "price": "Prix", "news": "Actualité", "recipe": "Recette", "tech": "Technique", "tomato": "Tomates", "cheese": "Fromages", "flour": "Farines", "yeast": "Levures", "ingr": "Ingrédients", "bake": "Cuisson"},
        "title": "Napoletana : actualité mondiale de la pizza, recettes et techniques",
        "intro": "L'actualité de la pizza dans le monde, des recettes originales et tout ce qu'il faut savoir sur la pâte, les farines et les levures.",
        "newsL": "Les nouvelles des pizzerias, des chaînes et des compétitions, résumées et reliées à leur source.",
        "upd": "Dernière mise à jour :", "all": "Tout", "lead": "À la une", "readAt": "Lire chez", "src": "Source :", "filter": "Filtrer par sujet",
        "calcT": "Calculatrice de pâte", "calcL": "Choisissez un style, ajustez le nombre de pâtons et l'hydratation : les quantités se recalculent aussitôt.",
        "lN": "Nombre de pâtons", "lW": "Poids par pâton (g)", "lH": "Hydratation :", "lS": "Sel (%)", "lY": "Levure", "lF": "Fermentation",
        "yeastOpts": [("1", "Sèche instantanée"), ("1.25", "Sèche active"), ("3", "Fraîche")],
        "fermOpts": [("0.15", "8 h à température ambiante (environ 21 °C)"), ("0.2", "24 h au réfrigérateur"), ("0.12", "48 h au réfrigérateur"), ("0.08", "72 h au réfrigérateur")],
        "presets": ["Napolitaine", "New York", "Detroit", "Teglia romaine"],
        "calcN": "Les quantités de levure sont des points de départ : ajustez selon la température de votre cuisine et la vitesse de levée observée.",
        "recT": "Recettes originales", "recL": "Des recettes conçues pour la maison, de la pâte jusqu'à la garniture.", "see": "Voir la recette",
        "techT": "Techniques", "techL": "Les gestes et les principes qui font la différence entre une bonne pizza et une grande pizza.",
        "flT": "Les farines", "flL": "Quelle farine choisir selon le style et la durée de fermentation.",
        "yeT": "Les levures", "yeL": "Équivalences et conseils d'emploi.",
        "flH": ["Farine", "Protéines", "Force", "Usage", "Hydratation"], "yeH": ["Levure", "Équivalence", "À savoir"],
        "inT": "Les ingrédients", "inL": "Bien choisir et bien préparer ce qui va sur la pâte.",
        "abT": "À propos", "abP": "Napoletana est mis à jour automatiquement par Claude. Les actualités sont résumées dans nos propres mots, avec un lien vers l'article d'origine : consultez toujours la source pour les détails. Les recettes et les conseils sont originaux.",
        "back": "Retour en haut", "rights": "Tous droits réservés.", "thirdParty": "Les articles cités appartiennent à leurs auteurs et éditeurs respectifs.", "count": lambda n, r: f"{n} actualités, {r} recettes.",
        "ing": "Ingrédients", "steps": "Étapes", "tip": "Astuce", "home": "Accueil", "others": "Autres recettes", "suffix": "recette | Napoletana",
        "switch": "English", "nf": "Page introuvable",
    },
    "en": {
        "dir": "recipes", "locale": "en_CA",
        "menu": [("News", "/en/#news", []), ("Recipes", "/en/#recipes", []),
                 ("Ingredients", "/en/ingredients/", [("Tomatoes", "tomatoes"), ("Cheeses", "cheeses"), ("Flours", "flours"), ("Yeasts", "yeasts")]),
                 ("Baking", "/en/baking/", [("Wood-fired", "wood"), ("Electric", "electric"), ("Gas", "gas")]),
                 ("Technique", "/en/#techniques", []), ("Calculator", "/en/#calculator", []), ("Ottawa", "/en/ottawa/", [("Pizzerias", "pizzerias"), ("Price index", "/en/prices/")])],
        "ingPath": "/en/ingredients/", "bakePath": "/en/baking/", "pricePath": "/en/prices/", "ottPath": "/en/ottawa/",
        "otT": "Pizza in Ottawa", "otShort": "Ottawa pizzerias", "otL": "Where to find great pizza in Ottawa and the region: our picks, style by style.",
        "otSite": "Official site", "otPrice": "Basic pizza:", "otIdx": "see the index", "otUpd": "Selection reviewed",
        "homeOtT": "Ottawa", "homeOtL": "Pizza close to home: this week's prices and our favourite spots.",
        "homeIdx": "Median price of a basic pizza this week", "homeIdxN": lambda n: f"Based on {n} pizzerias in Ottawa and the region.",
        "homeGuide": "Our pick of pizzerias, from wood-fired Neapolitan to Detroit-style.", "homeGuideBtn": "See the pizzerias",
        "prT": "Napoletana Pizza Price Index", "prShort": "Pizza prices in Ottawa",
        "prL": "How much does a basic pizza cost in Ottawa and the region? The listed price of the Margherita or cheese pizza, checked every week on pizzerias' online menus.",
        "prMed": "Median price", "prMin": "Cheapest", "prMax": "Most expensive", "prN": "Pizzerias tracked",
        "prRank": "Ranking", "prRankL": "From the lowest listed price to the highest. The 12-inch equivalent brings each price to the same surface area when the diameter is known.",
        "prH": ["Pizzeria", "Area", "Pizza", "Format", "Price", "12-in equiv.", "Checked"],
        "prFmt": {"round": "Round", "pan": "Pan", "halfmeter": "Half metre"}, "prNoSize": "size not listed",
        "prOld": "needs rechecking", "prHist": "Median price over time", "prHistOne": "First survey: the chart will take shape from the second week.",
        "prMethT": "Method",
        "prMeth": ["We take each pizzeria's basic pizza (Margherita or cheese) in the smallest whole size on offer.", "Prices come from the pizzeria's online menu or its own ordering page, never from delivery apps, which often charge more.", "Prices are before tax and tip. Promotions and happy-hour discounts are not counted.", "The ~ sign means the diameter comes from a source other than the menu, so the 12-inch equivalent is approximate.", "Every Wednesday, prices are rechecked on the menus and the check date is updated. A price not rechecked in over a month is flagged."],
        "prWarn": "Prices taken from online menus: check with the pizzeria before ordering.", "prSrc": "See the menu",
        "prTeaser": "The median price of a basic pizza in Ottawa and the pizzeria ranking, updated weekly.", "prOpen": "See the index", "otherId": "other", "otherT": "Oil, basil and more",
        "ingPageT": "Ingredients", "ingPageL": "Tomatoes, cheeses, flours and yeasts: how to choose them and how to prepare them.",
        "bakePageT": "Baking", "bakePageL": "Wood-fired, electric or gas: temperatures, baking times and technique for each kind of oven.",
        "tomT": "Tomatoes", "cheT": "Cheeses", "keep": "Key points",
        "specTemp": "Temperature", "specTime": "Bake time", "specPre": "Preheat",
        "guidesT": "Guides", "guidesL": "Everything that happens before and during the bake.", "explore": "Open the guide",
        "illus": "Illustration:", "nlT": "The Napoletana newsletter", "nlL": "New recipes and the best of pizza news, straight to your inbox. Unsubscribe in one click.", "nlPh": "you@email.ca", "nlBtn": "Subscribe", "nlLabel": "Email address", "rss": "RSS feed", "feedT": "Napoletana: pizza news and recipes", "tickT": "Latest news", "tickS": "News", "tickPause": "Pause the ticker", "tickPlay": "Resume the ticker",
        "sOpen": "Search", "sPh": "Recipe, cheese, flour, news…", "sClose": "Close", "sNone": "No results for this search.", "sHint": "Type at least 2 letters.",
        "kinds": {"place": "Pizzeria", "price": "Prices", "news": "News", "recipe": "Recipe", "tech": "Technique", "tomato": "Tomatoes", "cheese": "Cheeses", "flour": "Flours", "yeast": "Yeasts", "ingr": "Ingredients", "bake": "Baking"},
        "title": "Napoletana: world pizza news, recipes and technique",
        "intro": "Pizza news from around the world, original recipes, and everything you need to know about dough, flour and yeast.",
        "newsL": "News from pizzerias, chains and competitions, summarized and linked to the original source.",
        "upd": "Last updated:", "all": "All", "lead": "Top story", "readAt": "Read at", "src": "Source:", "filter": "Filter by topic",
        "calcT": "Dough calculator", "calcL": "Pick a style, then adjust the number of dough balls and the hydration: quantities update instantly.",
        "lN": "Number of dough balls", "lW": "Weight per ball (g)", "lH": "Hydration:", "lS": "Salt (%)", "lY": "Yeast", "lF": "Fermentation",
        "yeastOpts": [("1", "Instant dry"), ("1.25", "Active dry"), ("3", "Fresh")],
        "fermOpts": [("0.15", "8 h at room temperature (about 21 °C)"), ("0.2", "24 h in the fridge"), ("0.12", "48 h in the fridge"), ("0.08", "72 h in the fridge")],
        "presets": ["Neapolitan", "New York", "Detroit", "Roman teglia"],
        "calcN": "Yeast amounts are a starting point: adjust to your kitchen temperature and how fast the dough rises.",
        "recT": "Original recipes", "recL": "Recipes designed for the home kitchen, from the dough to the toppings.", "see": "See the recipe",
        "techT": "Technique", "techL": "The skills and principles that separate a good pizza from a great one.",
        "flT": "Flours", "flL": "Which flour to choose for each style and fermentation time.",
        "yeT": "Yeasts", "yeL": "Conversions and how to use each one.",
        "flH": ["Flour", "Protein", "Strength", "Best for", "Hydration"], "yeH": ["Yeast", "Equivalent", "Good to know"],
        "inT": "Ingredients", "inL": "Choosing and preparing what goes on the dough.",
        "abT": "About", "abP": "Napoletana is updated automatically by Claude. News items are summarized in our own words and link to the original article: always check the source for details. Recipes and tips are original.",
        "back": "Back to top", "rights": "All rights reserved.", "thirdParty": "Articles cited belong to their respective authors and publishers.", "count": lambda n, r: f"{n} news items, {r} recipes.",
        "ing": "Ingredients", "steps": "Method", "tip": "Tip", "home": "Home", "others": "More recipes", "suffix": "recipe | Napoletana",
        "switch": "Français", "nf": "Page not found",
    },
}
MONTHS = {
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
}


def e(v):
    return html.escape("" if v is None else str(v), quote=True)


def url_ok(u):
    return e(u) if str(u).startswith("https://") else "#"


def fdate(d, lang):
    try:
        x = datetime.date.fromisoformat(str(d))
    except ValueError:
        return e(d)
    m = MONTHS[lang][x.month - 1]
    return f"{x.day} {m} {x.year}" if lang == "fr" else f"{m} {x.day}, {x.year}"


def clip(s, n=158):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def home_path(lang):
    return f"/{lang}/"


def recipe_path(lang, r):
    return f"/{lang}/{T[lang]['dir']}/{r['slug']}/"


def write(path, text):
    full = os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page(lang, title, desc, path, alt_path, body, ld=None, image=None):
    other = "en" if lang == "fr" else "fr"
    alts = {lang: path, other: alt_path}
    t = T[lang]
    nav_links = ""
    for label, href, subs in t["menu"]:
        if subs:
            items = "".join(f'<a href="{a if a.startswith("/") else href + "#" + a}">{e(l)}</a>' for l, a in subs)
            nav_links += f'<div class="dd"><a href="{href}" aria-haspopup="true">{e(label)}</a><div class="sub">{items}</div></div>'
        else:
            nav_links += f'<a href="{href}">{e(label)}</a>'

    switch = (f'<div class="lang" role="group" aria-label="Langue / Language">'
              + "".join(f'<span lang="{x}" aria-current="true">{x.upper()}</span>' if x == lang else f'<a href="{alts[x]}" lang="{x}" hreflang="{x}" data-setlang="{x}">{x.upper()}</a>' for x in LANGS)
              + "</div>")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="fr" href="{SITE}{alts['fr']}">
<link rel="alternate" hreflang="en" href="{SITE}{alts['en']}">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Napoletana">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:locale:alternate" content="{T[other]['locale']}">
{f'<meta property="og:image" content="{SITE}{image}">' if image else ''}
{FONTS}
<link rel="stylesheet" href="/assets/site.css?v={asset_v('site.css')}">
<link rel="alternate" type="application/rss+xml" title="{e(t['feedT'])}" href="/{lang}/feed.xml">
{ld or ''}{analytics()}
</head>
<body>
<nav><div class="wrap">
  <a class="logo brand" href="{home_path(lang)}">Napoletana<span class="tld">.ca</span></a>
  <div class="links">{nav_links}</div>
  <button type="button" class="sbtn" id="sbtn" aria-label="{e(t['sOpen'])}" aria-expanded="false" aria-controls="spanel"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button>
  {switch}
</div>
<div class="spanel" id="spanel" hidden data-index="/search.{lang}.json?v={SEARCH_V.get(lang, '')}" data-none="{e(t['sNone'])}" data-hint="{e(t['sHint'])}">
  <div class="wrap"><div class="sform"><label class="sr" for="sq">{e(t['sOpen'])}</label><input id="sq" type="search" autocomplete="off" placeholder="{e(t['sPh'])}"><button type="button" class="sclose" id="sclose">{e(t['sClose'])}</button></div>
  <p class="shint" id="shint" aria-live="polite"></p><ol class="sres" id="sres"></ol></div>
</div></nav>
{body}
{newsletter(lang)}
<footer class="band"><div class="wrap">
  <div><h2>{e(t['abT'])}</h2><p>{e(t['abP'])}</p></div>
  <div><p>{FOOT[lang]}</p><p><a href="#top">{e(t['back'])}</a> · <a href="/{lang}/feed.xml">{e(t['rss'])}</a></p></div>
</div>
<div class="wrap legal"><p>© {YEAR} Napoletana.ca. {e(t['rights'])} {e(t['thirdParty'])}</p></div>
</footer>
<script src="/assets/site.js?v={asset_v('site.js')}" defer></script>
</body>
</html>
"""


def home(lang, d, alt_d):
    t = T[lang]
    news = sorted(d.get("news", []), key=lambda n: str(n.get("date", "")), reverse=True)
    lead = ""
    if news:
        L = news[0]
        lead = (f'<div class="lead"><div class="k">{e(t["lead"])} · {fdate(L["date"], lang)}</div><h3>{e(L["title"])}</h3>'
                f'<p>{e(L["summary"])}</p><a class="src" href="{url_ok(L["url"])}" rel="noopener" target="_blank">{e(t["readAt"])} {e(L["source"])}</a></div>')
    tags = []
    for n in news:
        if n.get("tag") and n["tag"] not in tags:
            tags.append(n["tag"])
    chips = f'<button type="button" class="chip" data-t="*" aria-pressed="true">{e(t["all"])}</button>' + "".join(
        f'<button type="button" class="chip" data-t="{e(x)}" aria-pressed="false">{e(x)}</button>' for x in tags)
    items = "".join(
        f'<article class="item" data-tag="{e(n.get("tag"))}"><div class="top"><span class="tag">{e(n.get("tag"))}</span><time datetime="{e(n["date"])}">{fdate(n["date"], lang)}</time></div>'
        f'<h3>{e(n["title"])}</h3><p>{e(n["summary"])}</p><a class="src" href="{url_ok(n["url"])}" rel="noopener" target="_blank">{e(t["src"])} {e(n["source"])}</a></article>'
        for n in news)
    recipes = "".join(
        f'<article class="rec"><a class="rimg" href="{recipe_path(lang, r)}" tabindex="-1" aria-hidden="true"><img src="/assets/recipes/{e(r["id"])}.svg" alt="" width="1200" height="900" loading="lazy"></a>'
        f'<div class="style">{e(r["style"])}</div><h3><a href="{recipe_path(lang, r)}">{e(r["title"])}</a></h3>'
        f'<div class="facts"><span>{e(r["time"])}</span><span>{e(r["yield"])}</span></div><p>{e(r["intro"])}</p>'
        f'<a class="more" href="{recipe_path(lang, r)}">{e(t["see"])}</a></article>'
        for r in d.get("recipes", []))
    tech = "".join(
        f'<article><h3>{e(x["title"])}</h3><p>{e(x["body"])}</p><ul>{"".join(f"<li>{e(p)}</li>" for p in x.get("points", []))}</ul></article>'
        for x in d.get("techniques", []))
    th = lambda hs: "".join(f"<th>{e(h)}</th>" for h in hs)
    flours = "".join("<tr>" + "".join(f'<td data-l="{e(t["flH"][i])}">{e(v)}</td>' for i, v in enumerate([f["type"], f["protein"], f["w"], f["use"], f["hyd"]])) + "</tr>" for f in d.get("flours", []))
    yeasts = "".join("<tr>" + "".join(f'<td data-l="{e(t["yeH"][i])}">{e(v)}</td>' for i, v in enumerate([y["type"], y["ratio"], y["note"]])) + "</tr>" for y in d.get("yeasts", []))
    guides = ""
    for label, href, subs in t["menu"]:
        if subs and href in (t["ingPath"], t["bakePath"]):
            lead_txt = t["ingPageL"] if href == t["ingPath"] else t["bakePageL"]
            guides += (f'<article class="guide"><h3><a href="{href}">{e(label)}</a></h3><p>{e(lead_txt)}</p>'
                       f'<div class="chips">' + "".join(f'<a class="chip" href="{href}#{a}">{e(l)}</a>' for l, a in subs) + '</div></article>')
    presets = "".join(f'<button type="button" class="chip" data-p="{i}">{e(p)}</button>' for i, p in enumerate(t["presets"]))
    opt = lambda o: "".join(f'<option value="{v}">{e(l)}</option>' for v, l in o)
    upd = fdate(d["meta"]["updated"], lang) if d.get("meta", {}).get("updated") else ""
    tick_items = "".join(
        f'<li><a href="{url_ok(n["url"])}" target="_blank" rel="noopener"><span class="ttag">{e(n.get("tag"))}</span>{e(n["title"])}</a></li>'
        for n in news[:10])
    ticker = (f'<div class="ticker" role="region" aria-label="{e(t["tickT"])}"><span class="tlabel"><span class="tlong">{e(t["tickT"])}</span><span class="tshort" aria-hidden="true">{e(t["tickS"])}</span></span>'
              f'<div class="tview"><ul class="ttrack">{tick_items}</ul><ul class="ttrack" aria-hidden="true">{tick_items.replace("<a ", "<a tabindex=\"-1\" ")}</ul></div>'
              f'<button type="button" class="tbtn" id="tbtn" aria-pressed="false" data-pause="{e(t["tickPause"])}" data-play="{e(t["tickPlay"])}" aria-label="{e(t["tickPause"])}"><span aria-hidden="true">❚❚</span></button></div>')
    body = ticker + f"""<header class="hero band home" id="top"><div class="wrap">
  <div class="htext">
    <h1 class="brand">Napoletana</h1>
    <p class="intro">{e(t['intro'])}</p>
    <div class="leadbox">{lead}</div>
  </div>
  <div class="pie scene" aria-hidden="true"><svg id="scene" viewBox="0 0 600 560" preserveAspectRatio="xMidYMax slice"></svg></div>
</div></header>
<main>
<section class="band" id="news"><div class="wrap">
  <h2>{e(t['menu'][0][0])}</h2>
  <p class="lede">{e(t['newsL'])} {e(t['upd'])} {upd}.</p>
  <div class="chips" id="chips" role="group" aria-label="{e(t['filter'])}">{chips}</div>
  <div class="news" id="newsList">{items}</div>
</div></section>
{home_ottawa(lang)}
<section class="band calc" id="recipes"><div class="wrap">
  <h2>{e(t['recT'])}</h2>
  <p class="lede">{e(t['recL'])}</p>
  <div class="recipes">{recipes}</div>
</div></section>
<section class="band" id="guides"><div class="wrap">
  <h2>{e(t['guidesT'])}</h2>
  <p class="lede">{e(t['guidesL'])}</p>
  <div class="guides">{guides}</div>
</div></section>
<section class="band calc" id="techniques"><div class="wrap">
  <h2>{e(t['techT'])}</h2>
  <p class="lede">{e(t['techL'])}</p>
  <div class="tech">{tech}</div>
</div></section>
<section class="band calc plain" id="calculator"><div class="wrap">
  <h2>{e(t['calcT'])}</h2>
  <p class="lede">{e(t['calcL'])}</p>
  <div class="grid">
    <div class="form">
      <div class="presets" id="presets">{presets}</div>
      <label><span>{e(t['lN'])}</span><input id="n" type="number" min="1" max="60" step="1" value="6" inputmode="numeric"></label>
      <label><span>{e(t['lW'])}</span><input id="w" type="number" min="100" max="2000" step="10" value="270" inputmode="numeric"></label>
      <label class="full"><span>{e(t['lH'])} <span id="hv">65 %</span></span><input id="h" type="range" min="55" max="85" step="1" value="65"></label>
      <label><span>{e(t['lS'])}</span><input id="s" type="number" min="1.5" max="3.5" step="0.1" value="2.8" inputmode="decimal"></label>
      <label><span>{e(t['lY'])}</span><select id="y">{opt(t['yeastOpts'])}</select></label>
      <label class="full"><span>{e(t['lF'])}</span><select id="f">{opt(t['fermOpts']).replace('value="0.12"', 'value="0.12" selected')}</select></label>
    </div>
    <div class="out" aria-live="polite"><div class="total" id="total"></div><div class="rows" id="rows"></div><small>{e(t['calcN'])}</small></div>
  </div>
</div></section>
</main>"""
    ld = jsonld({"@context": "https://schema.org", "@type": "WebSite", "name": "Napoletana", "url": f"{SITE}{home_path(lang)}", "inLanguage": lang, "description": t["intro"]})
    return page(lang, t["title"], t["intro"], home_path(lang), home_path("en" if lang == "fr" else "fr"), body, ld)


def recipe(lang, r, d, alt_r):
    t = T[lang]
    others = [x for x in d.get("recipes", []) if x["id"] != r["id"]][:6]
    ing = "".join(f"<li>{e(i)}</li>" for i in r.get("ingredients", []))
    steps = "".join(f"<li>{e(s)}</li>" for s in r.get("steps", []))
    tip = f'<div class="tip" style="margin-top:22px"><b>{e(t["tip"])}{":" if lang == "en" else " :"}</b> {e(r["tip"])}</div>' if r.get("tip") else ""
    more = "".join(f'<a href="{recipe_path(lang, x)}"><span>{e(x["style"])}</span>{e(x["title"])}</a>' for x in others)
    body = f"""<header class="hero band small" id="top"><div class="wrap">
  <div class="htext">
    <p class="crumb"><a href="{home_path(lang)}">{e(t['home'])}</a> › <a href="{home_path(lang)}#recipes">{e(t['menu'][1][0])}</a></p>
    <h1>{e(r['title'])}</h1>
    <div class="facts"><span>{e(r['style'])}</span><span>{e(r['time'])}</span><span>{e(r['yield'])}</span></div>
    <p class="intro">{e(r['intro'])}</p>
  </div>
  <figure class="rhero"><img src="/assets/recipes/{e(r['id'])}.svg" alt="{e(t['illus'])} {e(r['title'])}" width="1200" height="900"></figure>
</div></header>
<main>
<section class="band"><div class="wrap rgrid">
  <div class="side"><h2>{e(t['ing'])}</h2><ul>{ing}</ul></div>
  <div><h2>{e(t['steps'])}</h2><ol>{steps}</ol>{tip}</div>
</div></section>
<section class="band calc"><div class="wrap">
  <h2>{e(t['others'])}</h2>
  <div class="others" style="margin-top:18px">{more}</div>
</div></section>
</main>"""
    ld = jsonld({
        "@context": "https://schema.org", "@type": "Recipe", "name": r["title"], "description": r["intro"],
        "inLanguage": lang, "recipeCategory": r.get("style"), "recipeCuisine": "Italian",
        "recipeYield": r.get("yield"), "datePublished": r.get("date"),
        "author": {"@type": "Organization", "name": "Napoletana", "url": SITE},
        "recipeIngredient": r.get("ingredients", []),
        "recipeInstructions": [{"@type": "HowToStep", "text": s} for s in r.get("steps", [])],
        "url": f"{SITE}{recipe_path(lang, r)}",
        "image": [f"{SITE}{RIMG.get(r['id'], '')}"],
    })
    title = f"{r['title']} | Napoletana"
    return page(lang, title, clip(r["intro"]), recipe_path(lang, r), recipe_path("en" if lang == "fr" else "fr", alt_r), body, ld, RIMG.get(r["id"]))


SEARCH_V = {}
YEAR = datetime.date.today().year


def search_index(lang, d):
    t = T[lang]
    k = t["kinds"]
    out = []
    add = lambda kind, title, text, url, ext=False: out.append({"k": k[kind], "t": str(title), "x": " ".join(str(text).split()), "u": url, "e": ext})
    for n in sorted(d.get("news", []), key=lambda n: str(n.get("date", "")), reverse=True):
        add("news", n["title"], f'{n.get("summary", "")} {n.get("source", "")} {n.get("tag", "")} {fdate(n.get("date"), lang)}', n["url"] if str(n.get("url", "")).startswith("https://") else home_path(lang) + "#news", True)
    for r in d.get("recipes", []):
        add("recipe", r["title"], f'{r.get("style", "")} {r.get("intro", "")} {" ".join(r.get("ingredients", []))} {r.get("tip", "")}', recipe_path(lang, r))
    for x in d.get("techniques", []):
        add("tech", x["title"], f'{x.get("body", "")} {" ".join(x.get("points", []))}', home_path(lang) + "#techniques")
    subs = [a for _, a in next(m[2] for m in t["menu"] if m[1] == t["ingPath"])]
    for kind, key, anchor in (("tomato", "tomatoes", subs[0]), ("cheese", "cheeses", subs[1])):
        for i in d.get(key, {}).get("items", []):
            add(kind, i["name"], i["tip"], f'{t["ingPath"]}#{anchor}')
    for f in d.get("flours", []):
        add("flour", f["type"], f'{f.get("protein", "")} {f.get("use", "")} {f.get("hyd", "")}', f'{t["ingPath"]}#{subs[2]}')
    for y in d.get("yeasts", []):
        add("yeast", y["type"], y.get("note", ""), f'{t["ingPath"]}#{subs[3]}')
    for i in d.get("ingredients", []):
        add("ingr", i["name"], i["tip"], f'{t["ingPath"]}#{t["otherId"]}')
    for p in OTTAWA.get("places", []):
        add("place", p["name"], f'{p["area"][lang]} {p["blurb"][lang]} {p.get("address", {}).get(lang, "")}', f'{t["ottPath"]}#{p["id"]}')
    if PRICES.get("places"):
        add("price", t["prT"], t["prL"] + " " + " ".join(p["name"] for p in PRICES["places"]), t["pricePath"])
    for b in d.get("baking", []):
        add("bake", b["title"], f'{b.get("intro", "")} {b.get("temp", "")} {" ".join(b.get("points", []))} {b.get("tip", "")}', f'{t["bakePath"]}#{b["id"]}')
    return out


def analytics():
    code = str(CONFIG.get("goatcounter_code", "")).strip()
    if not code or not code.replace("-", "").isalnum():
        return ""
    return f'<script data-goatcounter="https://{code}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'


def newsletter(lang):
    user = str(CONFIG.get("buttondown_username", "")).strip()
    if not user or not user.replace("-", "").replace("_", "").isalnum():
        return ""
    t = T[lang]
    return f"""<section class="band newsletter" id="newsletter"><div class="wrap">
  <div><h2>{e(t['nlT'])}</h2><p>{e(t['nlL'])}</p></div>
  <form class="nlform" action="https://buttondown.com/api/emails/embed-subscribe/{e(user)}" method="post" target="_blank">
    <label class="sr" for="nl-email">{e(t['nlLabel'])}</label>
    <input id="nl-email" type="email" name="email" required autocomplete="email" placeholder="{e(t['nlPh'])}">
    <input type="hidden" name="embed" value="1"><input type="hidden" name="tag" value="{lang}">
    <button type="submit">{e(t['nlBtn'])}</button>
  </form>
</div></section>"""


def rss(lang, d):
    t = T[lang]
    items = []
    for r in d.get("recipes", []):
        items.append((str(r.get("date", "")), r["title"], f"{SITE}{recipe_path(lang, r)}", r.get("intro", ""), t["recT"]))
    for n in d.get("news", []):
        items.append((str(n.get("date", "")), n["title"], n["url"] if str(n.get("url", "")).startswith("https://") else f"{SITE}{home_path(lang)}#news", f'{n.get("summary", "")} ({n.get("source", "")})', n.get("tag", "")))
    items.sort(key=lambda x: x[0], reverse=True)

    def rfc(dt):
        try:
            x = datetime.date.fromisoformat(dt)
        except ValueError:
            x = datetime.date.today()
        return datetime.datetime(x.year, x.month, x.day, 9, 0, tzinfo=datetime.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    xml = "".join(f"<item><title>{e(ti)}</title><link>{e(li)}</link><guid isPermaLink=\"false\">{e(dt)}-{e(li)}</guid><pubDate>{rfc(dt)}</pubDate><category>{e(cat)}</category><description>{e(de)}</description></item>" for dt, ti, li, de, cat in items[:40])
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>{e(t["feedT"])}</title>'
            f'<link>{SITE}{home_path(lang)}</link><description>{e(t["intro"])}</description><language>{"fr-ca" if lang == "fr" else "en-ca"}</language>'
            f'<atom:link href="{SITE}/{lang}/feed.xml" rel="self" type="application/rss+xml"/>{xml}</channel></rss>\n')


def recipe_images(data):
    """Écrit assets/recipes/<id>.svg (et .png si cairosvg est disponible). Renvoie {id: chemin de l'image pour Google}."""
    out_dir = os.path.join(ROOT, "assets", "recipes")
    os.makedirs(out_dir, exist_ok=True)
    try:
        import cairosvg
    except ImportError:
        cairosvg = None
    best = {}
    for r in data["fr"]["recipes"]:
        rid = r["id"]
        svg = illus.recipe_art(r.get("art"), rid)
        svg_path, png_path = os.path.join(out_dir, rid + ".svg"), os.path.join(out_dir, rid + ".png")
        old = open(svg_path, encoding="utf-8").read() if os.path.exists(svg_path) else None
        if old != svg:
            with open(svg_path, "w", encoding="utf-8") as f:
                f.write(svg)
        if cairosvg and (old != svg or not os.path.exists(png_path)):
            cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=png_path, output_width=1200, output_height=900)
        best[rid] = f"/assets/recipes/{rid}.png" if os.path.exists(png_path) else f"/assets/recipes/{rid}.svg"
    return best


RIMG = {}
CONFIG = {}


def subpage_header(lang, title, lead, chips):
    t = T[lang]
    return f"""<header class="hero band small" id="top"><div class="wrap">
  <div class="htext">
    <p class="crumb"><a href="{home_path(lang)}">{e(t['home'])}</a></p>
    <h1>{e(title)}</h1>
    <p class="intro">{e(lead)}</p>
    <div class="chips onred">{chips}</div>
  </div>
  <div class="pie" aria-hidden="true"><svg id="pizza" viewBox="0 0 600 600"></svg></div>
</div></header>"""


def card_list(items, default="basilic"):
    return '<div class="ingr icards">' + "".join(f'<div class="icard">{illus.vignette(i.get("icon"), default)}<div><b>{e(i["name"])}</b>{e(i["tip"])}</div></div>' for i in items) + "</div>"


def strip(items, label_key, default):
    return '<div class="istrip">' + "".join(f'<figure>{illus.vignette(i.get("icon"), default)}<figcaption>{e(i[label_key])}</figcaption></figure>' for i in items) + "</div>"


def keep_list(lang, points):
    if not points:
        return ""
    return f'<div class="tip keep"><b>{e(T[lang]["keep"])}</b><ul>' + "".join(f"<li>{e(p)}</li>" for p in points) + "</ul></div>"


def ingredients_page(lang, d):
    t = T[lang]
    subs = dict((a, l) for l, a in next(m[2] for m in t["menu"] if m[1] == t["ingPath"]))
    ids = list(subs)
    chips = "".join(f'<a class="chip" href="#{a}">{e(l)}</a>' for a, l in subs.items()) + f'<a class="chip" href="#{t["otherId"]}">{e(t["otherT"])}</a>'
    th = lambda hs: "".join(f"<th>{e(h)}</th>" for h in hs)
    flours = "".join("<tr>" + "".join(f'<td data-l="{e(t["flH"][i])}">{e(v)}</td>' for i, v in enumerate([f["type"], f["protein"], f["w"], f["use"], f["hyd"]])) + "</tr>" for f in d.get("flours", []))
    yeasts = "".join("<tr>" + "".join(f'<td data-l="{e(t["yeH"][i])}">{e(v)}</td>' for i, v in enumerate([y["type"], y["ratio"], y["note"]])) + "</tr>" for y in d.get("yeasts", []))
    tom, che = d.get("tomatoes", {}), d.get("cheeses", {})
    body = subpage_header(lang, t["ingPageT"], t["ingPageL"], chips) + f"""
<main>
<section class="band" id="{ids[0]}"><div class="wrap">
  <h2>{e(t['tomT'])}</h2><p class="lede">{e(tom.get('intro', ''))}</p>
  {card_list(tom.get('items', []), 'tomate-fraiche')}
  {keep_list(lang, tom.get('points', []))}
</div></section>
<section class="band calc" id="{ids[1]}"><div class="wrap">
  <h2>{e(t['cheT'])}</h2><p class="lede">{e(che.get('intro', ''))}</p>
  {card_list(che.get('items', []), 'fior-di-latte')}
  {keep_list(lang, che.get('points', []))}
</div></section>
<section class="band" id="{ids[2]}"><div class="wrap">
  <h2>{e(t['flT'])}</h2><p class="lede">{e(t['flL'])}</p>
  {strip(d.get('flours', []), 'type', 'farine-00')}
  <div class="scroll"><table class="stack"><thead><tr>{th(t['flH'])}</tr></thead><tbody>{flours}</tbody></table></div>
  <p class="note">{e(d.get('flourNote', ''))}</p>
</div></section>
<section class="band calc" id="{ids[3]}"><div class="wrap">
  <h2>{e(t['yeT'])}</h2><p class="lede">{e(t['yeL'])}</p>
  {strip(d.get('yeasts', []), 'type', 'levure-instantanee')}
  <div class="scroll"><table class="stack"><thead><tr>{th(t['yeH'])}</tr></thead><tbody>{yeasts}</tbody></table></div>
  <p class="note">{e(d.get('yeastNote', ''))}</p>
</div></section>
<section class="band" id="{t['otherId']}"><div class="wrap">
  <h2>{e(t['otherT'])}</h2>
  {card_list(d.get('ingredients', []))}
</div></section>
</main>"""
    other = "en" if lang == "fr" else "fr"
    return page(lang, f"{t['ingPageT']} | Napoletana", t["ingPageL"], t["ingPath"], T[other]["ingPath"], body)


def baking_page(lang, d):
    t = T[lang]
    bk = d.get("baking", [])
    chips = "".join(f'<a class="chip" href="#{e(b["id"])}">{e(b["title"])}</a>' for b in bk)
    secs = ""
    for i, b in enumerate(bk):
        specs = "".join(f'<div class="spec"><span>{e(k)}</span><b>{e(v)}</b></div>' for k, v in ((t["specTemp"], b.get("temp")), (t["specTime"], b.get("time")), (t["specPre"], b.get("preheat"))) if v)
        tip = f'<div class="tip" style="margin-top:18px"><b>{e(t["tip"])}{":" if lang == "en" else " :"}</b> {e(b["tip"])}</div>' if b.get("tip") else ""
        secs += f"""<section class="band{' calc' if i % 2 else ''}" id="{e(b['id'])}"><div class="wrap">
  <div class="bgrid"><div>
  <h2>{e(b['title'])}</h2><p class="lede">{e(b.get('intro', ''))}</p>
  <div class="specs">{specs}</div>
  <ul class="steps">{"".join(f"<li>{e(p)}</li>" for p in b.get('points', []))}</ul>
  {tip}
  </div><figure class="bfig">{illus.oven(b['id'])}</figure></div>
</div></section>
"""
    body = subpage_header(lang, t["bakePageT"], t["bakePageL"], chips) + f"\n<main>\n{secs}</main>"
    other = "en" if lang == "fr" else "fr"
    return page(lang, f"{t['bakePageT']} | Napoletana", t["bakePageL"], t["bakePath"], T[other]["bakePath"], body)


PRICES = {}


def money(v, lang):
    s = f"{v:,.2f}"
    return (s.replace(",", " ").replace(".", ",") + " $") if lang == "fr" else "$" + s


def price_stats(places):
    ps = sorted(p["price"] for p in places)
    n = len(ps)
    if not n:
        return None
    med = ps[n // 2] if n % 2 else (ps[n // 2 - 1] + ps[n // 2]) / 2
    return {"median": round(med, 2), "mean": round(sum(ps) / n, 2), "n": n}


def history_chart(lang, hist):
    pts = [h for h in hist if h.get("median")]
    if len(pts) < 2:
        return f'<p class="note">{e(T[lang]["prHistOne"])}</p>'
    W, H, P = 640, 220, 36
    vs = [h["median"] for h in pts]
    lo, hi = min(vs) - 1, max(vs) + 1
    x = lambda i: P + i * (W - 2 * P) / (len(pts) - 1)
    y = lambda v: H - P - (v - lo) * (H - 2 * P) / (hi - lo)
    line = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(vs))
    dots = "".join(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="4"><title>{e(fdate(h["date"], lang))} : {e(money(v, lang))}</title></circle>' for i, (h, v) in enumerate(zip(pts, vs)))
    labels = f'<text x="{P}" y="{H - 8}">{e(fdate(pts[0]["date"], lang))}</text><text x="{W - P}" y="{H - 8}" text-anchor="end">{e(fdate(pts[-1]["date"], lang))}</text>'
    return f'<figure class="pchart"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(T[lang]["prHist"])}"><polyline points="{line}"/>{dots}{labels}</svg></figure>'


def prices_page(lang, pr):
    t = T[lang]
    places = sorted(pr.get("places", []), key=lambda p: (p["price"], p["name"]))
    st = price_stats(places) or {"median": 0, "mean": 0, "n": 0}
    today = datetime.date.fromisoformat(pr.get("updated", str(datetime.date.today())))
    rows = ""
    for i, p in enumerate(places, 1):
        size = p.get("size_in")
        approx = "~" if p.get("size_src") != "menu" else ""
        fmt = t["prFmt"].get(p.get("format"), p.get("format", ""))
        fmt += f" {approx}{size} po" if size and lang == "fr" else (f" {approx}{size} in" if size else "")
        eq = e(approx + money(p["price"] * 144 / size ** 2, lang)) if size and p.get("format") == "round" else f'<span class="soft">{e(t["prNoSize"])}</span>'
        old = (today - datetime.date.fromisoformat(p["checked"])).days > 31
        chk = e(fdate(p["checked"], lang)) + (f' <span class="flag">{e(t["prOld"])}</span>' if old else "")
        cells = [f'<span class="rk">{i}</span> <a href="{url_ok(p["url"])}" rel="noopener" target="_blank">{e(p["name"])}</a>', e(p["area"][lang]), e(p["pizza"][lang]), e(fmt), f'<b>{e(money(p["price"], lang))}</b>', eq, chk]
        rows += "<tr>" + "".join(f'<td data-l="{e(t["prH"][k])}">{c}</td>' for k, c in enumerate(cells)) + "</tr>"
    th = "".join(f"<th>{e(h)}</th>" for h in t["prH"])
    tiles = ""
    if places:
        tiles = "".join(f'<div class="spec"><span>{e(k)}</span><b>{v}</b></div>' for k, v in (
            (t["prMed"], e(money(st["median"], lang))),
            (t["prMin"], f'{e(money(places[0]["price"], lang))}<small>{e(places[0]["name"])}</small>'),
            (t["prMax"], f'{e(money(places[-1]["price"], lang))}<small>{e(places[-1]["name"])}</small>'),
            (t["prN"], str(st["n"]))))
    chips = "".join(f'<a class="chip" href="#{a}">{e(l)}</a>' for a, l in (("classement" if lang == "fr" else "ranking", t["prRank"]), ("evolution" if lang == "fr" else "trend", t["prHist"]), ("methode" if lang == "fr" else "method", t["prMethT"])))
    a1, a2, a3 = ("classement", "evolution", "methode") if lang == "fr" else ("ranking", "trend", "method")
    body = subpage_header(lang, t["prT"], t["prL"], chips) + f"""
<main>
<section class="band" id="{a1}"><div class="wrap">
  <p class="upd">{e(t['upd'])} {e(fdate(pr.get('updated', ''), lang))}</p>
  <div class="specs ptiles">{tiles}</div>
  <h2>{e(t['prRank'])}</h2><p class="lede">{e(t['prRankL'])}</p>
  <div class="scroll"><table class="stack ptable"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>
  <p class="note">{e(t['prWarn'])}</p>
</div></section>
<section class="band calc" id="{a2}"><div class="wrap">
  <h2>{e(t['prHist'])}</h2>
  {history_chart(lang, pr.get('history', []))}
</div></section>
<section class="band" id="{a3}"><div class="wrap">
  <h2>{e(t['prMethT'])}</h2>
  <ul class="steps">{"".join(f"<li>{e(m)}</li>" for m in t['prMeth'])}</ul>
</div></section>
</main>"""
    other = "en" if lang == "fr" else "fr"
    ld = jsonld({"@context": "https://schema.org", "@type": "Dataset", "name": t["prT"], "description": t["prL"], "url": SITE + t["pricePath"], "dateModified": pr.get("updated"), "spatialCoverage": "Ottawa, Ontario, Canada", "creator": {"@type": "Organization", "name": "Napoletana"}})
    return page(lang, f"{t['prShort']} | Napoletana", t["prL"], t["pricePath"], T[other]["pricePath"], body, ld=ld)


OTTAWA = {}


def home_ottawa(lang):
    t = T[lang]
    places = PRICES.get("places", [])
    st = price_stats(places)
    if not st and not OTTAWA.get("places"):
        return ""
    idx = ""
    if st:
        idx = (f'<a class="otcard" href="{t["pricePath"]}"><span class="k">{e(t["homeIdx"])}</span><b class="big">{e(money(st["median"], lang))}</b>'
               f'<span>{e(t["homeIdxN"](st["n"]))}</span><span class="more">{e(t["prOpen"])}</span></a>')
    gd = ""
    if OTTAWA.get("places"):
        gd = (f'<a class="otcard" href="{t["ottPath"]}"><span class="k">{e(t["otT"])}</span><b class="big">{len(OTTAWA["places"])}</b>'
              f'<span>{e(t["homeGuide"])}</span><span class="more">{e(t["homeGuideBtn"])}</span></a>')
    return f"""<section class="band otw" id="ottawa"><div class="wrap">
  <h2>{e(t['homeOtT'])}</h2>
  <p class="lede">{e(t['homeOtL'])}</p>
  <div class="otgrid">{idx}{gd}</div>
</div></section>"""


def ottawa_page(lang, ot):
    t = T[lang]
    byprice = {p["id"]: p for p in PRICES.get("places", [])}
    styles = ot.get("styles", [])
    sid = lambda s: s["id"] if lang == "fr" else s["en_id"]
    chips = "".join(f'<a class="chip" href="#{e(sid(s))}">{e(s["name"][lang])}</a>' for s in styles) + f'<a class="chip" href="{t["pricePath"]}">{e(t["prT"])}</a>'
    secs = ""
    items_ld = []
    for i, s in enumerate(styles):
        cards = ""
        for p in [p for p in ot.get("places", []) if p["style"] == s["id"]]:
            pr = byprice.get(p.get("price_id"))
            price = (f'<p class="otp">{e(t["otPrice"])} <b>{e(money(pr["price"], lang))}</b> · <a href="{t["pricePath"]}">{e(t["otIdx"])}</a></p>' if pr else "")
            link = f'<a class="src" href="{url_ok(p["url"])}" rel="noopener" target="_blank">{e(t["otSite"])}</a>' if str(p.get("url", "")).startswith("https://") else ""
            cards += (f'<article class="otplace" id="{e(p["id"])}"><h3>{e(p["name"])}</h3><div class="top"><span class="tag">{e(p["area"][lang])}</span></div>'
                      f'<p>{e(p["blurb"][lang])}</p><p class="addr">{e(p.get("address", {}).get(lang, ""))}</p>{price}{link}</article>')
            items_ld.append({"@type": "ListItem", "position": len(items_ld) + 1, "item": {"@type": "Restaurant", "name": p["name"], "servesCuisine": "Pizza", "address": {"@type": "PostalAddress", "streetAddress": p.get("address", {}).get("en", ""), "addressLocality": "Chelsea" if "Chelsea" in p["area"]["en"] else ("Stittsville" if "Stittsville" in p["area"]["en"] else "Ottawa"), "addressRegion": "QC" if "Chelsea" in p["area"]["en"] else "ON", "addressCountry": "CA"}, **({"url": p["url"]} if str(p.get("url", "")).startswith("https://") else {})}})
        secs += f"""<section class="band{' calc' if i % 2 else ''}" id="{e(sid(s))}"><div class="wrap">
  {f'<p class="upd">{e(t["otUpd"])} {e(fdate(ot.get("updated", ""), lang))}</p>' if i == 0 else ''}<h2>{e(s['name'][lang])}</h2><p class="lede">{e(s['lead'][lang])}</p>
  <div class="otlist">{cards}</div>
</div></section>
"""
    head = subpage_header(lang, t["otT"], ot.get("intro", {}).get(lang, t["otL"]), chips)
    body = head + f'\n<main id="pizzerias">\n{secs}</main>'
    other = "en" if lang == "fr" else "fr"
    ld = jsonld({"@context": "https://schema.org", "@type": "ItemList", "name": t["otT"], "itemListElement": items_ld})
    return page(lang, f"{t['otT']} | Napoletana", t["otL"], t["ottPath"], T[other]["ottPath"], body, ld=ld)


def check(data):
    fr, en = data["fr"], data["en"]
    problems = []
    for key in ("news", "recipes", "techniques", "flours", "yeasts", "ingredients"):
        if len(fr.get(key, [])) != len(en.get(key, [])):
            problems.append(f"nombre différent de « {key} » : fr={len(fr.get(key, []))} en={len(en.get(key, []))}")
    for key in ("tomatoes", "cheeses"):
        if len(fr.get(key, {}).get("items", [])) != len(en.get(key, {}).get("items", [])):
            problems.append(f"nombre différent d'éléments dans « {key} »")
    if len(fr.get("baking", [])) != 3 or len(en.get("baking", [])) != 3:
        problems.append("« baking » doit contenir exactement 3 modes de cuisson (bois, électrique, gaz) dans chaque langue")
    if sorted((n["date"], n["url"]) for n in fr["news"]) != sorted((n["date"], n["url"]) for n in en["news"]):
        problems.append("les nouvelles FR et EN n'ont pas les mêmes dates et URL")
    if [r["id"] for r in fr["recipes"]] != [r["id"] for r in en["recipes"]]:
        problems.append("les recettes FR et EN n'ont pas les mêmes id dans le même ordre")
    for lang in LANGS:
        slugs = [r.get("slug") for r in data[lang]["recipes"]]
        if None in slugs or len(set(slugs)) != len(slugs):
            problems.append(f"slugs de recettes manquants ou en double ({lang})")
    return problems


def main():
    data = {l: json.load(open(os.path.join(ROOT, f"content.{l}.json"), encoding="utf-8")) for l in LANGS}
    problems = check(data)
    if problems:
        print("Contenu incohérent, rien n'a été généré :\n- " + "\n- ".join(problems))
        sys.exit(1)

    for l in LANGS:
        shutil.rmtree(os.path.join(ROOT, l), ignore_errors=True)

    global FOOT
    FOOT = {}
    for l in LANGS:
        d = data[l]
        upd = fdate(d["meta"]["updated"], l)
        FOOT[l] = f"{e(T[l]['upd'])} {upd}. {e(T[l]['count'](len(d['news']), len(d['recipes'])))}"

    cfg_path = os.path.join(ROOT, "config.json")
    if os.path.exists(cfg_path):
        CONFIG.update(json.load(open(cfg_path, encoding="utf-8")))
    RIMG.update(recipe_images(data))
    ot_path = os.path.join(ROOT, "ottawa.json")
    if os.path.exists(ot_path):
        OTTAWA.update(json.load(open(ot_path, encoding="utf-8")))
    pr_path = os.path.join(ROOT, "prices.json")
    if os.path.exists(pr_path):
        PRICES.update(json.load(open(pr_path, encoding="utf-8")))
        st = price_stats(PRICES.get("places", []))
        hist = PRICES.setdefault("history", [])
        if st:
            point = {"date": PRICES["updated"], **st}
            if hist and hist[-1]["date"] == PRICES["updated"]:
                hist[-1] = point
            else:
                hist.append(point)
            hist.sort(key=lambda h: h["date"])
            with open(pr_path, "w", encoding="utf-8") as f:
                json.dump(PRICES, f, ensure_ascii=False, indent=2)
                f.write("\n")

    for l in LANGS:
        txt = json.dumps(search_index(l, data[l]), ensure_ascii=False, separators=(",", ":"))
        SEARCH_V[l] = hashlib.sha1(txt.encode("utf-8")).hexdigest()[:8]
        write(f"/search.{l}.json", txt)

    for l in LANGS:
        other = "en" if l == "fr" else "fr"
        write(home_path(l), home(l, data[l], data[other]))
        write(T[l]["ingPath"], ingredients_page(l, data[l]))
        write(f"/{l}/feed.xml", rss(l, data[l]))
        write(T[l]["bakePath"], baking_page(l, data[l]))
        write(T[l]["pricePath"], prices_page(l, PRICES))
        if OTTAWA.get("places"):
            write(T[l]["ottPath"], ottawa_page(l, OTTAWA))
        alt = {r["id"]: r for r in data[other]["recipes"]}
        for r in data[l]["recipes"]:
            write(recipe_path(l, r), recipe(l, r, data[l], alt[r["id"]]))

    # Page racine : choix de la langue (redirection selon le dernier choix ou la langue du navigateur)
    write("/index.html", f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Napoletana</title>
<meta name="description" content="{e(T['fr']['intro'])} / {e(T['en']['intro'])}">
<link rel="canonical" href="{SITE}/">
<link rel="alternate" hreflang="fr" href="{SITE}/fr/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<script>try{{var l=localStorage.getItem('np-lang')||((navigator.language||'fr').toLowerCase().indexOf('en')===0?'en':'fr');location.replace('/'+(l==='en'?'en':'fr')+'/'+location.hash)}}catch(e){{location.replace('/fr/')}}</script>
{FONTS}
<link rel="stylesheet" href="/assets/site.css?v={asset_v('site.css')}">
</head>
<body>
<main class="choose">
  <h1 class="brand">Napoletana</h1>
  <p>{e(T['fr']['intro'])}<br><span lang="en">{e(T['en']['intro'])}</span></p>
  <nav><a href="/fr/" hreflang="fr">Français</a><a href="/en/" hreflang="en" lang="en">English</a></nav>
</main>
</body>
</html>
""")

    write("/404.html", f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 | Napoletana</title>
<meta name="robots" content="noindex">
{FONTS}
<link rel="stylesheet" href="/assets/site.css?v={asset_v('site.css')}">
</head>
<body>
<main class="choose">
  <h1>404</h1>
  <p>{T['fr']['nf']} · <span lang="en">{T['en']['nf']}</span></p>
  <nav><a href="/fr/">Napoletana en français</a><a href="/en/" lang="en">Napoletana in English</a></nav>
</main>
</body>
</html>
""")

    # Sitemap avec les versions linguistiques
    urls = []
    lastmod = max(data["fr"]["meta"]["updated"], data["en"]["meta"]["updated"])
    pairs = [(home_path("fr"), home_path("en"), lastmod), (T["fr"]["ingPath"], T["en"]["ingPath"], lastmod), (T["fr"]["bakePath"], T["en"]["bakePath"], lastmod), (T["fr"]["pricePath"], T["en"]["pricePath"], PRICES.get("updated", lastmod))]
    if OTTAWA.get("places"):
        pairs.append((T["fr"]["ottPath"], T["en"]["ottPath"], OTTAWA.get("updated", lastmod)))
    en_by_id = {r["id"]: r for r in data["en"]["recipes"]}
    for r in data["fr"]["recipes"]:
        pairs.append((recipe_path("fr", r), recipe_path("en", en_by_id[r["id"]]), r.get("date", lastmod)))
    for fr_p, en_p, mod in pairs:
        links = f'<xhtml:link rel="alternate" hreflang="fr" href="{SITE}{fr_p}"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}{en_p}"/>'
        for p in (fr_p, en_p):
            urls.append(f"<url><loc>{SITE}{p}</loc><lastmod>{mod}</lastmod>{links}</url>")
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

    n = 10 + len(data["fr"]["recipes"]) + len(data["en"]["recipes"])
    print(f"OK : {n} pages générées, plus index.html, 404.html, sitemap.xml et robots.txt.")


if __name__ == "__main__":
    main()
