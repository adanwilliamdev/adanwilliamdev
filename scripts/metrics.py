import os,re,json,urllib.request,datetime as dt
from html import escape
U="adanwilliamdev"
REPOS=["OrbNOC","finpay","ticketing-system","baia","Burger-Pizza-House","Geo-Explorer","carranca-bank","farol","sva-platform"]
def get(p):
    req=urllib.request.Request("https://api.github.com"+p,headers={"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"],"Accept":"application/vnd.github+json"})
    with urllib.request.urlopen(req,timeout=30) as r: return json.load(r),r.headers.get("Link","")
def collect(r):
    c,link=get(f"/repos/{U}/{r}/commits?per_page=1")
    m=re.search(r'[?&]page=(\d+)>; rel="last"',link)
    return {"n":r,"commits":int(m.group(1)) if m else len(c),"date":c[0]["commit"]["committer"]["date"][:10],"lang":get(f"/repos/{U}/{r}/languages")[0]}
def render(d):
    import math
    def t(x,y,s,size=14,fill="#F5F3FF",a="start",w=400): return f'<text x="{x}" y="{y}" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{escape(str(s))}</text>'
    total={}
    for p in d:
        for k,v in p["lang"].items(): total[k]=total.get(k,0)+v
    s=sum(total.values()) or 1
    top=sorted(total.items(),key=lambda x:-x[1])[:4]
    rest=s-sum(v for _,v in top)
    if rest: top.append(("Outras",rest))
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 400" width="900" height="400" role="img" aria-label="Gráficos de linguagens e commits"><rect width="900" height="400" rx="16" fill="#1E0B36"/>'
    o+=t(30,44,"Linguagens",20,w=700)+t(390,44,"Commits por projeto",20,w=700)
    off=0; C=2*math.pi*90
    for i,(k,v) in enumerate(top):
        c=["#A78BFA","#FDA4AF","#5EEAD4","#FCD34D","#6B5B95"][i]; L=C*v/s
        o+=f'<circle cx="180" cy="170" r="90" fill="none" stroke="{c}" stroke-width="34" stroke-dasharray="{L:.2f} {C-L:.2f}" stroke-dashoffset="{-off:.2f}" transform="rotate(-90 180 170)"/>'; off+=L
        x=40+(i%2)*160; y=308+(i//2)*28
        o+=f'<circle cx="{x}" cy="{y-5}" r="6" fill="{c}"/>'+t(x+14,y,f"{k} {v/s:.0%}")
    o+=t(180,172,sum(p["commits"] for p in d),32,a="middle",w=700)+t(180,194,"commits",13,"#C4B5FD","middle")
    mx=max(p["commits"] for p in d) or 1
    for i,p in enumerate(sorted(d,key=lambda p:-p["commits"])):
        y=84+i*32; w=300*p["commits"]/mx
        o+=t(390,y,p["n"],13)+f'<rect x="530" y="{y-12}" width="{w:.0f}" height="16" rx="8" fill="#8B5CF6"/>'+t(540+w,y+1,p["commits"],13)
    o+=t(870,384,"atualizado em "+dt.date.today().strftime("%d/%m/%Y"),11,"#C4B5FD","end")
    return o+"</svg>"
if __name__=="__main__":
    open("assets/metrics.svg","w",encoding="utf-8").write(render([collect(r) for r in REPOS]))
