#!/usr/bin/env python3
import json,os,ssl,time,urllib.request
from datetime import datetime
LEAGUE_ID=os.environ.get("FPL_LEAGUE_ID","529303")
BASE="https://fantasy.premierleague.com/api"
def get_json(url,retries=3):
 for attempt in range(retries):
  try:
   req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
   ctx=ssl.create_default_context();ctx.check_hostname=False;ctx.verify_mode=ssl.CERT_NONE
   with urllib.request.urlopen(req,timeout=15,context=ctx)as r:return json.loads(r.read().decode())
  except Exception as e:
   if attempt<retries-1:time.sleep(2**attempt)
   else:raise
bootstrap=get_json(f"{BASE}/bootstrap-static/")
gw=max([e["id"]for e in bootstrap["events"]if e["finished"]])
players={p["id"]:p for p in bootstrap["elements"]}
teams={t["id"]:t["name"]for t in bootstrap["teams"]}
data=get_json(f"{BASE}/leagues-classic/{LEAGUE_ID}/standings/")
standings,ln=data["standings"]["results"],data["league"]["name"]
print(f"FPL {ln} GW{gw}")
os.makedirs("docs",exist_ok=True)
with open("docs/summary.txt","w")as f:f.write(f"{ln} GW{gw}\n")
