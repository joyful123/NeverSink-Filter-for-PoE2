import json, urllib.request
B="https://poe.ninja/poe2/api/economy/exchange/current/overview?league=Conquerors%20of%20Wraeclast&type="
def get(t):
    req=urllib.request.Request(B+t, headers={"User-Agent":"Mozilla/5.0 (filter-updater)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)
    except Exception as e: return {"error":str(e)}
d=get("Currency")
print("keys",list(d.keys()))
for k,v in d.items():
    if isinstance(v,list): print(k,len(v),json.dumps(v[:2])[:700])
    else: print(k,json.dumps(v)[:400])
for t in "Fragments Essences Runes SoulCores Idols Omens Expedition Ritual Breach Delirium Abyss Catalysts DistilledEmotions UncutGems LineageSupportGems Talismans Verisium Incursion Ultimatum".split():
    d=get(t); print(t, d.get("error") or (len(d.get("lines",[])), [i["name"] for i in d.get("items",[])][:4]))
