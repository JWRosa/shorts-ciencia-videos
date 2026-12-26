import numpy as np
from scipy.interpolate import PchipInterpolator
S=[.3,22.9,42.7,64.6];END=74.6;NF=2238
RAW=["""100 200 200 300 300 400 400 800 800 1000 1000 1300 1300 1500 1500 1900 1900 2400 2700 2900 2900 3400 4200 4300 4300 4600 4600 4800 4800 5000 5000 5400 5400 5700 5700 5800 5800 6400 6600 7000 7000 7200 7200 7300 7300 7800 8400 8600 8600 8700 8700 8900 8900 9300 9300 9700 9900 10000 10000 10300 10300 10400 10400 11000 11200 11300 11300 11600 11600 11900 11900 12300 12300 12600 12600 12800 12800 13000 13800 13900 13900 14200 14200 14600 14600 14800 14800 15000 15000 15700 16000 16500 16700 17400 17600 17700 17700 18100 18900 19000 19000 19600 19800 20200 20200 20700 20700 21100 21100 21200 21200 21500 21500 22100""",
"""300 400 400 1000 1200 1800 1800 1900 1900 2500 3200 3500 3500 3800 3800 3900 3900 4500 4500 4600 4600 5000 5000 5500 5500 5700 5700 6400 6400 6600 6600 7200 7500 7900 8100 8300 8300 8500 8500 8900 9600 9700 9700 10100 10100 10300 10300 10400 10400 11000 11000 11500 12100 12200 12200 12800 13000 13300 13300 13700 13900 14100 14100 14500 14500 14700 14700 15600 15800 15900 15900 16600 16600 17300 17400 17500 17500 18100 18100 18200 18200 18900""",
"""100 200 200 500 500 800 800 1000 1000 1600 1800 2100 2100 2400 2400 2900 2900 3000 3000 3400 3400 3500 3500 4200 4200 4300 4300 4800 4800 4900 4900 5400 6100 6500 6500 7200 7200 7700 7700 7900 7900 7950 7950 8500 8600 8800 8800 9100 9100 9200 9200 10000 10100 10200 10200 10300 10300 10700 11300 11400 11400 11500 11500 11600 11600 12100 12600 12700 12700 13200 13200 13300 13300 13800 14000 14200 14200 14800 15000 15100 15100 15700 15700 15800 15800 16100 16100 16500 16500 17000 17000 17300 17400 17900 17900 17950 17950 18500 18700 19000 19000 19400 19800 20200 20200 20600 20600 21000""",
"""100 400 400 700 700 800 800 1200 1200 1300 1300 1600 1600 1900 2600 2700 2700 2800 2800 3200 3200 3600 3600 3700 3700 3800 3800 4300 4900 5100 5100 5300 5300 5600 5600 5700 5700 6100 6400 6500 6500 6900 6900 7500 7500 7600 7600 8000"""]
TX=["E se os|três reis magos|não fossem três,|nem reis?|A Bíblia conta|que magos vieram|do Oriente,|guiados por|uma estrela.|Mas não diz|quantos eram,|não diz|os nomes,|e nunca chama|nenhum deles|de rei.|O número três|veio dos presentes:|ouro,|incenso|e mirra.|No Oriente,|algumas tradições|falavam em|doze magos!",
"E Melchior,|Gaspar|e Baltazar?|Esses nomes|só aparecem|em textos escritos|uns 500 anos|depois.|Então,|quem eram eles?|A pista está|na palavra mago.|Na Pérsia,|atual Irã,|os magos eram|sacerdotes,|que interpretavam|sonhos|e estudavam|as estrelas.",
"Na arte cristã|mais antiga,|eles usam gorros|e roupas|do Oriente,|e nada de coroas.|Outros estudiosos|apontam para|a Arábia,|a terra do incenso|e da mirra.|E tem um|mistério:|na catedral|de Colônia,|na Alemanha,|um relicário|de ouro|guarda ossos que,|segundo a tradição,|são deles.|Ninguém|conseguiu provar.",
"Ninguém sabe|ao certo|quem eles foram.|Mas a história|guardou|o que fizeram:|viram uma luz|no céu,|e tiveram coragem|de seguir."]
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
    if a>3.9:CAP.append((a,e,ws))
# new time -> time on the original storyboard
AN=[(8.2,3.95),(9.2,5.4),(10.2,6.4),(11.5,7.9),(13.1,9.5),(14.1,10.7),(15.3,11.7),(16.3,12.7),(17.0,13.4),(17.9,14.3),(19.2,15.2),(21.0,17.0),(21.5,17.5),(23.2,19.0),(24.1,20.0),(24.7,20.5),(26.1,21.7),(28.4,24.0),(29.5,25.0),(30.4,26.1),(32.5,28.0),(35.0,29.9),(35.9,30.8),(36.8,31.8),(38.7,33.6),(39.5,34.4),(40.3,35.1),(42.8,37.5),(44.5,39.4),(47.0,42.2),(48.8,43.9),(50.6,45.7),(52.8,47.8),(54.0,49.0),(55.3,50.8),(56.7,52.1),(57.7,53.1),(60.1,55.5),(61.4,56.8),(62.5,58.1),(64.7,60.1),(67.2,62.4),(69.5,64.3),(71.0,65.9),(72.1,66.9),(END,69.0)]
_p=PchipInterpolator(*zip(*AN));_g=np.arange(8.2,END,.005);_o=_p(_g)
def tau(t):return t if t<3.9 else 3.9 if t<8.2 else float(_p(t))
def inv(o):return o if o<=3.95 else float(np.interp(o,_o,_g))
