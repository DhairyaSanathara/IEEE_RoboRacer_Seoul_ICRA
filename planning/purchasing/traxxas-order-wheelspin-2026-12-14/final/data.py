import pickle, json, re
GBP=120.73; USD=92.1
B=pickle.load(open('/home/user/bom2/B6.pkl','rb'))
src=open('/home/user/bom2/mk_uk3.py').read()
W=eval(re.search(r"^W=(\{.*?\})$",src,re.M).group(1))
cart=json.load(open('/home/user/final/cart.json'))
info={b[2]:b for b in B if b[5].startswith('Import')}
GN={"1 Car":"Car","6 Crash spares (import)":"Crash spares","7 Driveline + wear (import)":"Driveline / wear","8 Race-day box (import)":"Race-day box","8b Extra tyres (import)":"Tyres"}
NEW={'3351R':("Race-day box","Velineon 3500 brushless motor (spare)","https://wheelspinmodels.co.uk/i/velineon-3500-motor-brushless-bullet-231747/","Backup motor, race day"),
     '6788':("Race-day box","Front differential, complete (spare)","https://wheelspinmodels.co.uk/i/traxxas-differential-front-complete-with-335059/","Backup diff, race day"),
     '2075X':("Race-day box","2075X digital high-torque steering servo (spare)","https://wheelspinmodels.co.uk/i/traxxas-2075x-waterproof-digital-high-torque-293877/","Backup steering servo"),
     'FAST632':("Tools","Fastrax 7 mm (M4) wheel-nut driver","https://wheelspinmodels.co.uk/i/fastrax-team-tool-7mm-m4-nut-driver-72507/","Wheel changes (M4 nuts)")}
TW={'L-T3145SBTR':"Medium grip, race set",'L-T3146SBTR':"Low grip, hard floors",'L-T3223SBTR':"High grip, ramps / loose",'5878-BLK':"Stock-type spare set"}
UK=[]
for code,q,p in cart:
    pn=code.replace('TRX','').replace('-GRN','')
    if pn in NEW:
        g,item,link,why=NEW[pn]
    else:
        b=info[pn]; g=GN[b[0]]; item=b[1]; link=b[7]; why=TW.get(pn,W.get(pn,b[8]))
    if pn.startswith('L-'): item=item.replace('(2)','(pair)')
    UK.append(dict(g=g,code=code,item=item,q=q,p=p,link=link,why=why))
order=["Car","Tyres","Crash spares","Driveline / wear","Race-day box","Tools"]
UK.sort(key=lambda r:order.index(r['g']))
# Flipsky
FL=[dict(g="Motor controller",code="FSESC 6.7 PRO",item="Flipsky FSESC 6.7 PRO (VESC 6), aluminium case + heat sink, 8-60 V, 60 A cont / 150 A burst",q=2,usd=94.0,
     link="https://flipsky.net/products/flipsky-fsesc-6-7-pro-based-upon-vesc6-with-aluminum-case-and-anti-spark-switch-with-heat-sink",why="VESC: torque limit + speed telemetry; 1 race + 1 spare")]
# India
IN=[]
GI={"2 Compute + sensors":"Sensors / compute","3 Power + safety":"Power / safety","4 Our mounts + hardware (India)":"Mounts / hardware","5 Tools + consumables (India)":"Tools / consumables"}
fix={'Fevikwik 463 CA glue 20 g':197,'5V 5A step-down buck converter (1 + 1 spare)':199}
qty={'Bonka 3S 5200 mAh 45C hard-case LiPo (XT60)':4,'SkyRC T100 dual balance charger':2,'LiPo guard bag 230 x 300 mm':3}
why={'Bonka 3S 5200 mAh 45C hard-case LiPo (XT60)':"4 drive packs, rotate on race day",'SkyRC T100 dual balance charger':"2nd charger = race-day backup",'LiPo guard bag 230 x 300 mm':"Charge + fly safely",
     '5V 5A step-down buck converter (1 + 1 spare)':"Backup 5 V if Bosch board fails",'10A RC relay switch (PWM) - e-stop (1 + 1 spare)':"Kill chain layer 3"}
