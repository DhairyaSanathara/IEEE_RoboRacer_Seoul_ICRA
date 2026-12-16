from data5 import *
# Sd 16 Dec: remove old #6, 11, 33, 36, 40, 41, 42, 44, 45; his attached file also drops #8 (fan) and #39 (iron); drive battery qty 1
OLD={n:x['item'] for n,x in enumerate(IN,1)}
DROP_MSG=[6,11,33,36,40,41,42,44,45]; DROP_FILE=[8,39]
REMOVED=[(n,OLD[n]) for n in sorted(DROP_MSG+DROP_FILE)]
IN[:]=[x for n,x in enumerate(IN,1) if n not in DROP_MSG+DROP_FILE]
for x in IN:
    if x['item'].startswith('Bonka 3S'): x['q']=1; x['why']='Drive battery: buy 1, check fit in the battery bay, then 3 more from the buffer'
UK.append(dict(g='Tools',code='FAST615',item='Fastrax Team Tools metric set: hex drivers 1.5 / 2.0 / 2.5 / 3.0 mm + Phillips + slotted screwdrivers',q=1,p=20.89,link='https://wheelspinmodels.co.uk/i/fastrax-team-tools-metric-set-1.5-2.0-2.5-3.0mm-72478/',why='Hex + screw tool set for tight spots'))
BUFFER=25000
if __name__=='__main__':
    for r in REMOVED: print('removed',r)
    t=totals(); net=t['uk_inr']+t['fl_inr']+t['india']; print(t,'net',net,len(UK),len(IN))
    import json; json.dump([x['link'] for x in IN if x['link']],open('links.json','w'))
