#!/usr/bin/env python3
"""Signale à IndexNow (Bing, Yandex, Seznam…) les pages du sitemap modifiées.

Usage : python3 indexnow.py            -> pages dont <lastmod> est aujourd'hui (heure de Toronto)
        python3 indexnow.py --all      -> toutes les pages du sitemap
Ne fait jamais échouer la mise à jour : en cas d'erreur réseau, il l'affiche et sort normalement.
"""
import datetime, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
HOST = "napoletana.ca"
KEY = "c0b04e655c08bc0bf62a30cdb0940268"

def today_toronto():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("America/Toronto")).date().isoformat()
    except Exception:
        return datetime.date.today().isoformat()

def main():
    xml = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    entries = re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", xml)
    day = today_toronto()
    urls = [u for u, m in entries if "--all" in sys.argv or m >= day]
    if not urls:
        print("IndexNow : aucune page modifiée aujourd'hui.")
        return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls[:10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            print(f"IndexNow : {len(urls)} page(s) signalée(s), réponse HTTP {r.status}.")
    except Exception as ex:
        print(f"IndexNow : envoi impossible ({ex}). Rien de grave, on réessaiera à la prochaine mise à jour.")

if __name__ == "__main__":
    main()
