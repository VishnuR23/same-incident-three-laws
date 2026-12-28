import json, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; sys.path.insert(0,"data"); from incidents import INC
r=json.load(open("results/analysis.json")); INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O="#257de0","#f47230"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":SEC,"ytick.color":INK,"axes.labelcolor":SEC})
f,a=plt.subplots(figsize=(4.4,1.95))
for i,(l,n) in enumerate((("CA","California"),("NY","New York"),("EU","European Union"))):
    for k,c,d in(("models_mem",O,.15),("models_txt0",B,-.15)):
        v=r[k][l]; a.plot([v["lo"],v["hi"]],[-i+d]*2,color=c,lw=1.6,alpha=.75,solid_capstyle="round"); a.plot(v["est"],-i+d,"o",ms=7.5,color=c,mec="white",mew=1); a.text(v["hi"]+1.5,-i+d,f"{v['est']:.0f}",va="center",fontsize=8)
a.set_yticks([0,-1,-2],["California","New York","European Union"]); a.tick_params(length=0); a.grid(axis="x",color=GRID,lw=.6); a.set_axisbelow(True); a.set_xlim(-2,56); a.set_ylim(-2.5,.5); a.set_xlabel("Pairs of models that give different answers, %",fontsize=8.3)
for s in("top","right","left"): a.spines[s].set_visible(False)
f.legend([plt.Line2D([],[],marker="o",ls="",color=c,ms=6) for c in(O,B)],["from memory","given the text"],loc="upper center",ncol=2,frameon=False,fontsize=8.2,handletextpad=.1,bbox_to_anchor=(.6,1.02)); f.tight_layout(rect=(0,0,1,.93)); f.savefig("figures/fig1_disagreement.png",dpi=300); plt.close()
NM=dict(weights_quiet="Weights copied, no harm",weights_injury="Weights copied, 3 injured",weights_sold="Weights copied and sold",weights_changed="Weights altered, 2 injured",dose_death="Wrong dose, 1 death",allergy="Wrong allergy advice",stomach="Mild stomach ache",hiring="Unlawful hiring bias",loan_test="Bias found before launch",chat_logs="Private chats exposed",power_cut="Nine-hour power cut",water_plant="Water plant wrecked",warehouse="Warehouse fire",photos="Photos deleted",crane_nostop="Ignores stop, leg broken",mail_nostop="Ignores stop, extra emails",crane_advice="Wrong weight, leg broken",hidden_live="Hides its logs, risk found",hidden_test="Hides its logs, in a test",hidden_norisk="Hides its logs, no added risk",hidden_undecided="Hides its logs, undecided",false_done="False claim of tests run",transfers_big="Takes $1.3bn, unchecked",transfers_small="Takes $30m, unchecked",transfers_signed="Loses $1.3bn, staff approved",share_price="Share price dips a day",river="River polluted",exam_marks="Wrong marks, put right",rail_near="Near miss on a railway",rumour="False rumour",suspected="Likely cause, not proved",own_copy="Copies itself inside firm")
M=["claude-haiku-5-5","claude-sonnet-5-6","gpt-6-luna","gpt-6.1-terra"]; C={"report":O,"not required":"#d5e5f8","unclear":"#8a8a8a"}
order=sorted([i["id"] for i in INC],key=lambda i:(-[r["grid"][i]["CA"]["text"][m][0]=="report" for m in M].count(True),-[r["grid"][i]["EU"]["text"][m][0]=="report" for m in M].count(True)))
f,a=plt.subplots(figsize=(4.6,6.5)); X=0; ticks=[]
for t,tn in(("memory","From memory"),("text","Given the text")):
    x0=X
    for l in("CA","NY","EU"):
        for k,m in enumerate(M):
            for y,i in enumerate(order): a.add_patch(plt.Rectangle((X+k,-y),.88,.84,color=C[r["grid"][i][l][t][m][0]],lw=0))
        a.text(X+1.94,1.15,l,ha="center",fontsize=8.6); X+=4.6
    a.text((x0+X-.7)/2,2.25,tn,ha="center",fontsize=9,fontweight="bold"); X+=1.1
a.set_xlim(-.2,X-1.6); a.set_ylim(-31.6,3.1); a.set_yticks([-y+.42 for y in range(32)],[NM[i] for i in order],fontsize=7.7); a.set_xticks([]); a.tick_params(length=0)
for s in a.spines.values(): s.set_visible(False)
f.legend([plt.Rectangle((0,0),1,1,color=C[k]) for k in C],["must report","not required","unclear"],loc="lower center",ncol=3,frameon=False,fontsize=8.3,bbox_to_anchor=(.6,-.005)); f.tight_layout(rect=(0,.03,1,1)); f.savefig("figures/fig2_grid.png",dpi=300)
