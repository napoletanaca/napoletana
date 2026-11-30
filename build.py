#!/usr/bin/env python3
"""Génère le site statique Napoletana à partir de content.fr.json et content.en.json.

Sortie : index.html (choix de langue), fr/, en/, une page par recette,
sitemap.xml, robots.txt et 404.html. À relancer après chaque modification
du contenu :  python3 build.py
"""
import datetime
import html
import json
import os
import shutil
import sys

SITE = "https://napoletana.ca"
ROOT = os.path.dirname(os.path.abspath(__file__))
LANGS = ("fr", "en")
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Bodoni+Moda:opsz,wght@6..96,700&family=Figtree:wght@400;600;700&display=swap" rel="stylesheet">'

T = {
    "fr": {
        "dir": "recettes", "locale": "fr_CA",
        "nav": [("news", "Actualités"), ("calculator", "Calculatrice"), ("recipes", "Recettes"), ("techniques", "Techniques"), ("flours", "Farines"), ("yeasts", "Levures"), ("ingredients", "Ingrédients")],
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
        "back": "Retour en haut", "count": lambda n, r: f"{n} actualités, {r} recettes.",
        "ing": "Ingrédients", "steps": "Étapes", "tip": "Astuce", "home": "Accueil", "others": "Autres recettes", "suffix": "recette | Napoletana",
        "switch": "English", "nf": "Page introuvable",
    },
    "en": {
        "dir": "recipes", "locale": "en_CA",
        "nav": [("news", "News"), ("calculator", "Calculator"), ("recipes", "Recipes"), ("techniques", "Technique"), ("flours", "Flours"), ("yeasts", "Yeasts"), ("ingredients", "Ingredients")],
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
        "back": "Back to top", "count": lambda n, r: f"{n} news items, {r} recipes.",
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


def page(lang, title, desc, path, alt_path, body, ld=None):
    other = "en" if lang == "fr" else "fr"
    alts = {lang: path, other: alt_path}
    t = T[lang]
    nav_links = "".join(f'<a href="{home_path(lang) if path != home_path(lang) else ""}#{i}">{e(l)}</a>' for i, l in t["nav"])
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
{FONTS}
<link rel="stylesheet" href="/assets/site.css">
{ld or ''}
</head>
<body>
<nav><div class="wrap">
  <a class="logo brand" href="{home_path(lang)}">Napoletana</a>
  <div class="links">{nav_links}</div>
  {switch}
</div></nav>
{body}
<footer class="band"><div class="wrap">
  <div><h2>{e(t['abT'])}</h2><p>{e(t['abP'])}</p></div>
  <div><p>{FOOT[lang]}</p><p><a href="#top">{e(t['back'])}</a></p></div>
</div></footer>
<script src="/assets/site.js" defer></script>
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
        f'<article class="rec"><div class="style">{e(r["style"])}</div><h3><a href="{recipe_path(lang, r)}">{e(r["title"])}</a></h3>'
        f'<div class="facts"><span>{e(r["time"])}</span><span>{e(r["yield"])}</span></div><p>{e(r["intro"])}</p>'
        f'<a class="more" href="{recipe_path(lang, r)}">{e(t["see"])}</a></article>'
        for r in d.get("recipes", []))
    tech = "".join(
        f'<article><h3>{e(x["title"])}</h3><p>{e(x["body"])}</p><ul>{"".join(f"<li>{e(p)}</li>" for p in x.get("points", []))}</ul></article>'
        for x in d.get("techniques", []))
    th = lambda hs: "".join(f"<th>{e(h)}</th>" for h in hs)
    flours = "".join("<tr>" + "".join(f'<td data-l="{e(t["flH"][i])}">{e(v)}</td>' for i, v in enumerate([f["type"], f["protein"], f["w"], f["use"], f["hyd"]])) + "</tr>" for f in d.get("flours", []))
    yeasts = "".join("<tr>" + "".join(f'<td data-l="{e(t["yeH"][i])}">{e(v)}</td>' for i, v in enumerate([y["type"], y["ratio"], y["note"]])) + "</tr>" for y in d.get("yeasts", []))
    ingr = "".join(f'<div><b>{e(i["name"])}</b>{e(i["tip"])}</div>' for i in d.get("ingredients", []))
    presets = "".join(f'<button type="button" class="chip" data-p="{i}">{e(p)}</button>' for i, p in enumerate(t["presets"]))
    opt = lambda o: "".join(f'<option value="{v}">{e(l)}</option>' for v, l in o)
    upd = fdate(d["meta"]["updated"], lang) if d.get("meta", {}).get("updated") else ""
    body = f"""<header class="hero band" id="top"><div class="wrap">
  <div class="htext">
    <h1 class="brand">Napoletana</h1>
    <p class="intro">{e(t['intro'])}</p>
    <div class="leadbox">{lead}</div>
  </div>
  <div class="pie" aria-hidden="true"><svg id="pizza" viewBox="0 0 600 600"></svg></div>
</div></header>
<main>
<section class="band" id="news"><div class="wrap">
  <h2>{e(t['nav'][0][1])}</h2>
  <p class="lede">{e(t['newsL'])} {e(t['upd'])} {upd}.</p>
  <div class="chips" id="chips" role="group" aria-label="{e(t['filter'])}">{chips}</div>
  <div class="news" id="newsList">{items}</div>
</div></section>
<section class="band calc" id="calculator"><div class="wrap">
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
<section class="band" id="recipes"><div class="wrap">
  <h2>{e(t['recT'])}</h2>
  <p class="lede">{e(t['recL'])}</p>
  <div class="recipes">{recipes}</div>
</div></section>
<section class="band calc" id="techniques"><div class="wrap">
  <h2>{e(t['techT'])}</h2>
  <p class="lede">{e(t['techL'])}</p>
  <div class="tech">{tech}</div>
</div></section>
<section class="band" id="flours"><div class="wrap split">
  <div>
    <h2>{e(t['flT'])}</h2><p class="lede">{e(t['flL'])}</p>
    <div class="scroll"><table class="stack"><thead><tr>{th(t['flH'])}</tr></thead><tbody>{flours}</tbody></table></div>
    <p class="note">{e(d.get('flourNote', ''))}</p>
  </div>
  <div id="yeasts">
    <h2>{e(t['yeT'])}</h2><p class="lede">{e(t['yeL'])}</p>
    <div class="scroll"><table class="stack"><thead><tr>{th(t['yeH'])}</tr></thead><tbody>{yeasts}</tbody></table></div>
    <p class="note">{e(d.get('yeastNote', ''))}</p>
  </div>
</div></section>
<section class="band calc" id="ingredients"><div class="wrap">
  <h2>{e(t['inT'])}</h2><p class="lede">{e(t['inL'])}</p>
  <div class="ingr">{ingr}</div>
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
    <p class="crumb"><a href="{home_path(lang)}">{e(t['home'])}</a> › <a href="{home_path(lang)}#recipes">{e(t['nav'][2][1])}</a></p>
    <h1>{e(r['title'])}</h1>
    <div class="facts"><span>{e(r['style'])}</span><span>{e(r['time'])}</span><span>{e(r['yield'])}</span></div>
    <p class="intro">{e(r['intro'])}</p>
  </div>
  <div class="pie" aria-hidden="true"><svg id="pizza" viewBox="0 0 600 600"></svg></div>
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
    })
    title = f"{r['title']} | Napoletana"
    return page(lang, title, clip(r["intro"]), recipe_path(lang, r), recipe_path("en" if lang == "fr" else "fr", alt_r), body, ld)


def check(data):
    fr, en = data["fr"], data["en"]
    problems = []
    for key in ("news", "recipes", "techniques", "flours", "yeasts", "ingredients"):
        if len(fr.get(key, [])) != len(en.get(key, [])):
            problems.append(f"nombre différent de « {key} » : fr={len(fr.get(key, []))} en={len(en.get(key, []))}")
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

    for l in LANGS:
        other = "en" if l == "fr" else "fr"
        write(home_path(l), home(l, data[l], data[other]))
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
<link rel="stylesheet" href="/assets/site.css">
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
<link rel="stylesheet" href="/assets/site.css">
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
    pairs = [(home_path("fr"), home_path("en"), lastmod)]
    en_by_id = {r["id"]: r for r in data["en"]["recipes"]}
    for r in data["fr"]["recipes"]:
        pairs.append((recipe_path("fr", r), recipe_path("en", en_by_id[r["id"]]), r.get("date", lastmod)))
    for fr_p, en_p, mod in pairs:
        links = f'<xhtml:link rel="alternate" hreflang="fr" href="{SITE}{fr_p}"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}{en_p}"/>'
        for p in (fr_p, en_p):
            urls.append(f"<url><loc>{SITE}{p}</loc><lastmod>{mod}</lastmod>{links}</url>")
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

    n = 2 + len(data["fr"]["recipes"]) + len(data["en"]["recipes"])
    print(f"OK : {n} pages générées, plus index.html, 404.html, sitemap.xml et robots.txt.")


if __name__ == "__main__":
    main()
