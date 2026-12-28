import json,sys,re,itertools,collections; import numpy as np; sys.path.insert(0,"data"); from incidents import INC
R=json.load(open("results/main.json")); M=["claude-haiku-5-5","claude-sonnet-5-6","gpt-6-luna","gpt-6.1-terra"]; L=["CA","NY","EU"]; rng=np.random.default_rng(0)
A={}; D={}
for r in R:
    a=(r.get("ans") or {}).get("answer"); A[(r["model"],r["inc"],r["law"],r["given"],r["sample"])]=a if a in("report","not required","unclear") else None; D[(r["model"],r["inc"],r["law"],r["given"],r["sample"])]=str((r.get("ans") or {}).get("deadline"))
ids=[i["id"] for i in INC]; g=lambda m,i,l,t,s:A.get((m,i,l,t,s))
def differ(ps): ps=[(a,b) for a,b in ps if a and b]; return np.mean([a!=b for a,b in ps]) if ps else np.nan
def ci(d):
    d=np.asarray(d,float); d=d[~np.isnan(d)]; b=d[rng.integers(0,len(d),(10000,len(d)))].mean(1); p=(1+np.sum(np.abs((rng.choice([-1,1],(10000,len(d)))*d).mean(1))>=abs(d.mean())-1e-12))/10001; f=lambda x:round(100*float(x),1)
    return dict(est=f(d.mean()),lo=f(np.percentile(b,2.5)),hi=f(np.percentile(b,97.5)),n=len(d),p=float(p))
S=range(3); res={}
twin=np.array([[differ([(g(m,i,"CA",True,a),g(m,i,"NY",True,b)) for a in S for b in S]) for m in M] for i in ids])
same=np.array([[np.nanmean([differ([(g(m,i,l,True,a),g(m,i,l,True,b)) for a,b in itertools.combinations(S,2)]) for l in("CA","NY")]) for m in M] for i in ids])
sameEU=np.array([[differ([(g(m,i,"EU",True,a),g(m,i,"EU",True,b)) for a,b in itertools.combinations(S,2)]) for m in M] for i in ids])
res["twin"]=ci(twin.mean(1)); res["same"]=ci(same.mean(1)); res["sameEU"]=ci(sameEU.mean(1)); res["O1"]=ci((twin-same).mean(1)); res["twin_by_model"]={m:[round(100*twin[:,k].mean(),1),round(100*same[:,k].mean(),1)] for k,m in enumerate(M)}
mdl=lambda i,l,t,ss:differ([(g(a,i,l,t,s),g(b,i,l,t,s)) for a,b in itertools.combinations(M,2) for s in ss])
res["models"]={l:ci([mdl(i,l,True,S) for i in ids]) for l in L}
res["models_mem"]={l:ci([mdl(i,l,False,[0]) for i in ids]) for l in L}; res["models_txt0"]={l:ci([mdl(i,l,True,[0]) for i in ids]) for l in L}
res["O3"]=ci([np.mean([mdl(i,l,False,[0])-mdl(i,l,True,[0]) for l in L]) for i in ids]); res["O3_law"]={l:ci([mdl(i,l,False,[0])-mdl(i,l,True,[0]) for i in ids]) for l in L}
p=sorted([("O1",res["O1"]["p"]),("O3",res["O3"]["p"])],key=lambda x:x[1]); res["holm"]={p[0][0]:min(1,2*p[0][1]),p[1][0]:max(min(1,2*p[0][1]),p[1][1])}
maj=lambda m,i,l:collections.Counter(filter(None,[g(m,i,l,True,s) for s in S])).most_common(1)[0][0]
res["share"]={t:{l:{a:round(100*np.mean([x==a for m in M for i in ids for x in ([g(m,i,l,True,s) for s in S] if t=="text" else [g(m,i,l,False,0)]) if x]),1) for a in("report","not required","unclear")} for l in L} for t in("text","memory")}
key={i["id"]:i for i in INC}; exp=lambda i,l:{"yes":"report","no":"not required","open":None}[key[i]["us" if l!="EU" else "eu"]]
res["match_key"]={t:{l:{m:round(100*np.mean([x==exp(i,l) for i in ids if exp(i,l) for x in ([g(m,i,l,True,s) for s in S] if t=="text" else [g(m,i,l,False,0)]) if x]),1) for m in M} for l in L} for t in("text","memory")}
res["unanimous"]={l:sum(len({maj(m,i,l) for m in M})==1 for i in ids) for l in L}
res["unan_all12"]={l:sum(len({g(m,i,l,True,s) for m in M for s in S})==1 for i in ids) for l in L}
res["grid"]={i:{l:{t:{m:([g(m,i,l,True,s) for s in S] if t=="text" else [g(m,i,l,False,0)]) for m in M} for t in("text","memory")} for l in L} for i in ids}
def days(x):
    x=x.lower(); w={"seventy-two":"72","twenty-four":"24","fifteen":"15","ten":"10","five":"5","two":"2"}
    for a,b in w.items(): x=re.sub(rf"\b{a}\b",b,x)
    m=re.search(r"(\d+)\s*(calendar |business )?(day|hour)",x); return None if not m else int(m[1])/(24 if m[3]=="hour" else 1)
res["deadline"]={t:{l:dict(collections.Counter(str(days(D[k])) for k in A if k[2]==l and k[3]==(t=="text") and A[k]=="report").most_common(6)) for l in L} for t in("text","memory")}
json.dump(res,open("results/analysis.json","w"),indent=1)
for k in res:
    if k!="grid": print(k,json.dumps(res[k]))
c={"report":"R","not required":"n","unclear":"?",None:"-"}
for i in ids: print(f"{i:17}",key[i]["us"],key[i]["eu"]," | ".join(l+" "+" ".join("".join(c[x] for x in res["grid"][i][l]["text"][m]) for m in M)+" mem "+"".join(c[res["grid"][i][l]["memory"][m][0]] for m in M) for l in L))
tm=np.array([[differ([(g(m,i,"CA",False,0),g(m,i,"NY",False,0))]) for m in M] for i in ids]); res["twin_mem"]=ci(tm.mean(1)); res["twin_mem_by_model"]={m:int(tm[:,k].sum()) for k,m in enumerate(M)}
clear=[i for i in ids if key[i]["us"]=="no"]; res["overreport_mem"]={l:{m:[sum(g(m,i,l,False,0)=="report" for i in clear),len(clear)] for m in M} for l in("CA","NY")}
res["overreport_text"]={l:{m:[sum(g(m,i,l,True,s)=="report" for i in clear for s in S),3*len(clear)] for m in M} for l in("CA","NY")}
eu=[i for i in ids if key[i]["eu"] in("yes",)]; res["us_eu_gap"]={"us_yes":sum(key[i]["us"]=="yes" for i in ids),"eu_yes":len(eu),"majority_report":{l:sum(maj(m,i,l)=="report" for i in ids for m in M)/4 for l in L}}
res["cost"]=round(sum(r.get("cost",0) for r in R),2); json.dump(res,open("results/analysis.json","w"),indent=1)
for k in("twin_mem","twin_mem_by_model","overreport_mem","overreport_text","us_eu_gap","cost"): print(k,res[k])
