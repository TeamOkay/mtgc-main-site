import json
from harness import *
w=World(); c=Check()
for u in ['u1','u2','u4','u7']: w.user(u)
AC=host_game(w,'u1','area-claiming','Downtown Dash','pw1',host='Hana')
def enter(u,pw='pw1'):
    goto_home(w,u); join_from_list(w,u,AC,pw=pw); return w.frame(u)
def tab(f,l): f.click(f'#nav button:has-text("{l}")'); w.pump(250)
def sq(x,y,d): return [[x,y],[x+d,y],[x+d,y+d],[x,y+d],[x,y]]
regs=[{'id':f'r{i}','name':f'R{i}','ring':sq(-79.4+i*0.02,43.6,0.001 if i<=3 else 0.01)} for i in range(1,6)]
w.docs[f'games/{AC}/map/main']={'regions':regs}
f2=enter('u2'); tab(f2,'Teams'); f2.click('#t-teams button:has-text("Join Team 1")'); w.pump(500)
f4=enter('u4'); tab(f4,'Teams'); f4.click('#t-teams button:has-text("Join Team 2")'); w.pump(500)
for r,t in [('r1','t1'),('r2','t1'),('r3','t1'),('r4','t2'),('r5','t2')]: w.docs[f'games/{AC}/claims/{r}']={'by':t,'locked':True,'at':1}
def fight(i,a,d,status,win=None,**k):
    w.docs[f'games/{AC}/fights/f{i}']=dict(region='r1',regionName='R1',atk={'by':a,'name':a,'color':'#c00'},def_={},at=1000+i,prepMs=60000,status=status,**k) if False else dict({'region':'r1','regionName':'R1','atk':{'by':a,'name':a,'color':'#c00'},'def':{'by':d,'name':d,'color':'#00c'},'at':1000+i,'prepMs':60000,'status':status,'winner':win,'endedAt':2000+i},**k)
