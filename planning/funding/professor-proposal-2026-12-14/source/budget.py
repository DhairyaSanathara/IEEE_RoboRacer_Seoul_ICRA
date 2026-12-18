# Budget data for the funding proposal (14 Dec 2026). Prices from vendor pages 13-14 Dec 2026.
USD=92.78  # ECB 10 Dec 2026
# id, item, have/buy, qty, unit_inr, vendor, link, note
VEHICLE=[
 ("V1","Traxxas Slash 4x4 VXL HD, part no. 68386-4, 1/10 RTR, vehicle only (alternative: Slash 4x4 VX3, 68454-4)","Buy (import via FedEx)",1,104900,"New Sun Racing, USA (US$399.95)","https://newsunracing.com/products/68386-4-slash-4x4-vxl-1-10-scale-brushless-short-course-truck","Landed estimate incl. FedEx freight (about Rs 14,000) and customs (HS 9503 00 10, 70% BCD + 18% IGST). Indian dealer price Rs 58,000 if restocked."),
]
CONSUMABLES=[
 ("C1","Trampa VESC 6 MkVI motor controller (80 A cont. / 120 A burst)","Buy",1,32110,"Trampa Boards, UK","https://trampaboards.com/vesc-6-mkvi--trampa-gives-you-maximum-power-p-34848.html","GBP 185 ex VAT, landed estimate. Sets the motor current limit that proves the torque rule."),
 ("C2","3S 5200 mAh 45C hard-case LiPo drive battery","Buy",3,4839,"Robu.in","https://robu.in/product/orange-5200mah-3s-45c-11-1-v-hard-case-lithium-polymer-battery-pack-li-po/","One for racing, two for test rotation. Drive pack limit is 4S."),
 ("C3","SkyRC T100 dual balance charger (2 x 50 W)","Buy",1,4959,"Robu.in","https://robu.in/product/skyrc-t100-5a-2x50w-dual-balance-charger/",""),
 ("C4","FlySky FS-i6X transmitter with FS-iA10B receiver","Buy",1,6499,"Robu.in","https://robu.in/product/flysky-fs-i6x-2-4ghz-10ch-afhds-2a-rc-transmitter-with-fs-ia10b-2-4ghz-10ch-receiver/","Manual driving and the remote kill channel."),
 ("C5","FlySky FS-iA6B spare receiver","Buy",1,1599,"Robu.in","https://robu.in/product/fly-sky-fs-ia6b-rf-2-4ghz-6ch-ppm-output-ibus-port-receiver/",""),
 ("C6","RC-controlled emergency-stop switch (Pololu RC switch with relay) and high-current power stage","Buy",1,4750,"Fab.to.Lab (Rs 1,241) + power stage (estimate)","https://www.fabtolab.com/rc-switch-relay","Hardware kill that cuts drive power with no computer in the path."),
 ("C7","Hall-effect wheel encoders (2) and AS5600 magnetic encoder, with magnets","Buy",1,2200,"Robu.in","https://robu.in/product-tag/hall-effect-encoder/","Rs 471 each + AS5600 Rs 749 + magnets."),
 ("C8","XT90-S anti-spark loop key, XT60/XT90 connectors, 12 AWG wire, fuses, signal leads","Buy",1,4500,"Probots (XT90-S pair Rs 749) and Robu.in","https://probots.co.in/amass-xt90-s-anti-spark-female-xt90h-male-connector-pair-10awg-15cm.html",""),
 ("C9","DC-DC buck-boost converter for the Jetson supply (DFRobot DFR0946)","Buy",1,2000,"DFRobot","https://www.dfrobot.com/product-2539.html","US$8.90 + shipping."),
 ("C10","BNO085 9-axis IMU, spare","Buy",1,2039,"Robocraze","https://robocraze.com/products/bno085-9-dof-orientation-imu-sensor-fusion-nano-breakout-board","Team already owns one BNO085."),
 ("C11","LiPo guard bags 230 x 300 mm","Buy",2,331,"Robu.in","https://robu.in/product/230mmx300mm-lipo-battery-guard-bag","Charging and storage safety."),
]
CONDITIONAL=[
 ("K1","NVIDIA Jetson Orin Nano Super 8 GB Developer Kit","Only if the board on hand is the older Jetson Nano",1,65049,"Robu.in","https://robu.in/product/nvidia-jetson-orin-nano-super-developer-kit","The older Jetson Nano cannot run the JetPack 6 / ROS 2 Humble stack the team has frozen."),
 ("K2","Intel RealSense D435i depth camera (with IMU)","Only if the camera on hand is a D435 (no IMU)",1,44000,"Think Robotics","https://thinkrobotics.com/collections/buy-camera-modules-and-lidar-sensors-online/products/intel-realsense-depth-camera-d435i","Rs 43,999.99, out of stock on 14 Dec. The IMU inside the D435i feeds visual-inertial odometry."),
 ("K3","Hobbywing EZRUN 3652SD G3 3300 KV sensored motor","Only if the stock motor stutters on ramp starts",1,9500,"Hobbywing Direct, USA (US$65.99)","https://www.hobbywingdirect.com/products/ezrun-3652-g3-motor","Landed estimate. 3300 KV stays inside the torque limit with the VESC current cap."),
]
MECH=[
 ("M1","6061-T6 aluminium plate, 3 mm (3 kg)","Buy",3,500,"IndiaMART suppliers","https://m.indiamart.com/impcat/aluminium-plate-6061.html","Bottom plate of the team's own chassis."),
 ("M2","Waterjet cutting of chassis plates (2 hours)","Service",2,4500,"IndiaMART (Ahmedabad vendors)","https://m.indiamart.com/impcat/waterjet-cutting-services.html","Rs 3,200-4,500 per hour listed."),
 ("M3","Carbon fibre sheet 3 mm, 500 x 500 mm (upper decks)","Buy",1,3339,"Robu.in","https://robu.in/product-category/sheets/",""),
 ("M4","EVA foam sheet 50 mm (front bumper, rule minimum 5 cm)","Buy",1,1298,"IndiaMART (Kampun Polymers)","https://www.indiamart.com/proddetail/50-mm-eva-foam-sheet-22793119233.html",""),
 ("M5","Standoffs, fasteners, signature-box panels","Buy",1,2500,"Robu.in / local","https://robu.in/","Estimate."),
 ("M6","Spare Traxxas 6822 chassis tub","Buy",1,3856,"Amazon.in","https://www.amazon.in/TRA6822-Traxxas-6822-Slash-Chassis/dp/B002U5DSDE",""),
 ("M7","Spare wheel and tyre set, 12 mm hex, set of 4","Buy",1,5250,"Amazon.in","https://www.amazon.in/s?k=traxxas+slash+4x4+wheels+tires",""),
 ("M8","Crash spares: front differential, driveshafts, suspension arms","Buy",1,15000,"Atlanta Hobby / Adrenaline RC (USA)","https://atlantahobby.com/products/diff-front-complete-4x4-6789","About US$80 of parts plus freight and duty."),
 ("M9","Lab test track materials, minimum package (walls, ply terrain modules, ramp, gravel tray, carpet)","Buy",1,48000,"IndiaMART / local timber and plastics","https://m.indiamart.com/impcat/sunpack-sheet.html","Report 6 lean minimum track; full validation track is about Rs 1.4 lakh."),
]
N=4
FEES=[
 ("F1","IEEE student membership, 2027 (per member, Asia-Pacific)","Pay",N,round(25*USD),"IEEE","https://www.ieee.org/membership/join/dues.html","US$25 each; payable in INR by UPI."),
 ("F2","IEEE Robotics and Automation Society student membership","Pay",N,round(11*USD),"IEEE RAS","https://www.ieee-ras.org/membership","US$11 each; lowers the ICRA fee."),
 ("F3","ICRA 2027 registration, IEEE RAS student member, early bird","Pay",N,round(420*USD),"ICRA 2027","https://2027.ieee-icra.org/attend/registration-information/","US$420 each (standard US$640). Organisers expect every competitor to register."),
 ("F4","RoboRacer team entry fee","Pay",1,0,"RoboRacer","https://icra2027-race.roboracer.ai/registration.html","Not announced yet."),
]
def tot(rows): return sum(r[3]*r[4] for r in rows)
if __name__=="__main__":
    for name,rows in [("VEHICLE",VEHICLE),("CONSUMABLES",CONSUMABLES),("CONDITIONAL",CONDITIONAL),("MECH",MECH),("FEES",FEES)]:
        print(name,tot(rows))
    base=tot(VEHICLE)+tot(CONSUMABLES)+tot(MECH)+tot(FEES)
    print("BASE",base,"x1.25",base*1.25,"x1.5",base*1.5,"x2",base*2, "base+cond",base+tot(CONDITIONAL))
