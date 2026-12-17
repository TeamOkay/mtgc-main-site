"""Share results: short/full text for an ended Rail Rush game, and the #game= link for non-players."""
from harness import *
import time
w=World(); c=Check()
US=['u1','u2','u3','u7','u9']
for u in US: w.user(u)
gid=host_game(w,'u1','rail-rush','Share Test','pw1',host='Hana',city='boston')
for u in ['u2','u3']: join_from_list(w,u,gid,pw='pw1'); w.pump(300)
fh,f2,f3=w.frame('u1'),w.frame('u2'),w.frame('u3')
def tab(f,l): f.click(f'#nav button:has-text("{l}")'); w.pump(250)
tab(f2,'Teams'); f2.fill('#pn','Ann'); f2.click('#jA'); w.pump(400)
tab(f3,'Teams'); f3.fill('#pn','Ben'); f3.click('#jB'); w.pump(400)
ids=fh.evaluate("NET.regions.map(r=>r.id)")
for i in range(4): w.docs[f'games/{gid}/challenges/c{i}']={'title':f'Chal {i}','description':'','type':'standard','reward':10,'loc':ids[i*5:i*5+3],'locText':'','anywhere':False,'order':i}
w.pump(500); tab(fh,'Host'); fh.click('#sg2'); w.pump(300); fh.click('#ac-y'); w.pump(3500)
for _ in range(20):
    if len(fh.evaluate("Object.keys(S.board.live)"))>=3: break
    w.pump(500)
live=fh.evaluate("Object.keys(S.board.live)"); c('challenges are live',len(live)>=3,live)
now=fh.evaluate("Date.now()"); n=[0]
def ev(**d):
    n[0]+=1; d.update(by='u1',at=now+n[0]*5); w.docs[f'games/{gid}/events/z{n[0]:03d}']=d
ev(type='grant',team='A',n=60); ev(type='grant',team='B',n=60)
S1,S2,S3=ids[30],ids[31],ids[32]
ev(type='spend',team='A',station=S1,n=2)   # A leads S1
ev(type='spend',team='B',station=S1,n=3)   # B takes S1  -> lead change 1
ev(type='spend',team='A',station=S1,n=5)   # A takes it back -> lead change 2
ev(type='spend',team='A',station=S2,n=4); ev(type='spend',team='B',station=S3,n=1)
t0=fh.evaluate("S.board.live[%r]&&1"%live[0])
ev(type='complete',team='A',chal=live[0],title='Chal',kind='standard',reward=10)
ev(type='complete',team='A',chal=live[1],title='Chal',kind='standard',reward=10)
ev(type='fail',team='B',chal=live[1],title='Chal')
ev(type='fail',team='B',chal=live[2],title='Chal')
w.pump(1500)
# end the game
tab(fh,'Host'); fh.click('#eg'); w.pump(300); fh.click('#ac-y'); w.pump(2500)
G=w.docs[f'games/{gid}']; c('game ended',G.get('status')=='ended',G.get('status'))
w.pump(800)
tab(f2,'Map') ; w.pump(300)
c('ended banner has a Share results button',f2.query_selector('#shr') is not None)
f2.click('#shr'); w.pump(300)
f2.click('[name=shf][value="0"]'); w.pump(200)
short=f2.input_value('#sht'); print(short); print('----')
c('short: header with game, map and date',short.startswith('\U0001F687 Rail Rush \u00b7 Boston \u00b7 '))
c('short: winner row has trophy and the sharer star',any(l.startswith('\U0001F3C6 Team A \u2B50 \u00b7 ') for l in short.split('\n')) or any(l.startswith('   Team A \u2B50 \u00b7 ') for l in short.split('\n')),short)
c('short: has lead changes line','\U0001F504 3 lead changes' in short,short)
c('short: no link, no challenge stats','#game=' not in short and '\u2705' not in short)
f2.click('[name=shf][value="1"]'); w.pump(200)
full=f2.input_value('#sht'); print(full)
c('full: challenges as completed/attempted for each team','\u2705 2/2' in full and '\u2705 0/1' in full,full)
c('full: coins earned shown','\U0001FA99 20 earned' in full and '\U0001FA99 0 earned' in full,full)
c('full: link to the game at the bottom',full.rstrip().endswith('#game='+gid),full[-80:])
# the other team's player sees the star on their own team
tab(f3,'Map'); w.pump(300); f3.click('#shr'); w.pump(300)
t3=f3.input_value('#sht'); c('star follows the sharer (Team B player)',any('Team B \u2B50' in l for l in t3.split('\n')) and 'Team A \u2B50' not in t3,t3)
# a visitor who never played opens the link
w.pages['u7'].goto(w.path+f'?u=u7#game={gid}'); w.pages['u7'].wait_for_timeout(1500); w.pump(800)
f7=w.frame('u7'); c('non-player opens the results through the link',f7 is not None and f7.evaluate("typeof S!=='undefined'&&cur().id===S.gid"),None)
c('...without a password and without being added',not any(k.endswith('/u7') for k in w.docs if k.startswith(f'games/{gid}/')))
f7.click('#nav button:has-text("Map")'); w.pump(300); c('visitor sees the banner and can share, with no star',f7.query_selector('#shr') is not None)
f7.click('#shr'); w.pump(300); t7=f7.input_value('#sht'); c('no star for a non-player','\u2B50' not in t7,t7)
# a game that has not ended does not open from a link
gid2=host_game(w,'u9','rail-rush','Live One','pw1',host='Hana',city='boston'); w.pump(500)
w.pages['u7'].goto(w.path+f'?u=u7#game={gid2}'); w.pages['u7'].wait_for_timeout(1500); w.pump(500)
c('an unfinished game shows a notice instead','not ended yet' in w.pages['u7'].inner_text('#ov').lower() or 'has not ended' in w.pages['u7'].inner_text('#ov').lower(),w.pages['u7'].inner_text('#ov')[:100])
# lead-change rules, on made-up logs (sc = station counts after each placement)
def lcs(seq,win):
    log=[{'type':'spend','sc':{'A':a,'B':b}} for a,b in seq]
    return f2.evaluate("([l,w])=>resultStats(l,{winner:w}).lc",[log,win])
c('first placement is a lead change',lcs([(1,0)],'A')==1,lcs([(1,0)],'A'))
c('A>tie>A is not a change',lcs([(1,0),(1,1),(2,1)],'A')==1)
c('A>tie>B is a change',lcs([(1,0),(1,1),(1,2)],'B')==2)
c('A ahead then level at the end: tiebreak for A is no change',lcs([(1,0),(1,1)],'A')==1)
c('A ahead then level at the end: tiebreak for B is a change',lcs([(1,0),(1,1)],'B')==2)
c('level at the end and drawn: no change',lcs([(1,0),(1,1)],'draw')==1)
c('A>B>A counts each handover',lcs([(1,0),(1,2),(3,2)],'A')==3)
print([e for e in w.errors if 'TUNNEL' not in e][:3])
print(f'{c.n-len(c.fail)}/{c.n} passed; failed: {c.fail}')
w.close()