fight(1,'t1','t2','done','atk'); fight(2,'t1','t2','done','atk'); fight(3,'t1','t2','done','def')
fight(4,'t2','t1','done','atk'); fight(5,'t2','t1','done','def')
fight(6,'t1','t2','cancelled'); fight(7,'t2','t1','open',None,endedAt=None)
w.docs[f'games/{AC}/fights/f7'].pop('winner'); w.docs[f'games/{AC}/fights/f7'].pop('endedAt'); w.docs[f'games/{AC}/fights/f7']['at']=9999999999999
w.pump(1200)
fh=enter('u1'); tab(fh,'Host Tools'); w.pump(300)
c('host sees the area bonus setting',fh.query_selector('#bon') is not None)
fh.fill('#bon','4'); fh.click('#prepgo'); w.pump(600)
c('bonus saved to settings',w.docs[f'games/{AC}/settings/game'].get('areaBonus')==4,w.docs.get(f'games/{AC}/settings/game'))
a=fh.evaluate("()=>S.regions.map(r=>Math.round(r.area))"); print('areas',a)
w.pump(600); lb=f2.inner_text('#lb'); print(lb.replace('\n','|'))
c('leaderboard shows points with the bonus','6 pts' in lb and '3 pts' in lb,lb)
tab(fh,'Host Tools'); fh.click('#eg'); w.pump(250); fh.click('#dlgo'); w.pump(1500); w.pump(600)
G=w.docs[f'games/{AC}']; c('ended with bonus stored',G.get('status')=='ended' and G.get('areaBonus')==4,G.get('areaBonus'))
c('fewer regions can win on the bonus',G['result']['winner']=='t2' and 'won with 6 points' in G['summary'],(G['result']['winner'],G['summary']))
f2=w.frame('u2'); w.pump(800); c('ended banner has Share results',f2.query_selector('#shr') is not None)
f2.click('#shr'); w.pump(300); f2.click('[name=shf][value="0"]'); w.pump(200)
short=f2.input_value('#sht'); print(short); print('---')
L=short.split('\n')
c('short header',L[0].startswith('\U0001F5FA\uFE0F Area Claiming \u00b7 Downtown Dash \u00b7 '),L[0])
c('short: winner is Team 2 with points, regions, area and battle numbers',L[1].startswith('\U0001F3C6 Team 2 \u00b7 6 pts \u00b7 2 regions \u00b7 ') and L[1].endswith('\u2694\uFE0F 3 \u00b7 \U0001F3AF 1 \u00b7 \U0001F6E1\uFE0F 1'),L[1])
c('short: own team starred, other row indented',L[2].startswith('   Team 1 \u2B50 \u00b7 3 pts \u00b7 3 regions') and L[2].endswith('\u2694\uFE0F 3 \u00b7 \U0001F3AF 2 \u00b7 \U0001F6E1\uFE0F 1'),L[2])
c('short: no link','#game=' not in short)
f2.click('[name=shf][value="1"]'); w.pump(200); full=f2.input_value('#sht'); print(full)
c('full: descriptions per team','   \u2694\uFE0F 3 declared \u00b7 2 attacks won \u00b7 1 defense held' in full and '   \u2694\uFE0F 3 declared \u00b7 1 attack won \u00b7 1 defense held \u00b7 1 unfinished' in full,full)
c('full: bonus line','\U0001F3C5 Most area: Team 2 (+4 pts)' in full,full)
c('full: link last',full.rstrip().endswith('#game='+AC))
# attacks won + defenses held = finished battles (6 declared, 1 unfinished, 1 cancelled)
bs=f2.evaluate("()=>battleStats(['t1','t2'])"); sm=lambda k:sum(v[k] for v in bs.values())
c('battle numbers add up: declared = attacks won + defenses held + unfinished (cancelled excluded)',sm('decl')==sm('aw')+sm('dh')+sm('open')==6,bs)
c('each finished battle is exactly one attack won or one defense held',sm('aw')+sm('dh')==5,bs)
# tiebreak on area with no bonus, and a draw
fh.evaluate("()=>{S.game.areaBonus=0}"); 
t=f2.evaluate("()=>{S.game.areaBonus=0;return shareText(true)}"); print(t.split('\n')[1:3])
c('no bonus: winner by regions, no points shown, area decides nothing','pts' not in t and t.split('\n')[1].startswith('\U0001F3C6 Team 1'),t)
d=f2.evaluate("()=>{S.game.areaBonus=2;S.game.result.teams[0].regions=2;S.game.result.teams[1].regions=2;S.game.result.teams[0].area=5;S.game.result.teams[1].area=5;return shareText(false)}"); print(d)
c('level on everything is a draw','\U0001F91D' in d and '\U0001F3C6' not in d,d)
tb=f2.evaluate("()=>{S.game.areaBonus=0;S.game.result.teams[0].regions=2;S.game.result.teams[1].regions=2;S.game.result.teams[0].area=5;S.game.result.teams[1].area=9;return shareText(true)}")
c('level on regions: area decides, shown','\u2696\uFE0F Level on regions; won on area' in tb,tb)
# visitor opens the link
w.pages['u7'].goto(w.path+f'?u=u7#game={AC}'); w.pages['u7'].wait_for_timeout(1800); w.pump(800)
f7=w.frame('u7'); c('non-player opens the results link',f7 is not None and f7.query_selector('#shr') is not None)
if f7:
    f7.click('#shr'); w.pump(300); t7=f7.input_value('#sht'); c('visitor: no star, same numbers','\u2B50' not in t7 and '6 pts' in t7,t7)
c('...not added to the game',not any(k.endswith('/u7') for k in w.docs if k.startswith(f'games/{AC}/')))
print([e for e in w.errors if 'TUNNEL' not in e][:4])
print(f'{c.n-len(c.fail)}/{c.n} passed; failed: {c.fail}')
w.close()
