"""Debt rule: host switch (off by default, locked at start), toll maths in fold(), negative balances, and the station-panel button."""
from harness import *
w=World(); c=Check()
for u in ['u1','u2','u3']: w.user(u)
gid=host_game(w,'u1','rail-rush','Debt','pw1',host='Hana',city='boston')
for u in ['u2','u3']: join_from_list(w,u,gid,pw='pw1'); w.pump(300)
fr={u:w.frame(u) for u in ['u1','u2','u3']}; fh=fr['u1']
def tab(f,l): f.click(f'#nav button:has-text("{l}")'); w.pump(250)
for u,(n,t) in {'u2':('Ann','A'),'u3':('Ben','B')}.items(): tab(fr[u],'Teams'); fr[u].fill('#pn',n); fr[u].click('#j'+t); w.pump(400)
ids=fh.evaluate("NET.regions.map(r=>r.id)"); S1,S2=ids[0],ids[1]
G=lambda:w.docs[f'games/{gid}']
# ---- switch
tab(fh,'Host'); c('debt is off by default',not G().get('debtOn') and not fh.is_checked('#don'))
fh.click('#don'); w.pump(500); c('host can switch debt on before the start',G().get('debtOn') is True,G().get('debtOn'))
# ---- the maths, on made-up logs
def run(evs):
    out=[{'id':f'e{i:03d}','at':1000+i,**e} for i,e in enumerate([{'type':'start','by':'u1'}]+evs)]
    return fh.evaluate("(evs)=>{const b=fold(evs);return {bal:{A:b.bal.A,B:b.bal.B},lead:b.lead,tolls:b.log.filter(x=>x.type==='toll')}}",out)
g=lambda t,n:{'type':'grant','team':t,'n':n}
sp=lambda t,s,n:{'type':'spend','team':t,'station':s,'n':n}
tl=lambda t,s:{'type':'toll','team':t,'station':s,'by':'u2'}
r=run([tl('A',S1)]); c('neutral station: owe 1, station unchanged',r['bal']['A']==-1 and S1 not in r['lead'],r)
r=run([g('B',5),sp('B',S1,5),tl('A',S1)]); c('rival leads by 5, no coins: owe 6, rival paid 5, 1 to nobody',r['bal']['A']==-6 and r['bal']['B']==5 and r['lead'][S1]=={'t':'B','n':5},r)
r=run([g('B',5),sp('B',S1,5),g('A',2),tl('A',S1)]); c('2 coins vs lead 5: coins go in (lead 3), owe 4, rival paid 3',r['bal']['A']==-4 and r['bal']['B']==3 and r['lead'][S1]=={'t':'B','n':3},r)
r=run([g('B',2),sp('B',S1,2),g('A',2),tl('A',S1)]); c('coins equal the lead: station goes neutral, owe 1 to nobody',r['bal']['A']==-1 and r['bal']['B']==0 and S1 not in r['lead'],r)
r=run([g('B',5),sp('B',S1,5),g('A',6),tl('A',S1)]); c('team that can afford the price is not charged',r['bal']['A']==6 and r['bal']['B']==0,r)
r=run([g('A',5),sp('A',S1,5),tl('A',S1)]); c('own station is free',r['bal']['A']==0 and not r['tolls'],r)
r=run([tl('A',S1),tl('A',S2)]); c('each pass is charged, debt keeps growing',r['bal']['A']==-2,r)
r=run([tl('A',S1),g('A',5)]); c('host +5 on -1 gives +4',r['bal']['A']==4,r)
r=run([tl('A',S1),g('A',-5)]); c('host -5 on a negative balance changes nothing',r['bal']['A']==-1,r)
r=run([g('A',3),g('A',-5)]); c('host removal still stops at 0',r['bal']['A']==0,r)
r=run([tl('A',S1),sp('A',S1,1)]); c('a team in debt cannot place coins',S1 not in r['lead'] and r['bal']['A']==-1,r)
# negative balance and challenges: multiplier / steal pay 0 from a negative balance
def chal(kind,team,rew):
    return fh.evaluate("([evs])=>{const b=fold(evs);return {A:b.bal.A,B:b.bal.B}}",[[{'id':f'e{i:03d}','at':1000+i,**e} for i,e in enumerate([{'type':'start','by':'u1'},tl('A',S1),tl('A',S2),{'type':'spawn','trig':'e000','picks':[{'c':'x','title':'T','locs':[ids[3]]}]},{'type':'complete','team':team,'chal':'x','kind':kind,'reward':rew,'title':'T'}])]])
r=chal('multiplier','A',50); c('multiplier on a negative balance adds nothing',r['A']==-2,r)
r=chal('steal','B',50); c('steal from a team in debt takes nothing',r['A']==-2 and r['B']==0,r)
# ---- end to end: start, B takes S1, A has no coins and presses the debt button
tab(fh,'Host'); fh.click('#sg2'); w.pump(300); fh.click('#ac-y'); w.pump(3500)
c('switch locked once the game has started',fh.is_disabled('#don') and 'fixed' in fh.inner_text('#donm'))
ev=lambda e:w.docs.__setitem__(f'games/{gid}/events/z{len([k for k in w.docs if "/events/z" in k]):03d}',{'at':int(__import__('time').time()*1000)+len(w.docs),**e})
ev({'type':'grant','team':'B','n':8,'by':'u1'}); ev({'type':'spend','team':'B','station':S1,'n':4,'by':'u3'}); w.pump(1500)
f2=fr['u2']; tab(f2,'Map'); f2.evaluate(f"(()=>{{S.amt=null;S.sel='{S1}';paint();renderPop()}})()")
w.pump(500)
print(f2.inner_text('#ps-spend')[:300].replace('\n','|'))
c('player with no coins sees the debt option with its price',f2.query_selector('#dbt') is not None and 'owe 5' in f2.inner_text('#ps-spend') and 'balance goes to -5' in f2.inner_text('#ps-spend'),f2.inner_text('#ps-spend')[:300])
f2.click('#dbt'); f2.click('#dbt'); w.pump(1500)
b=f2.evaluate("({A:S.board.bal.A,B:S.board.bal.B,l:S.board.lead['%s']})"%S1)
c('pressing it twice records the toll: A -5, B +4, station lead stays 4',b['A']==-5 and b['B']==8-4+4 and b['l']['n']==4,b)
tab(f2,'Log'); w.pump(300); txt=f2.inner_text('#log') if f2.query_selector('#log') else f2.inner_text('body')
c('log mentions the pass on debt','on debt' in txt,txt[:200])
print([e for e in w.errors if 'TUNNEL' not in e][:4]); print(f'{c.n-len(c.fail)}/{c.n} passed; failed: {c.fail}'); w.close()
