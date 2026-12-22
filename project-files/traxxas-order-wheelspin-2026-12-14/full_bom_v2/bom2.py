import sys; sys.path.insert(0,'/mnt/project-files/traxxas-order-wheelspin-2026-12-14')
sys.argv=['x','/tmp/_o.xlsx']; import make_order_sheet as M
S={pn:(desc,price,slug) for sec,pn,desc,why,q,price,stock,slug in M.SPARES}
WS="https://wheelspinmodels.co.uk/i/"; RB="https://robu.in/?post_type=product&s="
def ws(g): return round(g/1.2*120.73)
IMP="Import - Wheelspin UK"; IND="India"
B=[]
def T(grp,pn,qty,why,name=None):
    d,p,slug=S[pn]; B.append((grp,name or d,pn.replace("TRX",""),qty,ws(p),IMP,"Wheelspin UK",WS+slug+"/",why,f"Verified £{p:.2f} incl VAT, VAT off"))
def I(grp,item,pn,qty,unit,vendor,link,why,basis):
    B.append((grp,item,pn,qty,unit,IND,vendor,link,why,basis))
B.append(("1 Car","Traxxas Slash 4x4 VXL Ultimate RTR (motor, ESC, servo, radio included)","68277-4",1,56240,IMP,"Wheelspin UK",WS+"traxxas-slash-ultimate-4x4-vxl-362063/","Base car: chassis, drivetrain, motor, ESC, steering","Verified £465.83 ex VAT"))
# India electronics / power
I("2 Compute + sensors","Jetson Nano (team owns)","Owned",1,0,"Owned","","Runs ROS 2 stack","Owned")
I("2 Compute + sensors","RealSense D435 (team owns)","Owned",1,0,"Owned","","Depth camera","Owned")
I("2 Compute + sensors","BNO085 IMU + STM32 F401RE (team owns)","Owned",1,0,"Owned","","IMU + low-level control","Owned")
I("2 Compute + sensors","microSD 128 GB A2 (1 + 1 spare image)","Generic",2,800,"Amazon.in",RB+"128gb+microsd","OS card, spare pre-flashed for race day","Estimate")
I("2 Compute + sensors","Hall wheel encoders x2 + AS5600 + magnets","Generic",1,1700,"Robu.in","https://robu.in/product-tag/hall-effect-encoder/","Wheel odometry","Verified parts, kit est.")
I("3 Power + safety","3S 5200 mAh 45C hard-case LiPo","Generic",2,4839,"Robu.in","https://robu.in/product/orange-5200mah-3s-45c-11-1-v-hard-case-lithium-polymer-battery-pack-li-po/","Drive packs (LiPo can't be imported)","Verified")
I("3 Power + safety","SkyRC T100 dual balance charger","T100",1,4959,"Robu.in","https://robu.in/product/skyrc-t100-5a-2x50w-dual-balance-charger/","Charging","Verified")
I("3 Power + safety","LiPo guard bag 230x300","Generic",2,331,"Robu.in","https://robu.in/product/230mmx300mm-lipo-battery-guard-bag","Safe charge/storage","Verified")
I("3 Power + safety","FlySky FS-i6X + iA10B radio","FS-i6X",1,6499,"Robu.in","https://robu.in/product/flysky-fs-i6x-2-4ghz-10ch-afhds-2a-rc-transmitter-with-fs-ia10b-2-4ghz-10ch-receiver/","Manual override + remote kill channel","Verified")
I("3 Power + safety","Pololu RC switch with relay (e-stop)","2804",1,1241,"Fab.to.Lab","https://www.fabtolab.com/rc-switch-relay","Hardware kill switch","Verified")
I("3 Power + safety","DC-DC buck-boost for Jetson (DFR0946) + 1 spare","DFR0946",2,826,"DFRobot","https://www.dfrobot.com/product-2539.html","Clean Jetson supply","Verified (US$8.90)")
I("3 Power + safety","XT90-S anti-spark pair","XT90-S",1,749,"Probots","https://probots.co.in/amass-xt90-s-anti-spark-female-xt90h-male-connector-pair-10awg-15cm.html","Main power key","Verified")
I("3 Power + safety","XT60/JST connectors, 12 AWG wire, fuses, leads","Generic",1,2000,"Robu.in",RB+"xt60","Wiring harness","Estimate")
# India mechanical
I("4 Our mounts + hardware (India)","Electronics deck, acrylic/CF laser cut (+1 spare)","CP08",1,1800,"Local laser shop","","Holds Jetson, STM32, power board","Estimate")
I("4 Our mounts + hardware (India)","Camera mast + sensor mounts, 3D printed (+ spares)","CP09-CP13",1,1200,"Lab 3D printer","","Camera height, IMU cradle","Estimate")
I("4 Our mounts + hardware (India)","Signature box 12x12 cm","CP11",1,800,"Local","","Rule requirement","Estimate")
I("4 Our mounts + hardware (India)","EVA foam 50 mm sheet (bumper + spares)","EVA-50",1,1298,"IndiaMART","https://www.indiamart.com/proddetail/50-mm-eva-foam-sheet-22793119233.html","Rule: soft bumper >= 5 cm","Verified")
I("4 Our mounts + hardware (India)","Metric screw kit M2-M4 (button, cap, countersunk), SS","Generic",1,1500,"Robu.in",RB+"allen+bolt+kit","Replaces Traxxas hardware kit","Estimate")
I("4 Our mounts + hardware (India)","M3/M4 nylock nuts (incl. M4 wheel nuts), washers, e-clips","Generic",1,600,"Robu.in",RB+"nylock+nut","Wheel nuts, mounts","Estimate")
I("4 Our mounts + hardware (India)","Brass standoffs M2.5/M3 kit","Generic",1,500,"Robu.in",RB+"standoff+kit","Electronics deck","Estimate")
I("5 Tools + consumables (India)","Hex + nut drivers 1.5-3 mm / 5.5-8 mm","Generic",1,1200,"Robu.in",RB+"hex+screwdriver","Assembly","Estimate")
I("5 Tools + consumables (India)","17 mm box wrench","Generic",1,250,"Amazon.in",RB+"17mm+wrench","Wheel nuts","Estimate")
I("5 Tools + consumables (India)","Threadlock, CA glue, cable ties, heat shrink, tape","Generic",1,1100,"Robu.in",RB+"thread+locker","Repairs","Estimate")
I("5 Tools + consumables (India)","Grease + bearing oil","Generic",1,400,"Amazon.in",RB+"grease","Gear and bearing service","Estimate")
# Import spares, by failure risk
G6="6 Crash spares (import)"; G7="7 Driveline + wear (import)"; G8="8 Race-day box (import)"
for pn,q,w in [("TRX3655X",4,"No.1 crash part: 8 arms = 2 full sets"),("TRX6834",1,"Hinge pins bend"),
  ("TRX6832",1,"Plastic C-hubs as cheap backup"),("TRX6837",1,"Plastic steering blocks backup"),("TRX1952",1,"Rear carriers backup"),
  ("TRX3643",1,"Camber links bend"),("TRX3644",1,"Camber links bend"),("TRX7430X",1,"Front bulkhead cracks"),
  ("TRX7429",1,"Rear bulkhead cracks"),("TRX6839",1,"Front tower breaks"),("TRX6838",1,"Rear tower breaks"),
  ("TRX6845X",1,"Servo saver / bellcranks"),("TRX7438",1,"Steering link bends"),("TRX5525",1,"Rod ends pop"),
  ("TRX1834",2,"Body clips lost"),("TRX6966",1,"Body latch breaks"),("TRX6967",1,"Body latch breaks")]: T(G6,pn,q,w)
