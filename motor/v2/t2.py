import json
W=json.load(open('../toque/w.json'))['words']
CUT=[0,4.2,12.45,17.5,25.3,34.75,41.35,45.85,50.0,52.42,53.45,55.85];OFF=[.3,.7,1.1,1.5,2.0,2.6,3.1,3.6,4.2,5.6,6.1];END=63.4
def g(ms):
    s=ms/1000
    for i in range(11):
        if s<CUT[i+1]:return s+OFF[i]
TXT="""Você nunca|tocou em nada.|Nem no celular|que está na|sua mão agora.|Olha bem|de perto.|Sua pele é|feita de células.|As células|são feitas de|moléculas.|E as moléculas,|de átomos.|Todo átomo|é cercado por|uma nuvem|de elétrons.|E elétrons|se repelem.|Quando seu dedo|chega perto|da tela,|as duas nuvens|começam a|se empurrar.|E quanto|mais perto,|mais forte|o empurrão.|Mas não é só|a carga elétrica.|Uma regra da|física quântica|proíbe dois elétrons|de ocuparem|o mesmo estado.|É ela que impede|a matéria|de atravessar|a matéria.|Por isso,|você não está|encostado|na cadeira.|Está flutuando|sobre ela,|a menos de um|bilionésimo|de metro.|Então,|o que é o toque?|É o seu cérebro|sentindo esse|empurrão.|Todo abraço|que você já deu|foi isso:|nuvens de elétrons|se empurrando.|Agora,|encosta o dedo|na tela.|Sentiu?|Pois é.|Você não|tocou em nada."""
CH=[];i=0
for c in TXT.split('|'):
    ws=[]
    for w in c.split():ws.append((w,g(W[i]['start_ms']),g(W[i]['end_ms'])));i+=1
    CH.append(ws)
assert i==159,i
CAP=[]
for k,ws in enumerate(CH):
    a=ws[0][1]-.06;e=ws[-1][2]+.35
    if k+1<len(CH):e=min(e,CH[k+1][0][1]-.06)
    CAP.append((a,e,ws))
