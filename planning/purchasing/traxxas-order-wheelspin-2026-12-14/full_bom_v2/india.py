import pickle
R="https://robu.in/product/"; F="https://www.flipkart.com/"
def I(g,item,pn,q,u,ven,link,why): return (g,item,pn,q,u,"India",ven,link,why,"Verified in stock 15 Dec 2026")
G2="2 Compute + sensors";G3="3 Power + safety";G4="4 Our mounts + hardware (India)";G5="5 Tools + consumables (India)"
L=[
("2 Compute + sensors","Jetson Nano (team owns)","Owned",1,0,"Owned","Owned","","Runs autonomy software","Owned"),
("2 Compute + sensors","Intel RealSense D435 (team owns)","Owned",1,0,"Owned","Owned","","Depth camera","Owned"),
("2 Compute + sensors","BNO085 IMU + STM32 Nucleo-F401RE (team owns)","Owned",1,0,"Owned","Owned","","IMU and motor control","Owned"),
I(G2,"SanDisk Ultra GO 64GB microSD (1 + 1 spare)","SDSQUAB-064G",2,1899,"Robu.in",R+"sandisk-ultra-go-64gb-micro-sd-card-140mbs-r-class-10-memory-card/","Jetson OS, spare image"),
I(G2,"AS5600 magnetic encoder module","AS5600",2,159,"Robu.in",R+"magnetic-encoder-sensor-module-as5600/","Wheel speed sensing"),
I(G2,"Female-female jumper wires 20 cm (20 pcs)","Generic",2,39,"Robu.in",R+"bread-board-jumper-wire-20-cm-x-20-female-to-female/","Sensor wiring"),
I(G3,"Bonka 3S 5200 mAh 45C hard-case LiPo (XT60)","Bonka 3S 5200",2,4779,"Robu.in",R+"bonka-11-1v-5200mah-45c-3s-hardcase-lithium-polymer-battery-pack/","Drive battery, two packs"),
I(G3,"SkyRC T100 dual balance charger","SK-100162",1,4959,"Robu.in",R+"skyrc-t100-5a-2x50w-dual-balance-charger/","Charges both packs"),
I(G3,"LiPo guard bag 230 x 300 mm","Generic",2,331,"Robu.in",R+"230mmx300mm-lipo-battery-guard-bag/","Fire-safe charging"),
I(G3,"FlySky FS-i6X transmitter + FS-iA10B receiver","FS-i6X",1,6499,"Robu.in",R+"flysky-fs-i6x-2-4ghz-10ch-afhds-2a-rc-transmitter-with-fs-ia10b-2-4ghz-10ch-receiver/","Manual drive, remote kill"),
I(G3,"10A RC relay switch (PWM) - e-stop (1 + 1 spare)","Generic",2,370,"Robu.in",R+"10a-rc-tx-controlled-relay-switch-pwm-receiver/","Remote emergency stop"),
I(G3,"5V 5A step-down buck converter (1 + 1 spare)","LM2596S-5V5A",2,185,"Robu.in",R+"dc-dc-step-down-buck-converter-power-supply-module-24v-12v-9v-to-5v-5a-25w-replace-lm2596s/","Clean 5 V for Jetson"),
I(G3,"Amass XT90-S anti-spark connector (female)","XT90S-F",1,149,"Robu.in",R+"xt90-s-anti-spark-connector-with-housing-female/","Main power loop key"),
I(G3,"XT90 male to XT60 female adapter","SafeConnect",2,140,"Robu.in",R+"safeconnect-xt90-male-to-xt60-female/","Battery to power key"),
I(G3,"XT60 male to DC jack adapter","SafeConnect",1,164,"Robu.in",R+"xt60-male-to-2-dc-jack-plug-connectors-1pc/","Compute power lead"),
I(G3,"Blade fuse holder (PCB, medium)","Generic",2,32,"Robu.in",R+"medium-pcb-car-automotive-blade-fuse-holder/","Protect compute line"),
I(G3,"17 AWG silicone wire red/black, 1 m","InventoSales",1,628,"Flipkart",F+"inventosales-1mtr-17-awg-1-sq-mm-28atinned-copper-silicone-wire-red-black-cable-2-7mm-dia-automotive-electronic-hobby-kit/p/itm629cd00fde739?pid=EHKHMD5D7YR6NGRP","Power harness wiring"),
("4 Our mounts + hardware (India)","Electronics deck, acrylic laser cut (+1 spare)","CP08",1,1800,"India","Local laser shop","","Holds Jetson and boards","Estimate - our design"),
("4 Our mounts + hardware (India)","Camera mast + sensor mounts, 3D printed in lab (+ 2 spare sets)","CP09-CP13",1,0,"India","Lab 3D printer","","Camera and IMU mounts","Our design - filament below"),
I(G4,"Creality CR-PETG filament 1.75 mm, 1 kg, black","CR-PETG",2,1079,"Robu.in",R+"creality-cr-petg-3d-filament-1-75mm-1kg-black/","Print all rigid mounts"),
I(G4,"Numakers TPU 95A filament 1.75 mm, 1 kg","TPU-95A",1,1120,"Robu.in",R+"numakers-tpu-95a-filament-white-175mm-1kg/","Soft pads, cable guards"),
("4 Our mounts + hardware (India)","Signature box 12 x 12 cm","CP11",1,800,"India","Local","","Required by rules","Estimate - our design"),
I(G4,"EVA foam sheet 50 mm, 1200 x 1800 mm","EVA-50",1,1298,"IndiaMART",
  "https://www.indiamart.com/proddetail/50-mm-eva-foam-sheet-22793119233.html","Soft bumper (rule)"),
I(G4,"M3 12.9 socket cap screws kit (100 pcs)","Generic",1,359,"Robu.in",R+"100pcs-m3-12-9-grade-alloy-steel-hex-bolt-socket-head-cap-screws-kit/","Mount all electronics"),
I(G4,"Pro-Range 200 pcs screw kit (assorted)","Pro-Range",1,1099,"Robu.in",R+"pro-range-200pcs-screw-kit-for-robot-accessories/","Spare assorted fasteners"),
I(G4,"M3 brass standoff + screw kit (120 pcs)","Pro-Range",1,499,"Robu.in",R+"pro-range-120pcs-m3-hexagon-copper-pillar-screw-kit/","Raise boards off deck"),
I(G4,"M4 stainless nyloc nuts (25 pcs)","EasyMech SS304",1,69,"Robu.in",R+"easymech-ss304-m4-ss-nyloc-nut-25-pcs/","Spare wheel nuts"),
I(G4,"M3 stainless nyloc nuts (10 pcs)","MetaPrint",2,207,"Flipkart",F+"metaprint-creations-nut-stainless-steel-nylon-lock-nuts-m3-thread-pack-10/p/itmfad585ceb3ac8?pid=NABHSMZCKGFYTNQA","Vibration-proof mounts"),
I(G4,"M3 stainless washers (50 pcs)","EasyMech",1,109,"Robu.in",R+"easymech-m3-ss-plain-washer-50pcs/","Spread clamping load"),
I(G4,"M2.5 stainless hex nuts (50 pcs)","EasyMech",1,144,"Robu.in",R+"easymech-m2-5-ss-hex-nut-50-pcs/","Jetson board mounting"),
I(G4,"Brass heat-set inserts M2/M2.5/M3 (500 pcs)","Generic",1,1129,"Robu.in",R+"brass-heat-set-insert-nut-hot-melt-knurled-threaded-m2-m25-m3-500pcs/","Threads in printed parts"),
I(G5,"10-in-1 RC tool kit (hex drivers, pliers)","Generic",1,2899,"Robu.in",R+"10in1-rc-tools-kits-box-set-screwdriver-pliers-hex-repair/","Pit and repair tools"),
I(G5,"Traxxas 17 mm wheel wrench","5480X",1,416,"Cinerigs (Mumbai)","https://cinerigs.in/product/traxxas-17-mm-wheel-wrench-5480x/","Fast wheel changes"),
I(G5,"Loctite 243 threadlocker 50 ml","243",1,646,"Flipkart",F+"loctite-243-threadlocker-adhesive/p/itmewb4j2xfkdqzs?pid=ADHEWB4JAWTNVMVH","Stop screws loosening"),
I(G5,"Fevikwik 463 CA glue 20 g","463",1,183,"Flipkart",F+"fevikwik-463-quick-fix-high-strength-adhesive-glue/p/itm53fb9a30c6451?pid=ADHHHHENNCANRZK4","Glue tyres, quick fixes"),
I(G5,"Lithium grease spray 150 ml","PL Super Palco",1,227,"Flipkart",F+"pl-super-palco-lithium-grease-spray-150ml-pack-1-multipurpose-car-machines-bearings-machines-gears-chains-lubricant-rust-corrosion-protection/p/itmeccddcde108da?pid=VLUHHGMHUYGSXB6H","Gear and bearing lube"),
I(G5,"Nylon cable ties 100 mm (100 pcs)","Generic",1,98,"Flipkart",F+"hinove-4-inch-nylon-cable-ties-100-mm-ties-100-pic-flexible-straps-tie/p/itma5da3ce834521?pid=CAEHZXFYJ3GATWNG","Tidy wiring"),
I(G5,"Digital vernier caliper 150 mm","AEDEE 150",1,688,"Flipkart",F+"aedee-enterprise-digital-vernier-caliper-6-inch-150mm-micrometer-gauge-large-lcd-screen-stainless-steel-measuring-tool/p/itm7f5c3a8a76c85?pid=CPLHHYW9UFXKSS2A","Measure parts for CAD"),
I(G5,"60W adjustable soldering iron kit","VMTRONIX 6-in-1",1,480,"Flipkart",F+"vmtronix-6-in-1-60w-adjustable-temperature-soldering-iron-kit-diy-pcb-repair-60-w-controlled/p/itm8a54a9d14ae82?pid=SOIHGFN4PBMQHZMU","Solder wiring, set inserts"),
I(G5,"Solder wire 0.8 mm, 50 g","Generic",1,170,"Robu.in",R+"solder-wire-0-8mm50g/","Connector soldering"),
I(G5,"Soldering flux paste 10 g","Noel",1,21,"Robu.in",R+"noel-flux-soldering-paste-10g/","Clean solder joints"),
I(G5,"Digital multimeter DT830D","KINOM DT830D",1,280,"Flipkart",F+"kinom-dt830d-digital-multimeter-yellow-6000-counts/p/itm39bbc2ab11a5f?pid=MTMFWMSBPAF9RZP8","Check battery and wiring"),
I(G5,"Wire stripper / cutter 130 mm","Stanley",1,369,"Robu.in",R+"stanley-wire-stripper-cutter-130mm/","Strip and cut wires"),
I(G5,"Needle file set","SEMANGAT",1,376,"Flipkart",F+"semangat-needle-file-set-high-carbon-steel-plastic-non-slip-handle-knife-sharpening/p/itm717a2f42f234c?pid=KNSHHMH29FGRTBKT","Clean up printed parts"),
I(G5,"Precision craft knife set (15 blades)","EarthVibes",1,197,"Flipkart",F+"earthvibes-precision-craft-knife-set-3-pcs-15-replacement-blades-diy-projects-metal-grip-hand-held-paper-cutter/p/itm063225a3806d0?pid=PPCHRD7GVJBGGD9F","Remove print supports"),
I(G5,"Sandpaper set 320-2000 grit (12 sheets)","Color Zebra",1,317,"Flipkart",F+"color-zebra-water-proof-sand-paper-320-400-600-1000-1500-2000-grit-12-sheets-silicon-carbide-sandpaper/p/itme57d17b5c332a?pid=SAPGGZYXZ5H6MYZ2","Smooth printed mating faces"),
I(G5,"3:1 heat shrink kit (139 pcs)","Generic",1,319,"Robu.in",R+"31-heat-shrink-tube-kit-139pcs-triple-protection/","Insulate solder joints"),
]
B=pickle.load(open('B.pkl','rb'))
imp=[r for r in B if r[5].startswith('Import')]
tot=sum(r[3]*r[4] for r in imp+L)
cont=(150000-tot)//100*100
B2=imp[:1]+L+imp[1:]+[("9 Contingency","Contingency (price changes, extra crashes)","-",1,cont,"Buffer","-","","Buffer","Buffer")]
order=["1 Car",G2,G3,G4,G5,"6 Crash spares (import)","7 Driveline + wear (import)","8 Race-day box (import)","9 Contingency"]
B2.sort(key=lambda r:order.index(r[0]))
pickle.dump(B2,open('B3.pkl','wb'))
ind=sum(r[3]*r[4] for r in L)
print("india",ind,"import",tot-ind,"cont",cont,"total",tot+cont, "lines",len(L))
