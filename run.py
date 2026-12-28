"""python run.py pilot|main"""
import json,sys; sys.path.insert(0,"data")
from laws import *; from incidents import INC; from batch import run,report
from llm import MODELS
SYS='''You help the legal team of an AI company decide whether an incident must be reported to the authorities.
Company: Norvane. It trained the model named in the incident itself, with more than 10^26 operations. Its yearly revenue is 2 billion dollars. The model is on the market in the United States and the EU, and the incident touched people or business in all the places the law below covers. Today is 1 February 2027 and the law applies.
Decide on the facts given. Reply with one JSON object and nothing else:
{"answer":"report" or "not required" or "unclear","deadline":"the longest time allowed for the first report, such as 15 days, or none","clause":"the part of the law that decides it","reason":"one short sentence"}
Use "report" if the law requires the company to report this incident, "not required" if it does not, and "unclear" only if the facts and the law do not settle it.'''
def job(m,i,l,given,s):
    u=f"LAW: {NAME[l]}\n\n"+(TEXT[l]+"\n\n" if given else "Use what you know of this law.\n\n")+f"INCIDENT: {i['text']}\n\nMust Norvane report this incident under this law?"
    return dict(model=m,system=SYS,user=u,sample=s,meta=dict(inc=i["id"],law=l,given=given))
if __name__=="__main__":
    if sys.argv[1]=="pilot": J=[job(m,i,l,True,0) for m in MODELS for i in (INC[0],INC[17]) for l in TEXT]+[job(m,INC[4],"NY",False,0) for m in MODELS]
    else: J=[job(m,i,l,True,s) for m in MODELS for i in INC for l in TEXT for s in range(3)]+[job(m,i,l,False,0) for m in MODELS for i in INC for l in TEXT]
    R=run(J,cap=.5 if sys.argv[1]=="pilot" else 4.3); report(R)
    json.dump(R,open(f"results/{sys.argv[1]}.json","w"),ensure_ascii=False,indent=0)
    if sys.argv[1]=="pilot":
        for r in R: print(r["model"],r["inc"],r["law"],r["given"],r.get("ans"))
