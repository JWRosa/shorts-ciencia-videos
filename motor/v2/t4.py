import json
W=json.load(open('../magos/w.json'))['words']
CUT=[0,3.75,9.6,17.9,24.85,35.75,42.1,47.0,57.7,65.55];OFF=[.3,.5,.7,.9,1.1,1.4,1.6,1.8,2.1];END=69.0
def g(ms):
    s=ms/1000
    for i in range(9):
        if s<CUT[i+1]:return s+OFF[i]
TXT="""E se os|três reis magos|não fossem três,|nem reis?|A Bíblia não diz|quantos eram.|Não diz|os nomes.|E nunca chama|nenhum deles|de rei.|O número três|veio dos presentes:|ouro,|incenso|e mirra.|No Oriente,|algumas tradições|falavam em|doze magos.|E Melchior,|Gaspar|e Baltazar?|Esses nomes|só aparecem|em textos escritos|uns 500 anos|depois.|Então,|quem eram eles?|A pista está|na palavra mago.|Na Pérsia,|atual Irã,|os magos eram|sacerdotes,|que interpretavam|sonhos|e estudavam|as estrelas.|Na arte cristã|mais antiga,|eles usam gorros|e roupas|do Oriente.|Nada de coroas.|Outros estudiosos|apontam para|a Arábia,|a terra do incenso|e da mirra.|E ainda tem|um mistério.|Na catedral|de Colônia,|na Alemanha,|um relicário|de ouro|guarda ossos que,|segundo a tradição,|são deles.|Ninguém|conseguiu provar.|Talvez a gente|nunca saiba|quem eles foram.|Mas sabe|o que fizeram:|viram uma luz|no céu,|e tiveram coragem|de seguir."""
CH=[];i=0
for c in TXT.split('|'):
    ws=[]
    for w in c.split():ws.append((w,g(W[i]['start_ms']),g(W[i]['end_ms'])));i+=1
    CH.append(ws)
assert i==len(W),(i,len(W))
CAP=[]
for k,ws in enumerate(CH):
    a=ws[0][1]-.06;e=ws[-1][2]+.35
    if k+1<len(CH):e=min(e,CH[k+1][0][1]-.06)
    if a>3.9:CAP.append((a,e,ws))
