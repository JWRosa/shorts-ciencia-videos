# Video 8: neutrinos. Tempos por palavra (ms, da transcricao) e legendas.
S=[.3,14.2,28.6,50.5];END=70.;NF=2100
RAW=["100 400 400 1000 1000 1600 1600 1700 1700 1800 1800 2200 2200 2600 3000 3300 3300 3400 3400 3900 3900 4500 4900 5000 5000 5400 5800 6000 6000 6060 6060 6700 7000 7200 7200 7600 7600 8200 8200 8300 8300 8600 8600 8800 8800 9300 9650 9700 9700 10100 10100 10300 10300 10400 10400 10700 10700 10800 10800 11200 11400 11500 11500 11800 11800 12100 12200 12400 12400 12700 12700 13200",
"100 200 200 600 600 800 800 1400 1900 2000 2000 2500 2700 2900 2900 3500 3500 3600 3600 4000 4000 4600 4700 4800 4800 5200 5200 5300 5300 5800 5800 5900 5900 6200 6900 7100 7100 7400 7400 7500 7500 8000 8000 8200 8200 8300 8300 8800 8800 8900 8900 9600 10150 10200 10200 10600 10600 11000 11000 11600 11800 12300 12500 12800 12800 13000 13000 13100 13100 13700",
"200 300 300 900 1000 1100 1100 1400 1400 1800 1800 2200 2200 2500 2500 3200 3200 3300 3300 3700 4000 4200 4200 4600 4600 5100 5100 5200 5200 5500 6300 6400 6400 6800 7000 7200 7200 7600 7600 7800 7800 8200 8200 8400 8400 8800 9000 9300 9300 9600 9800 9900 9900 10200 10200 10400 10400 10600 10600 11000 11700 11800 11800 13600 13800 13900 13900 14400 14400 14800 14800 15200 15200 15300 15300 15600 15600 16100 16700 16800 16800 17300 17300 17600 17600 18300 18300 18650 18650 19000 19400 19600 19600 20400 20400 20600 20600 21300",
"100 600 700 800 800 1100 1100 1600 1800 2100 2100 2500 2500 2900 2900 3600 3900 4000 4000 4600 4600 4700 4700 4900 4900 5300 5300 5600 5600 6200 6200 6400 6400 6800 7200 7400 7400 7600 7600 7800 7800 8100 8100 8500 8500 8600 8600 9200 9200 9300 9300 9600 10000 10200 10200 10300 10300 10800 10800 11000 11000 11300 11300 11400 11400 12000 12000 12100 12100 12600 12600 12800 12800 13200 13200 13900 14200 14300 14300 14900 14900 15000 15000 15100 15100 15600 15600 15800 15800 16200 16200 16400 16400 17000"]
TX=["Quantas partículas|atravessaram|o seu corpo agora?|Cerca de|100 trilhões.|Por segundo.|São os neutrinos:|sem carga elétrica|e quase|sem massa.|A maioria vem|do centro do Sol|e chega aqui|em 8 minutos.",
"Não adianta|se esconder.|À noite,|eles atravessam|a Terra inteira|e chegam|por baixo da cama.|Um muro de chumbo|com um ano-luz|de espessura?|A maioria|passaria direto.|Então,|como ver|um neutrino?",
"No Japão,|um tanque guarda|50 mil toneladas|de água,|mil metros|debaixo da terra.|Do Sol,|ele flagrou|uns 15 por dia:|cada um,|um anel|de luz azul.|Em 1987,|uma estrela|explodiu fora|da nossa galáxia.|Os neutrinos dela|atravessaram|todo mundo.|Só 25|foram detectados.",
"Agora,|o mais estranho:|você também|produz neutrinos.|O potássio|do seu corpo|lança milhares|por segundo.|Eles saem de você|quase na velocidade|da luz.|Os que partiram|quando você|era criança|já passaram|por outras estrelas.|Um pedacinho|da sua história|já viaja|pelo universo."]
CH=[]
for s,raw,tx in zip(S,RAW,TX):
    v=[int(x)/1000+s for x in raw.split()];W=list(zip(v[::2],v[1::2]));i=0
    for c in tx.split('|'):
        ws=[]
        for w in c.split():ws.append((w,*W[i]));i+=1
        CH.append(ws)
    assert i==len(W),(i,len(W))
CAP=[]
for k,ws in enumerate(CH):
    a=ws[0][1]-.06;e=ws[-1][2]+.35
    if k+1<len(CH):e=min(e,CH[k+1][0][1]-.06)
    if a>2.8:CAP.append((a,e,ws))
if __name__=='__main__':
    for c in CAP:print(round(c[0],2),round(c[1],2),' '.join(w[0] for w in c[2]))
