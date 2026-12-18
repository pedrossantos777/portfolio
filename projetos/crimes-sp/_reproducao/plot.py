import geopandas as gpd, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from libpysal.weights import Queen
from esda.moran import Moran, Moran_Local
import warnings; warnings.filterwarnings('ignore')
g=gpd.read_file('/tmp/dados/lisa_capital_r8.gpkg')
w=Queen.from_dataframe(g,use_index=False, silence_warnings=True)
isl=set(w.islands); print('islands', len(isl), g.iloc[list(isl)].geometry.centroid.y.describe())
g=g.drop(index=list(isl)).reset_index(drop=True)
w=Queen.from_dataframe(g,use_index=False, silence_warnings=True); w.transform='r'
print('comp', w.n_components, 'n', len(g))
y=np.log(g.ocorrencias)
m=Moran(y,w,permutations=9999); print('I %.3f p %.4f'%(m.I,m.p_sim))
lm=Moran_Local(y,w,permutations=9999,seed=42)
lab={1:'Alto-Alto',2:'Baixo-Alto',3:'Baixo-Baixo',4:'Alto-Baixo'}
g['lisa']=[lab[q] if p<=0.05 else 'Não significativo' for q,p in zip(lm.q,lm.p_sim)]
vc=g.lisa.value_counts(); print(vc)
hh=g.lisa=='Alto-Alto'; print('HH share ocorr %.3f hex %.3f'%(g.ocorrencias[hh].sum()/g.ocorrencias.sum(), hh.mean()))
print('total', g.ocorrencias.sum(), 'median', g.ocorrencias.median(), 'max', g.ocorrencias.max())
cols={'Alto-Alto':'#002968','Baixo-Baixo':'#9E0200','Alto-Baixo':'#ABD8F6','Baixo-Alto':'#FFB1B7','Não significativo':'#eeeeee'}
fig,ax=plt.subplots(figsize=(7,8))
for k,c in cols.items():
    s=g[g.lisa==k]
    if len(s): s.plot(ax=ax,color=c,edgecolor='white',linewidth=0.1,label=f'{k} ({len(s)})')
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=c,label=f'{k} ({(g.lisa==k).sum()})') for k,c in cols.items()],loc='lower right',frameon=False,fontsize=9,title='LISA, p ≤ 0,05')
ax.set_axis_off(); b=g.geometry.centroid; ax.set_xlim(b.x.quantile(0.002)-0.01,b.x.quantile(0.998)+0.01); ax.set_ylim(b.y.quantile(0.002)-0.01,b.y.quantile(0.998)+0.01)
ax.set_title('Todas as ocorrências, cidade de São Paulo (jan–ago/2026)\nH3 resolução 8, log(ocorrências), contiguidade Queen',fontsize=11,loc='left')
fig.text(0.02,0.02,'Fonte: SSP-SP. Reprodução com libpysal/esda (9.999 permutações). Elaboração: Pedro Santos',fontsize=7,color='#555')
fig.savefig('/tmp/dados/lisa_todas_capital_r8.png',dpi=150,bbox_inches='tight')
