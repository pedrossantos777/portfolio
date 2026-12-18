import pandas as pd, geopandas as gpd, h3, numpy as np
from shapely.geometry import Polygon
from libpysal.weights import Queen
from esda.moran import Moran, Moran_Local
d=pd.read_parquet('/tmp/dados/SPDadosCriminais_jan_ago2026_geo_hex.parquet', columns=['COD_IBGE','h3_res8','precisao_geo'])
cap=set(d.loc[d.COD_IBGE==3550308,'h3_res8'])
h=pd.read_parquet('/tmp/dados/hex_r8_df_geo.parquet')
h=h[h.h3_address.isin(cap)].copy()
print('hex capital', len(h), 'ocorr', h.ocorrencias.sum(), 'cap rows', (d.COD_IBGE==3550308).sum())
h['geometry']=[Polygon([(lng,lat) for lat,lng in h3.cell_to_boundary(c)]) for c in h.h3_address]
g=gpd.GeoDataFrame(h,geometry='geometry',crs=4326)
g['y']=np.log(g.ocorrencias)
w=Queen.from_dataframe(g, use_index=False); w.transform='r'
print('islands', len(w.islands))
m=Moran(g.y,w,permutations=9999); print('Moran I', m.I, 'p_sim', m.p_sim, 'z', m.z_sim)
lm=Moran_Local(g.y,w,permutations=9999,seed=1)
lab={1:'High-High',2:'Low-High',3:'Low-Low',4:'High-Low'}
g['lisa']=[lab[q] if p<=0.05 else 'Não significativo' for q,p in zip(lm.q,lm.p_sim)]
print(g.lisa.value_counts())
hh=g[g.lisa=='High-High']; print('share ocorr HH', hh.ocorrencias.sum()/g.ocorrencias.sum(), 'share area', len(hh)/len(g))
# concentration
s=g.ocorrencias.sort_values(ascending=False); print('top10% hex share', s.head(int(len(s)*0.1)).sum()/s.sum())
print(g.ocorrencias.describe())
g[['h3_address','ocorrencias','lisa','geometry']].to_file('/tmp/dados/lisa_capital_r8.gpkg')
