from data import *
FL[0]['q']=1; FL[0]['why']="VESC: torque limit + speed telemetry (stock VXL-3s ESC = fallback)"; FL[0]['item']=FL[0]['item']
R={  # item-name prefix -> (new item, qty, price, seller, link, why)
 'SanDisk Ultra GO 64GB':("SanDisk Ultra GO 512 GB microSDXC UHS-I, 190 MB/s read",1,10709,"Robu.in","https://robu.in/product/sandisk-ultra-go-512gb-microsdxc-uhs-i-190mb-s-memory-card/","Jetson OS + ROS bag logging (team has a 256 GB spare)"),
 'Nylon cable ties':("Nylon cable zip ties 100 mm (100 pcs)",1,30,"Robu.in","https://robu.in/product/nylon-cable-zip-ties-100mm-100pcs-bag-1-bag/","Tidy wiring"),
 'Needle file set':("Hugong 10-pc precision needle file set",1,259,"Robu.in","https://robu.in/product/hugong-10-pcs-precision-needle-file-set/","Clean up printed parts"),
 'Precision craft knife':("Stanley retractable knife (0-10-088)",1,159,"Robu.in","https://robu.in/product/stanley-retractable-knife/","Remove print supports"),
 '60W adjustable soldering':("Noel 60 W temperature-controlled soldering iron",1,1299,"Robu.in","https://robu.in/product/noel-60w-temperature-controlled-analog-soldering-iron/","Solder wiring; set inserts at PETG temperature"),
 'Universal travel adapter':("Universal 2-pin travel adapter, EU/Korea sockets, 250 V 10 A",2,77,"Robu.in","https://robu.in/product/Universal%202%20Pin%20Travel%20Adapter%20250V%2010A%20Power%20Plug%20Converter%20for%20EU%20European%20Sockets/","Chargers in Korea (type C/F, 220 V)"),
 'Electrical insulation tape':("Multicomp Pro PVC insulation tape 19 mm x 20 m",1,181,"Robu.in","https://robu.in/product/electrical-insulation-multicomp-pro-pvc-tape-1920bl-pvc-polyvinyl-chloride-blue-19-mm-x-20-m/","Tape LiPo leads for flight"),
}
LAB=[]
new=[]
for x in IN:
    k=[k for k in R if x['item'].startswith(k)]
    if k:
        it,q,p,s,l,w=R[k[0]]; x.update(item=it,q=q,p=p,seller=s,link=l,why=w)
    if x['item'].startswith('Digital multimeter') or x['item'].startswith('Digital vernier caliper'):
        LAB.append(x); continue
    new.append(x)
IN[:]=new
if __name__=='__main__':
    t=totals(); net=t['uk_inr']+t['fl_inr']+t['india']; print(t,'net',net,'over',net-200000)
    for x in IN:
        if x['seller']=='Flipkart': print('FK',x['item'],x['q']*x['p'])
