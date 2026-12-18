import json
from harness import *
w=World(); c=Check()
for u in ['u1','u2']: w.user(u)
AC=host_game(w,'u1','area-claiming','Mapgame','pw1',host='Hana')
def enter(u,pw='pw1'):
    goto_home(w,u); join_from_list(w,u,AC,pw=pw); return w.frame(u)
def tab(f,l): f.click(f'#nav button:has-text("{l}")'); w.pump(250)
def sq(x,y,d): return [[x,y],[x+d,y],[x+d,y+d],[x,y+d],[x,y]]
regs=[{'id':f'r{i}','name':f'R{i}','ring':sq(-79.4+i*0.02,43.6,0.015)} for i in range(1,4)]
w.docs[f'games/{AC}/map/main']={'regions':regs}
f2=enter('u2'); tab(f2,'Teams'); f2.click('#t-teams button:has-text("Join Team 1")'); w.pump(500)
tab(f2,'Map'); w.pump(500)
c('Leaflet loaded',f2.evaluate("typeof L!=='undefined'"))
c('3 region polygons drawn',f2.evaluate("document.querySelectorAll('#lmap path[data-id]').length")==3)
c('map was fitted (zoom set, not world view)',f2.evaluate("LM.getZoom()")>5,f2.evaluate("LM.getZoom()"))
c('tile layer on by default',f2.evaluate("LM.hasLayer(TL)"))
c('attribution shows OpenStreetMap','OpenStreetMap' in f2.inner_text('.leaflet-control-attribution'))
c('failed tiles show the poor-signal note, regions still drawn','could not load' in f2.inner_text('#tilemsg'),f2.inner_text('#tilemsg'))
# click region -> popup, claim
f2.evaluate("LAY.r1.fire('click')"); w.pump(300)
c('click opens popup with area',f2.is_visible('#pop') and 'Area' in f2.inner_text('#pop'),f2.inner_text('#pop')[:80])
# claim colours polygon
w.docs[f'games/{AC}/claims/r2']={'by':'t1','locked':False,'at':1}; w.pump(600)
fo=f2.evaluate("LAY.r2.options.fillColor"),f2.evaluate("LAY.r3.options.fillColor")
c('claimed region coloured, unclaimed neutral',fo[0]!=fo[1],fo)
c('street map: translucent fill',f2.evaluate("LAY.r2.options.fillOpacity")<1)
w.docs[f'games/{AC}/claims/r3']={'by':'t1','locked':True,'at':1}; w.pump(600)
c('locked region has thick border',f2.evaluate("LAY.r3.options.weight")==5)
# battle marker
w.docs[f'games/{AC}/fights/f1']={'region':'r3','regionName':'R3','atk':{'by':'t2','name':'T2','color':'#c00'},'def':{'by':'t1','name':'T1','color':'#00c'},'at':1000,'prepMs':60000,'status':'open','winner':None}
w.pump(800)
c('battle marker (sword) on map',f2.evaluate("document.querySelectorAll('#lmap .fm').length")==1)
# host switch off
fh=enter('u1'); tab(fh,'Host Tools'); fh.uncheck('#smap'); fh.click('#prepgo'); w.pump(800); w.pump(600)
c('setting saved streetMap=false',w.docs[f'games/{AC}/settings/game'].get('streetMap') is False,w.docs.get(f'games/{AC}/settings/game'))
c('player: tiles removed',f2.evaluate("!LM.hasLayer(TL)"))
c('player: opaque regions without street map',f2.evaluate("LAY.r2.options.fillOpacity")==1)
fh.check('#smap'); fh.click('#prepgo'); w.pump(800); w.pump(600)
c('switching back on restores tiles',f2.evaluate("LM.hasLayer(TL)"))
w.close(); print(w.errors[:8]); print(f'{c.n-len(c.fail)}/{c.n} passed; failed:',c.fail)
