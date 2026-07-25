import json, urllib.request

data = json.dumps({"symbol": "AAPL"}).encode('utf-8')
req = urllib.request.Request("http://127.0.0.1:5000/watchlist", data=data, headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req) as resp:
    print(resp.status)
    print(resp.read().decode())
