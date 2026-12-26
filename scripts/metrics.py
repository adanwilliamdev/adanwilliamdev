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
    def t(x,y,s,size=14,fill="#F3F6FF",a="start",w=400): return f'<text x="{x}" y="{y}" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{escape(str(s))}</text>'
    total={}
    for p in d:
        for k,v in p["lang"].items(): total[k]=total.get(k,0)+v
    top=sorted(total.items(),key=lambda x:-x[1])[:4]; s=sum(total.values()) or 1
    H=200+len(d)*30; mx=max(p["commits"] for p in d) or 1
    o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {H}" width="900" height="{H}" role="img" aria-label="Métricas dos projetos"><rect width="900" height="{H}" rx="14" fill="#10245C"/>'
    o+=t(30,46,f'{sum(p["commits"] for p in d)} commits em {len(d)} projetos',24,w=700)+t(870,46,"atualizado em "+dt.date.today().strftime("%d/%m/%Y"),13,"#8FB4FF","end")
    x=30
    for i,(k,v) in enumerate(top+([("Outras",s-sum(v for _,v in top))] if len(total)>4 else [])):
        c=["#FFD23F","#8FB4FF","#FF7A66","#7BE0C3","#596FB5"][i]; w=840*v/s
        o+=f'<rect x="{x:.1f}" y="68" width="{w:.1f}" height="14" fill="{c}"/><circle cx="{36+i*170}" cy="106" r="6" fill="{c}"/>'+t(48+i*170,111,f"{k} {v/s:.0%}",13); x+=w
    o+=t(30,150,"Projeto",13,"#8FB4FF")+t(260,150,"Commits",13,"#8FB4FF")+t(870,150,"Último commit",13,"#8FB4FF","end")
    for i,p in enumerate(sorted(d,key=lambda p:-p["commits"])):
        y=180+i*30; w=max(4,420*p["commits"]/mx)
        o+=t(30,y,p["n"])+f'<rect x="260" y="{y-11}" width="{w:.0f}" height="12" rx="3" fill="#8FB4FF"/>'+t(270+w,y,p["commits"],13)+t(870,y,"/".join(reversed(p["date"].split("-"))),13,a="end")
    return o+"</svg>"
if __name__=="__main__":
    open("assets/metrics.svg","w",encoding="utf-8").write(render([collect(r) for r in REPOS]))
