#!/usr/bin/env python3
"""Constructed curves for Table 2; no measured data."""
from pathlib import Path
import hashlib
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":14,"svg.fonttype":"none"})
texts={
 "tr":{"x":"Zaman (varsayımsal birim)","y":"Birikmiş miktar (varsayımsal kütle birimi)",
       "stock":"Erişilebilir stok","A":"A: ihtiyaç [0,4], uygun",
       "B":"B: ihtiyaç [0,3], uygun değil","gap":"Stok açılmadan\nkarşılanamayan talep",
       "release":"Ek stok açılır","title":"Aynı kaynak, farklı ihtiyaç zamanı"},
 "en":{"x":"Time (hypothetical unit)","y":"Cumulative amount (hypothetical mass unit)",
       "stock":"Available stock","A":"A: need [0,4], feasible",
       "B":"B: need [0,3], infeasible","gap":"Unmet demand\nbefore stock release",
       "release":"Additional stock released","title":"Same resources, different time of need"},
 "ku":{"x":"Dem (yekeya farazî)","y":"Mîqdara komkirî (yekeya girseya farazî)",
       "stock":"Stoka berdest","A":"A: hewcedarî [0,4], gengaz",
       "B":"B: hewcedarî [0,3], ne gengaz","gap":"Daxwaza nayê dabînkirin\nberî berdestbûna stokê",
       "release":"Stoka zêde berdest dibe","title":"Heman çavkanî, dema hewcedariyê ya cuda"}}

def demand(t,end):
 s=end-2
 return np.where(t<=s,np.maximum(0,2-2*(s-t)),2+(t-s))

data={"parameters":{"D":2,"qmax":2,"qmin":1,"W":2,"H":4},
      "available_stock":{"initial":3,"release_at":3,"released":1},
      "trajectories":{"A":{"need":[0,4],"preparation":[1,2],"service":[2,4],"feasible":True},
                      "B":{"need":[0,3],"preparation":[0,1],"service":[1,3],"feasible":False}},
      "data_type":"Constructed analytic curves, not observed measurements.",
      "boundary":"A stock release at time 3 cannot fund consumption before time 3."}
for lang,txt in texts.items():
 fig,ax=plt.subplots(figsize=(10,5.8),layout="constrained")
 ta=np.linspace(0,4,401);tb=np.linspace(0,3,301)
 ax.plot([0,3,3,4],[3,3,4,4],color="#222222",lw=2.5,label=txt["stock"])
 ax.plot(ta,demand(ta,4),color="#147b71",lw=2.6,label=txt["A"])
 ax.plot(tb,demand(tb,3),color="#b44b21",lw=2.6,linestyle="--",label=txt["B"])
 gap=np.linspace(2,3,101)
 ax.fill_between(gap,3,demand(gap,3),color="#b44b21",alpha=.14)
 ax.scatter([3],[3],s=48,facecolor="white",edgecolor="#222222",zorder=5)
 ax.scatter([3],[4],s=48,color="#222222",zorder=5)
 ax.annotate(txt["gap"],xy=(2.65,3.3),xytext=(1.4,4.7),ha="center",
             arrowprops={"arrowstyle":"->","color":"#b44b21"},color="#8f3718",fontsize=12.5)
 ax.annotate(txt["release"],xy=(3,4.02),xytext=(3.3,4.55),ha="center",
             arrowprops={"arrowstyle":"->","color":"#333333"},fontsize=12.5)
 ax.set(xlim=(-.03,4.13),ylim=(-.05,5.13),xticks=range(5),yticks=range(6),
        xlabel=txt["x"],ylabel=txt["y"],title=txt["title"])
 ax.grid(alpha=.2)
 ax.spines[["right","top"]].set_visible(False)
 ax.legend(loc="lower right",framealpha=.96,fontsize=13)
 dest=ROOT/"figures";dest.mkdir(exist_ok=True)
 for ext in ["svg","png"]:
  fig.savefig(dest/f"access-window-{lang}.{ext}",dpi=190,metadata={"Creator":"L2-K04 v18-r01 constructed calculation"})
 plt.close(fig)
(ROOT/"figures"/"FIGURE-DATA.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
print("Created six figures and FIGURE-DATA.json")
