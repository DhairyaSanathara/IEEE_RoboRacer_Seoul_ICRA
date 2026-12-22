from data2 import *
CUT=[("UK","TRX2075X spare steering servo",5066,"Servo gear set TRX2072X (already listed) repairs the usual failure, stripped gears"),
     ("UK","TRX6788 spare front differential",3436,"Diff gear set TRX6882X + gaskets TRX5381 (listed) rebuild the diff"),
     ("UK","TRX6851R steel CV front shafts",5231,"CV rebuild kit TRX6757 + pins TRX9059X + stub axles (listed) repair them"),
     ("UK","TRX3655X suspension arms: 4 pairs -> 3 pairs",1171,"3 pairs = 6 arms is still 1.5 full corner sets"),
     ("India","2nd SkyRC T100 charger",4959,"One dual charger charges 2 packs at once; the Rs 35,000 spare budget covers a replacement"),
     ("VESC","2nd Flipsky VESC",8657,"Sd: one VESC is enough; the car's stock VXL-3s ESC is the fallback")]
UK[:]=[r for r in UK if r['code'] not in ('TRX2075X','TRX6788','TRX6851R')]
for r in UK:
    if r['code']=='TRX3655X': r['q']=3; r['why']="Most-broken crash part: 6 arms"
for x in IN:
    if x['item'].startswith('SkyRC T100'): x['q']=1; x['why']="Charges 2 packs at once"
SPARE=35000
if __name__=='__main__':
    t=totals(); net=t['uk_inr']+t['fl_inr']+t['india']; print(t,'net',net,'under',200000-net, len(UK), sum(r['q'] for r in UK), round(t['uk_vat'],2), len(IN))
