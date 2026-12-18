import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
dados=[('Coordenada original da SSP',566028,'#2c7fb8'),('Geocodificado: número',12413,'#7fcdbb'),('Geocodificado: número aproximado',13259,'#7fcdbb'),('Geocodificado: logradouro',8461,'#7fcdbb'),('Geocodificado: bairro',3253,'#c7e9b4'),('Geocodificado: município',2354,'#c7e9b4'),('Sigilo legal: medoide da circunscrição',127040,'#fd8d3c')]
dados=dados[::-1]
fig,ax=plt.subplots(figsize=(8,3.6))
ax.barh([d[0] for d in dados],[d[1] for d in dados],color=[d[2] for d in dados])
for i,d in enumerate(dados): ax.text(d[1]+5000,i,f'{d[1]:,}'.replace(',','.')+f'  ({d[1]/732808:.1%})'.replace('.',','),va='center',fontsize=8)
ax.set_xlim(0,700000); ax.spines[['top','right']].set_visible(False); ax.tick_params(labelsize=8)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x,p: f'{int(x/1000)} mil'))
ax.set_title('Origem e precisão da coordenada final — 732.808 boletins (SSP-SP, jan–ago/2026)',fontsize=10,loc='left')
fig.tight_layout(); fig.savefig('/tmp/dados/geocodificacao_precisao.png',dpi=150)
