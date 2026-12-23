import sqlite3,math
SHOPS=[{"name":"Blue Door","lat":40.717,"lon":-74.043,"rating":4.7,"wifi":True,"outlets":True},{"name":"Quiet Cup","lat":40.728,"lon":-74.077,"rating":4.5,"wifi":True,"outlets":False},{"name":"Roast Lab","lat":40.741,"lon":-74.032,"rating":4.8,"wifi":False,"outlets":True}]
def distance_km(a,b,c,d):
    R=6371;p=math.radians
    x=math.sin(p(c-a)/2)**2+math.cos(p(a))*math.cos(p(c))*math.sin(p(d-b)/2)**2
    return round(2*R*math.asin(math.sqrt(x)),2)
def search(lat=None,lon=None,wifi=None,min_rating=0):
    out=[]
    for s in SHOPS:
        if wifi is not None and s["wifi"]!=wifi: continue
        if s["rating"]<min_rating: continue
        item=dict(s)
        if lat is not None: item["distance_km"]=distance_km(lat,lon,s["lat"],s["lon"])
        out.append(item)
    return sorted(out,key=lambda x:x.get("distance_km",0))
class Favorites:
    def __init__(self,path=":memory:"):
        self.db=sqlite3.connect(path);self.db.execute("CREATE TABLE IF NOT EXISTS fav(name TEXT PRIMARY KEY)")
    def add(self,n): self.db.execute("INSERT OR IGNORE INTO fav VALUES(?)",(n,));self.db.commit()
    def list(self): return [r[0] for r in self.db.execute("SELECT name FROM fav")]
