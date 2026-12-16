from data4 import *
# ---- Audit round (15 Dec evening): independent first-principles review ----
AUD=[]
for r in UK:
    if r['code']=='FAST632': r['q']=1
    if r['code']=='TRX1654R':
        r.update(code='TRX1654',item='12 mm hex wheel hubs (2) / stub axle pins (2)',p=2.33,link='https://wheelspinmodels.co.uk/i/traxxas-12mm-hex-wheel-hubs-2-stub-axle-pins-2-443/',why='Wheel hex rounds out')
    if r['code']=='TRX3944X': r['item']='Pinion 14T, 32P, hardened (Velineon 3 mm shaft; VERIFY bore on arrival)'
    if r['code']=='TRX3945X': r['item']='Pinion 15T, 32P, hardened (stock size; VERIFY bore on arrival)'
UK+=[dict(g='Race-day box',code='RDNAC010140',item='Radient 12 AWG silicone wire, 680 strand, 1.2 m red + black',q=1,p=6.26,link='https://wheelspinmodels.co.uk/i/radient-silicone-wire-12awg-680-strand-4ft-320866/',why='Battery leads, 60-90 A path'),
     dict(g='Race-day box',code='SCH-MK2980M',item='XT60 male plugs (4)',q=1,p=1.89,link='https://wheelspinmodels.co.uk/i/xt60-male-only-plugs-4pcs-304216/',why='VESC battery lead plug'),
     dict(g='Race-day box',code='SCH-MK2980F',item='XT60 female plugs (4)',q=1,p=1.89,link='https://wheelspinmodels.co.uk/i/xt60-plug-female-only-4pcs-304215/',why='Spare pack-side plugs'),
     dict(g='Race-day box',code='OL-3257',item='Overlander Traxxas female to XT60 male adapter',q=1,p=1.70,link='https://wheelspinmodels.co.uk/i/overlander-traxxas-female-to-xt60-male-305458/',why='Fallback stock ESC on our packs')]
order=["Car","Tyres","Crash spares","Driveline / wear","Race-day box","Tools"]
UK.sort(key=lambda r:order.index(r['g']))
FL[0].update(item='Flipsky FSESC 6.7 PRO (VESC 6), aluminium case + built-in anti-spark switch (300 A), 8-60 V, 60 A cont / 150 A burst; includes 12 AWG motor wires + micro-USB cable',usd=107.0,why='Torque limit, telemetry, anti-spark power switch')
AUD+=["VESC changed to the version with the built-in anti-spark switch (US$107 instead of 94): it switches the drive power up to 300 A, so the separate XT90-S key and the two XT90-XT60 adapters are removed",
      "Kill relay is now wired into the VESC switch's low-current control loop, not in series with the 60-90 A drive current (a 10 A relay there would weld shut)",
      "Added 12 AWG silicone wire and XT60 plugs (Wheelspin): the only wire was 17 AWG, too thin for the drive path",
      "Added Traxxas-to-XT60 adapter so the stock ESC (fallback) can run on our packs",
      "Fuses changed from 7.5 A to 5 A: compute feed draws about 2 A, servo UBEC input about 3.7 A peak",
      "Second XT60/JST lead: one stays on the car, one is the charge lead for the JST compute packs",
      "Jetson Nano 40 mm fan added (skip if the team's Nano already has one); 4 battery straps added",
      "Wheel hubs: TRX1654 (on the official 68277-4 parts list) replaces TRX1654R; 7 mm driver 2 -> 1; 5 V buck converter 2 -> 1"]
IN[:]=[x for x in IN if not (x['item'].startswith('Amass XT90-S') or x['item'].startswith('XT90 male to XT60'))]
for x in IN:
    if x['item'].startswith('Littelfuse 7.5 A'):
        x.update(item='Littelfuse 5 A blade fuse 0287005 (2 + 2 spare)',p=14,link='https://robu.in/product/0287005-pxcn-littlefuse-32v-1ka-blade-fuse-5a-automotive-fuses-rohs/',why='Fuse compute + servo feeds')
    if x['item'].startswith('SafeConnect XT60 pair'): x['q']=2; x['why']='Compute pack to Bosch board + charge lead'
    if x['item'].startswith('5V 5A step-down'): x['q']=1; x['item']='5V 5A step-down buck converter (spare 5 V rail)'
    if x['item'].startswith('10A RC relay'): x['why']='Kill chain layer 3 (opens VESC switch loop)'
k=[i for i,x in enumerate(IN) if x['item'].startswith('LiPo cell checker')][0]+1
IN[k:k]=[dict(g='Power / safety',item='Pro-Range 30 cm LiPo battery strap',q=4,p=56,seller='Robu.in',link='https://robu.in/product/pro-range-30cm-lipo-battery-strap-belt-reusable-cable-tie-wrap/',why='Hold packs + boards down',local=False),
         dict(g='Sensors / compute',item='DC 5 V 4020 cooling fan for Jetson Nano',q=1,p=189,seller='Robu.in',link='https://robu.in/product/dc-5v-4020-cooling-fan-for-jetson-nano/',why='Stops Jetson thermal throttling',local=False)]
ordI=["Sensors / compute","Power / safety","Mounts / hardware","Tools / consumables"]
IN.sort(key=lambda r:(r['local'],ordI.index(r['g'])))
# planned first uses of the Rs 35,000 spare budget (estimates)
SPARE_PLAN=[("2nd SkyRC T100 charger (6 packs take about 3.7 h on one charger)",4959,"Robu price 15 Dec"),
            ("3 more LiPo guard bags (one per pack for flights)",993,"Robu price 15 Dec"),
            ("Spare FlySky FS-iA10B receiver (single point of failure in the kill chain)",2500,"ESTIMATE"),
            ("Short USB-C to USB-A 3.x cables for the D435i (0.3-0.5 m)",2400,"ESTIMATE"),
            ("Low-profile 3S packs if the Bonka hard case does not fit the battery bay",0,"only if needed")]
if __name__=='__main__':
    t=totals(); net=t['uk_inr']+t['fl_inr']+t['india']; print(t,'net',net,'under',200000-net,len(UK),sum(r['q'] for r in UK),round(t['uk_vat'],2),len(IN))
for x in IN:
    if x['item'].startswith('M3 stainless nyloc'): x['q']=1; x['item']='M3 stainless nyloc nuts (10 pcs) (assorted kit has more)'
    if x['item'].startswith('Pro-Range 30 cm'): x['q']=3
    if x['item'].startswith('Female-female jumper'): x['q']=1
    if x['item'].startswith('WS2812B'): x['q']=1; x['item']='WS2812B 4x4 RGB LED module (status light; driven open-drain with 1 kΩ pull-up to 5 V)'
AUD.append("To stay under Rs 2,00,000: M3 nyloc packs 2 -> 1, battery straps 4 -> 3, jumper-wire packs 2 -> 1, status LED spare removed")
if __name__=='__main__':
    t=totals(); net=t['uk_inr']+t['fl_inr']+t['india']; print('FINAL',net,200000-net)
IN[:]=[x for x in IN if not x['item'].startswith('5V 5A step-down')]
AUD.append("5 V buck converter removed: the VESC itself has a 5 V / 1.5 A output that can power the STM32 and sensors if the Bosch board fails")
if __name__=='__main__':
    t=totals(); net=t['uk_inr']+t['fl_inr']+t['india']; print('FINAL2',net,200000-net,len(IN))
