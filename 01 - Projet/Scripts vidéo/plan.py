# plan.py : déroulé commun à l'image et au son. Durées calées sur les temps de la musique.
# plan : (prise, début, durée, zoom, décalage y, transition d'entrée, secousses, texte EN, texte FR, hauteur, taille EN, taille FR, volume du jeu)
P={}
P['ciel']=dict(bpm=120,plans=[
 ('cmet',22.6,2.0,1,0,'debut',[],('THE SKY','IS FALLING'),('LE CIEL','TOMBE'),.82,128,140,.9),
 ('cmet',4.5,2.0,1,0,'zoom',[1.0],('METEORS','EVERYWHERE'),('DES MÉTÉORES','PARTOUT'),.82,116,108,1),
 ('cdieu',0.0,4.0,1,0,'flash',[.1,1.5],('THEN SOMEONE','SHOWS UP'),('PUIS QUELQU\'UN','ARRIVE'),.30,102,98,.9),
 ('cdieu',14.6,2.0,1,0,'zoom',[1.2],('BIGGER THAN','THE ARENA'),('PLUS GRAND','QUE L\'ARÈNE'),.86,108,108,.9),
 ('cjuge',18.3,2.0,1.06,0,'fouet',[],None,None,0,0,0,.9),
 ('ccorr',4.6,3.0,1,0,'fouet',[.35,1.5],('THE WHOLE MAP','CHANGES'),('TOUTE LA MAP','CHANGE'),.86,102,104,1)],
 fin=('cmet',25.4,3.0,('READY FOR','THE NEXT ONE?'),('PRÊT POUR','LE PROCHAIN ?')))
P['golem']=dict(bpm=150,plans=[
 ('cgo2',26.7,1.6,1,0,'debut',[1.0],('CAN YOU','BEAT THIS?'),('TU PEUX','LE BATTRE ?'),.86,124,122,1),
 ('cgo1',12.8,3.2,1,0,'flash',[2.4],('IT DROPS','FROM THE SKY'),('IL TOMBE','DU CIEL'),.29,108,120,1),
 ('cgo1',17.0,2.4,1,0,'zoom',[],('HIT','HARD'),('FRAPPE','FORT'),.87,134,130,1),
 ('cgo2',19.2,1.6,1,0,'fouet',[.6],('JUMP,','DODGE'),('SAUTE,','ESQUIVE'),.87,130,126,1),
 ('cgo2',9.4,2.4,1,0,'zoom',[1.4],('ULTIMATE!',),('ULTIME !',),.86,150,156,1),
 ('cgo3',2.2,2.4,1,0,'fouet',[.6],None,None,0,0,0,1),
 ('cgo3',5.3,1.6,1,0,'flash',[],('YOU','DID IT'),('TU L\'AS','EU'),.86,134,130,1),
 ('cgo3',14.8,3.6,1,0,'zoom',[],('AND YOU WIN','AN EGG'),('ET TU GAGNES','UN ŒUF'),.88,108,102,1)],
 fin=('cgo1',.6,2.8,('WHO ARE YOU','BRINGING?'),('TU VIENS','AVEC QUI ?')))
b=32/30
P['loutre']=dict(bpm=112.5,plans=[
 ('loutreA',4.4,2*b,1,0,'debut',[],("YOU CAN'T",'BUY ME'),('TU NE PEUX','PAS M\'ACHETER'),.30,128,106,0),
 ('loutreA',5.95,2*b,1.3,-270,'zoom',[],("I'M NOT IN",'ANY EGG'),('JE NE SUIS','DANS AUCUN ŒUF'),.30,116,100,0),
 ('loutreA',.2,2*b,1,0,'fouet',[],('SO HOW DO','YOU GET ME?'),('ALORS, COMMENT','M\'AVOIR ?'),.30,108,96,0),
 ('cgo1',22.0,b,1,0,'fouet',[],None,None,0,0,0,0),
 ('loutreC',11.8,2*b,1,0,'fouet',[],('DAY 1','JUST PLAY'),('JOUR 1','JOUE'),.84,122,132,0),
 ('loutreC',(1.2,6.6),2.5*b,2.05,0,'flash',[],('DAY 2',"I'M YOURS"),('JOUR 2','JE SUIS À TOI'),.88,122,112,0),
 ('loutreB',8.0,2*b,1,0,'zoom',[],('I FOLLOW YOU','EVERYWHERE'),('JE TE SUIS','PARTOUT'),.85,106,114,0)],
 fin=('loutreB',13.2,3*b,('SEE YOU','TOMORROW?'),('À DEMAIN ?',)))
def total(n): return sum(p[2] for p in P[n]['plans'])+P[n]['fin'][2]
