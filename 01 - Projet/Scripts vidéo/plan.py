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
# bande-annonce horizontale : 'large' = 1920 x 1080 ; txt = nombre de plans couverts par un texte ; lum = (luminosité, contraste) d'un plan
P['annonce']=dict(bpm=120,large=True,txt={19:6},lum={15:(8,10),16:(26,22),17:(5,8),18:(5,8)},plans=[
 ('golem',4.5,2.0,1,0,'debut',[1.45],('THIS IS WHERE',"YOU'RE GOING"),('VOILÀ OÙ','TU VAS'),.15,112,112,1),
 ('marteau',2.9,2.0,1,0,'zoom',[.75],None,None,0,0,0,1),
 ('ile',.3,2.0,1,0,'flash',[],('THIS IS WHERE','YOU START'),('VOILÀ OÙ','TU COMMENCES'),.15,112,112,.6),
 ('ile',2.3,4.0,1,0,'suite',[],('BUILD IT','PIECE BY PIECE'),('CONSTRUIS-LA','PIÈCE PAR PIÈCE'),.15,112,108,.8),
 ('ile',6.3,2.0,1,0,'suite',[],None,None,0,0,0,.8),
 ('ile',9.2,2.0,1.12,0,'zoom',[],('MAKE IT','HUGE'),('FAIS-LA','GRANDIR'),.15,124,120,.8),
 ('plans',.3,2.0,1,0,'fouet',[],('MACHINES WORK','FOR YOU'),('LES MACHINES','BOSSENT POUR TOI'),.15,108,104,.6),
 ('plans',5.0,2.0,1,0,'fouet',[],None,None,0,0,0,.6),
 ('oeufs',1.1,2.0,1.35,0,'zoom',[],('HATCH','EGGS'),('FAIS ÉCLORE','DES ŒUFS'),.12,112,108,1),
 ('oeufs',3.1,2.0,1.35,0,'suite',[],None,None,0,0,0,1),
 ('oeufs',17.25,2.0,1.35,0,'fouet',[1.0],None,None,0,0,0,1),
 ('parade',1.0,4.0,1,0,'fouet',[],('PETS FOLLOW YOU','EVERYWHERE'),('TES PETS TE','SUIVENT PARTOUT'),.15,108,104,.5),
 ('epee',2.3,2.0,1,0,'zoom',[.95],('PICK','YOUR WEAPON'),('CHOISIS','TON ARME'),.15,112,112,1),
 ('golem2',17.95,4.0,1,0,'flash',[2.2],('THE CLOUD GOLEM','DROPS IN'),('LE GOLEM DES NUAGES','DÉBARQUE'),.15,108,100,1),
 ('golem',.7,2.0,1,0,'zoom',[.4],('TEAM UP','AND HIT BACK'),('À PLUSIEURS,','FRAPPEZ FORT'),.15,108,104,1),
 ('geant',3.0,2.0,1.1,0,'fouet',[],('THEN THE SKY','CHANGES'),('PUIS LE CIEL','CHANGE'),.15,108,108,.9),
 ('geant',14.4,2.0,1.15,-40,'flash',[],None,None,0,0,0,.9),
 ('meteores',14.5,2.0,1,0,'fouet',[.75,1.7],('EVENTS SHAKE','THE WHOLE MAP'),('LES ÉVÉNEMENTS','SECOUENT LA MAP'),.80,108,104,1),
 ('meteores',16.5,2.0,1,0,'suite',[1.6],None,None,0,0,0,1),
 ('terres',.9,1.0,1,0,'flash',[],('REBIRTH UNLOCKS','SIX NEW LANDS'),('LE REBIRTH OUVRE','SIX TERRES'),.15,108,104,.4),
 ('terres',3.3,1.0,1,0,'fouet',[],None,None,0,0,0,.4),
 ('terres',5.7,1.0,1,0,'fouet',[],None,None,0,0,0,.4),
 ('terres',8.1,1.0,1,0,'fouet',[],None,None,0,0,0,.4),
 ('terres',10.5,1.0,1,0,'fouet',[],None,None,0,0,0,.4),
 ('terres',12.9,1.0,1,0,'fouet',[],None,None,0,0,0,.4),
 ('terres',16.2,4.0,1,0,'flash',[],('ALL OF THIS','CAN BE YOURS'),('TOUT ÇA','PEUT ÊTRE À TOI'),.15,112,108,.4)],
 fin=('plans',10.6,4.0,('YOUR ISLAND','IS WAITING'),('TON ÎLE','T\'ATTEND')))
def total(n): return sum(p[2] for p in P[n]['plans'])+P[n]['fin'][2]
