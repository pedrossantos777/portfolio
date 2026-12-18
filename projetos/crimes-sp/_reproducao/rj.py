import pandas as pd, geopandas as gpd, h3, numpy as np, warnings; warnings.filterwarnings('ignore')
from shapely.geometry import Polygon
from libpysal.weights import Queen
from esda.moran import Moran, Moran_Local
d=pd.read_parquet('/tmp/dados/df1_sf_matched_h3.parquet')
print(d.mes.value_counts().to_dict(), d.ano.unique())
print('controles rbft', d.controle.nunique(), 'linhas', len(d))
cap=d[d.municipio_fato=='Rio de Janeiro (Capital)']; print('capital linhas', len(cap), 'controles', cap.controle.nunique())
print(d.titulo.value_counts().head(8))
# replicate script: count rows (not distinct) with total_rbft roubo/furto per h3_res8, restricted to city
g=cap.groupby('h3_res8').size().rename('n').reset_index()
g['geometry']=[Polygon([(lng,lat) for lat,lng in h3.cell_to_boundary(c)]) for c in g.h3_res8]
g=gpd.GeoDataFrame(g,geometry='geometry',crs=4326)
w=Queen.from_dataframe(g,use_index=False,silence_warnings=True); isl=w.islands
g=g.drop(index=isl).reset_index(drop=True); print('islands',len(isl))
w=Queen.from_dataframe(g,use_index=False,silence_warnings=True); w.transform='r'
y=np.log(g.n); m=Moran(y,w,permutations=9999); print('n hex',len(g),'I %.3f p %.4f'%(m.I,m.p_sim))
lm=Moran_Local(y,w,permutations=9999,seed=42)
lab={1:'Alto-Alto',2:'Baixo-Alto',3:'Baixo-Baixo',4:'Alto-Baixo'}
g['lisa']=[lab[q] if p<=0.05 else 'Não significativo' for q,p in zip(lm.q,lm.p_sim)]
print(g.lisa.value_counts()); hh=g.lisa=='Alto-Alto'; print('HH share %.3f hex %.3f'%(g.n[hh].sum()/g.n.sum(),hh.mean()), 'total', g.n.sum())
top=cap[cap.h3_res8.isin(g.h3_res8[hh])].bairro_fato.value_counts().head(10); print(top)