for pn,q,w in [("TRX6757",1,"CV rebuild: pins, boots"),("TRX9059X",1,"Drive pins shear"),("TRX6854X",1,"Front stub axles twist"),
  ("TRX6853X",1,"Rear stub axles twist"),("TRX6828X",1,"Diff yokes strip"),("TRX6855",1,"Centre shaft bends"),
  ("TRX6882X",1,"Diff rebuild"),("TRX5381",1,"Diff gaskets"),("TRX3956R",2,"Spur strips"),("TRX3944X",1,"14T: cooler motor at ~4 kg"),
  ("TRX3945X",1,"Stock 15T spare"),("TRX2754",2,"Axle pins shear"),("TRX5116",2,"Wheel bearings"),("TRX2072X",1,"Servo gears strip"),
  ("TRX7463",2,"Shocks leak"),("TRX7448",1,"Stiffer front springs for ~4 kg car"),("TRX7449",1,"Stiffer rear springs"),
  ("TRX5034",1,"Shock oil"),("TRX5469",1,"Shock rod ends"),("TRX1654R",2,"Steel hex hubs")]: T(G7,pn,q,w)
for pn,q,w in [("TRX5878-BLK",2,"One spare set of 4 wheels+tyres"),("TRX6851R",1,"Complete front CV pair: swap in minutes")
  ]: T(G8,pn,q,w)
tot0=sum(r[3]*r[4] for r in B)
B.append(("9 Contingency","Contingency (price changes, extra crashes)","-",1,(150000-tot0)//100*100,"Buffer","-","","Buffer","Buffer"))
tot=sum(r[3]*r[4] for r in B); cont=max(0,150000-tot-0)
print("subtotal",tot,"room",150000-tot)
from collections import OrderedDict
g=OrderedDict()
for r in B: g[r[0]]=g.get(r[0],0)+r[3]*r[4]
for k,v in g.items(): print(k,v)
src={}
for r in B: src[r[5]]=src.get(r[5],0)+r[3]*r[4]
print(src)
import pickle; pickle.dump(B,open('B.pkl','wb'))
