from data3 import *
# Fitment fix (official 68277-4 parts list): Ultimate driveline = steel-splined CV; 6854X/6853X/6828X are not in its list.
UK[:]=[r for r in UK if r['code'] not in ('TRX6854X','TRX6853X','TRX6828X','TRX1834')]
i=[k for k,r in enumerate(UK) if r['code']=='TRX6757'][0]
UK[i:i]=[dict(g="Driveline / wear",code="TRX6754",item="Stub axle, front, steel-splined constant-velocity (1)",q=1,p=8.79,link="https://wheelspinmodels.co.uk/i/traxxas-stub-axle-front-steelsplined-207604/",why="Front axle breaks in crashes"),
         dict(g="Driveline / wear",code="TRX6753",item="Stub axle, rear, steel-splined constant-velocity (1)",q=1,p=8.79,link="https://wheelspinmodels.co.uk/i/traxxas-stub-axle-rear-steelsplined-207603/",why="Rear axle breaks in crashes")]
for r in UK:
    if r['code']=='TRX3944X': r['item']="Pinion 14T, 32P, hardened, 3.2 mm shaft"
CUT+= [("UK","TRX1834 body clips x2",562,"The Ultimate body is clipless (latches TRX6966/6967 are listed)"),
       ("UK","TRX6828X output yokes",567,"Not an Ultimate part: its CV driveline uses output shafts TRX6758, which rarely fail")]
FIX=[]
for x in IN:
    if x['item'].startswith('TI DRV5032'):
        x.update(item="Honeywell SS451A omnipolar hall switch, through-hole TO-92, 3-24 V (2 + 2 spare)",p=89,link="https://robu.in/product/honeywell-board-mount-hall-effect-magnetic-sensors-ss451a-flat-to-92-3-0v-24vdc/",why="Wheel-speed pulses S1 + S2")
        FIX.append("DRV5032 replaced by Honeywell SS451A: the DRV5032 checks for a magnet only 5-20 times a second and would miss pulses at speed; the SS451A is always on, runs on 3.3 V, has 3 through-hole legs (solder wires straight on) and reacts to either magnet pole")
    if x['item'].startswith('XT60 male to DC jack'):
        x.update(item="SafeConnect XT60 pair with JST-BEC tap lead",p=197,link="https://robu.in/product/safeconnect-xt60-w-jst-parallel-battery-connector-plug-extension-cable-for-dji-phantom-quadcopter-aerial-gimbal/",why="Compute pack (JST) to Bosch board")
        FIX.append("XT60-to-DC-jack lead removed (could put 12 V straight into the Jetson); compute pack now feeds only the Bosch board")
IN.insert([k for k,x in enumerate(IN) if x['item'].startswith('Blade fuse holder')][0]+1,
  dict(g="Power / safety",item="Littelfuse 7.5 A blade fuse (2 + 2 spare)",q=4,p=16,seller="Robu.in",link="https://robu.in/product/028707-5pxcn-littlefuse-32v-blade-fuse-7-5a-automotive-fuses-rohs/",why="Fuse compute + servo feeds",local=False))
FIX.append("Added 7.5 A blade fuses for the two fuse holders (compute feed, servo UBEC feed)")
if __name__=='__main__':
    t=totals(); net=t['uk_inr']+t['fl_inr']+t['india']; print(t,'net',net,'under',200000-net,len(UK),sum(r['q'] for r in UK),round(t['uk_vat'],2),len(IN))
