"""SiteIntel — detect a website's tech stack in Python.  Run: RAPIDAPI_KEY=xxx python examples/python.py [url]"""
import os, sys, json, urllib.parse, requests

HOST = "siteintel.p.rapidapi.com"   # copy the exact host from your RapidAPI listing
url  = sys.argv[1] if len(sys.argv) > 1 else "https://stripe.com"

api = f"https://{HOST}/v1/analyze?url=" + urllib.parse.quote(url)
r = requests.get(api, headers={"X-RapidAPI-Key": os.environ["RAPIDAPI_KEY"], "X-RapidAPI-Host": HOST})
r.raise_for_status()
data = r.json()
print("Tech:", data.get("detected_tech"))
print("Title:", data.get("title"))
print("Emails:", data.get("emails"))
