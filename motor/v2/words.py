import json
W=json.load(open('../narr/w.json'))['words']
S=[0,6.7,12.4,26.7,43.3,50.7,58.2,70.4]
CUT=[0,5.45,9.9,22.95,38.35,44.5,50.8,61.6]
def g(ms):
    s=ms/1000
    for i in range(7):
        if s<CUT[i+1]: return s-CUT[i]+S[i]+.3
TXT="""O elétron existe mesmo?|Parece pergunta boba,|mas os físicos|levam isso muito a sério.|Ninguém nunca|viu um elétron.|Nem com o microscópio|mais potente do mundo.|E o tamanho dele?|A gente nunca|conseguiu medir.|Se ele tiver|algum tamanho,|é menor que|dez elevado a|menos~22 metros.|- Dez milhões|de vezes menor|que um próton.|Pra - física,|ele é um ponto.|Então, como a gente|sabe que ele existe?|Pelo que ele FAZ.|Em 1897,|J. J. Thomson|descobriu o elétron.|Todo elétron tem|exatamente a mesma|carga|e a mesma massa.|E eles deixam|rastros que|dá pra ver|numa câmara de nuvens.|A física moderna|vai além.|O elétron é|uma vibração|num campo|que preenche|todo o universo.|Por isso,|todo elétron|é idêntico|a qualquer outro.|É o mesmo campo|vibrando em|lugares diferentes.|Então, existe?|Tão real quanto|qualquer coisa.|Esta tela|só funciona porque|trilhões deles|estão se movendo|agora mesmo.|Salva|e manda pra|quem duvida."""
CH=[];i=0
for c in TXT.split('|'):
    ws=[]
    for w in c.split():
        if w!='-': ws.append((w.replace('~',' '),g(W[i]['start_ms']),g(W[i]['end_ms'])))
        i+=1
    CH.append(ws)
assert i==168,i
CAP=[]
for k,ws in enumerate(CH):
    a=ws[0][1]-.06; e=ws[-1][2]+.35
    if k+1<len(CH): e=min(e,CH[k+1][0][1]-.06)
    CAP.append((a,e,ws))