for b in B:
    if b[5]!='India': continue
    if '5480X' in (b[7] or '') or 'wheel wrench' in b[1]: continue
    item=b[1]
    IN.append(dict(g=GI[b[0]],item=item.replace(' (team owns)',''),q=qty.get(item,b[3]),p=fix.get(item,b[4]),seller=b[6],link=b[7],why=why.get(item,b[8]),local=not b[7]))
add=[("Power / safety","Pro-Range 3S 2500 mAh 3C LiPo (compute pack)",2,1699,"Robu.in","https://robu.in/product/orange-11-1v-2500mah-3c-3s-tx-lithium-polymer-battery-pack-with-jst-bec-connector/","Separate compute battery, isolates motor"),
     ("Power / safety","UBEC 5 V / 7 A (servo supply) (1 + 1 spare)",2,532,"Robu.in","https://robu.in/product/ubec-5v-7a/","Servo power off compute rail"),
     ("Power / safety","Amass 3.5 mm female bullet connector",6,18,"Robu.in","https://robu.in/product/amass-3-5mm-bullet-female-connector-gc3510-f/","VESC to motor leads"),
     ("Power / safety","LiPo cell checker 1-8S with buzzer",2,149,"Robu.in","https://robu.in/product/lipo-battery-voltage-checker-1s-8s-with-buzzer/","Check packs before every run"),
     ("Sensors / compute","WS2812B 4x4 RGB LED module (status light)",2,99,"Robu.in","https://robu.in/product/ws2812b-4-x-4-rgb-led-module/","Shows AUTO / STOP state"),
     ("Tools / consumables","Universal travel adapter (Korea type C/F)",2,586,"Flipkart","https://www.flipkart.com/swapme-universal-travel-adapter-all-one-plug-adapter-usb-c-usb-a-worldwide-adaptor/p/itmb48afdbe63173","Chargers in Korea"),
     ("Tools / consumables","Electrical insulation tape",1,361,"Flipkart","https://www.flipkart.com/bpower-electrical-insulation-tape-na-adhesive-manual/p/itme5b14bff2eb98","Tape LiPo leads for flight")]
for g,item,q,p,s,l,w in add: IN.append(dict(g=g,item=item,q=q,p=p,seller=s,link=l,why=w,local=False))
ordI=["Sensors / compute","Power / safety","Mounts / hardware","Tools / consumables"]
IN.sort(key=lambda r:(r['local'],ordI.index(r['g'])))
OWN=[("Compute","NVIDIA Jetson Nano",1,"Runs perception, planning, control"),
     ("Sensors","Intel RealSense D435i depth camera (built-in IMU)",2,"Front stereo depth + visual-inertial odometry"),
     ("Sensors","DFRobot URM37 ultrasonic sensor",1,"Rear / blind-spot distance"),
     ("Sensors","BNO085 IMU",1,"Spare IMU (D435i IMUs used first)"),
     ("Control","STM32 Nucleo-F401RE",1,"Low-level I/O, safety watchdog"),
     ("Power","Bosch (BFMC) power board",1,"Compute power rail"),
     ("Drive","Hobbywing QuicRun 1800 KV motor + ESC",1,"Not used in race (torque rule); bench only")]
def totals():
    uk=sum(r['q']*r['p'] for r in UK); ukx=uk/1.2
    fl=sum(r['q']*r['usd'] for r in FL)
    ind=sum(r['q']*r['p'] for r in IN)
    return dict(uk_vat=uk,uk_ex=ukx,uk_inr=round(ukx*GBP),fl_usd=fl,fl_inr=round(fl*USD),india=ind)
if __name__=='__main__':
    t=totals(); print(t, len(UK), sum(r['q'] for r in UK), len(IN), len([r for r in IN if r['local']]))
    net=t['uk_inr']+t['fl_inr']+t['india']; print('net',net,'misc35',round(net*0.35),'grand',round(net*1.35))
