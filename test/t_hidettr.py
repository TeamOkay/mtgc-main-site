"""Ticket to Ride is visible only to admins: start list, ongoing, past, and links."""
from harness import *
import time
w=World(); c=Check()
w.docs['admins/u9']={'at':1}
w.docs['games/tt1']={'type':'ticket-to-ride','name':'TtR Live','createdBy':'u1','hostName':'Hana','createdAt':int(time.time()*1000),'lastActive':int(time.time()*1000),'status':'active'}
w.docs['games/tt2']={'type':'ticket-to-ride','name':'TtR Done','createdBy':'u8','hostName':'Hana','createdAt':1,'endedAt':2,'status':'ended','participants':['u8'],'summary':'x'}
for u in ['u8','u9']: w.user(u)
w.pump(1200)
def home(u):
    p=w.pages[u]; return p.inner_text('#typelist'),p.inner_text('#ongoinglist')
t8,o8=home('u8'); t9,o9=home('u9')
c('non-admin: no Ticket to Ride in the start list','Ticket to Ride' not in t8 and 'Rail Rush' in t8,t8[:80])
c('non-admin: live TtR game hidden from Ongoing','TtR Live' not in o8,o8[:80])
c('admin: start list has Ticket to Ride','Ticket to Ride' in t9,t9[:80])
c('admin: TtR game listed','TtR Live' in o9,o9[:80])
w.pages['u8'].goto(w.path+'?u=u8#game=tt2'); w.pages['u8'].wait_for_timeout(1500); w.pump(500)
c('non-admin: results link to a TtR game says not found','no longer exists' in w.pages['u8'].inner_text('#ov').lower(),w.pages['u8'].inner_text('#ov')[:100])
w.pages['u9'].goto(w.path+'?u=u9#game=tt2'); w.pages['u9'].wait_for_timeout(1500); w.pump(500)
c('admin: same link opens it',w.frame('u9') is not None)
print([e for e in w.errors if 'TUNNEL' not in e][:3]); print(f'{c.n-len(c.fail)}/{c.n} passed; failed: {c.fail}'); w.close()
