# Hand-written SVG figures for the competition document (no external deps)
NAVY="#12305a"; TEAL="#1f6f78"; GREY="#6b778c"; LIGHT="#e8eef6"; AMBER="#b7791f"; GREEN="#2f7d4f"; RED="#a33b3b"
def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def text(x,y,s,size=8,fill="#1b2333",anchor="start",weight="normal",style=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {style}>{esc(s)}</text>'

def history():
    # race number by date: sourced points only
    pts=[(2016.8,1,"1st, ES-Week 2016, Pittsburgh",0),(2024.95,22,"22nd, CDC 2024, Milan",10),(2025.4,24,"",0),
         (2026.42,27,"27th, ICRA 2026, Vienna (30 teams)",-4),(2026.48,28,"",0),(2026.65,29,"",0),(2026.68,30,"",0),(2027.4,32,"32nd, ICRA 2027, Seoul",-5)]
    W,H=330,150; x0,x1,y0,y1=30,315,128,12
    X=lambda t: x0+(t-2016)/(2027.6-2016)*(x1-x0); Y=lambda n: y0-(n/34)*(y0-y1)
    s=[f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">']
    for n in (0,10,20,30):
        s.append(f'<line x1="{x0}" y1="{Y(n)}" x2="{x1}" y2="{Y(n)}" stroke="#dde3ec" stroke-width="0.5"/>'); s.append(text(x0-4,Y(n)+2.5,str(n),6.5,GREY,"end"))
    for yr in range(2016,2028):
        s.append(text(X(yr),y0+9,("'"+str(yr)[2:]),6.5,GREY,"middle"))
    s.append(f'<rect x="{X(2018)}" y="{y1}" width="{X(2026.9)-X(2018)}" height="{y0-y1}" fill="{LIGHT}" opacity="0.55"/>')
    s.append(text(X(2018)+3,y1+8,"From 2018: 2+ races a year at major conferences",6.5,TEAL))
    path=" ".join(("M" if i==0 else "L")+f"{X(t):.1f},{Y(n):.1f}" for i,(t,n,_,__) in enumerate(pts))
    s.append(f'<path d="{path}" fill="none" stroke="{NAVY}" stroke-width="1.2" stroke-dasharray="3,2"/>')
    for t,n,l,dy in pts:
        c=RED if n==32 else NAVY
        s.append(f'<circle cx="{X(t):.1f}" cy="{Y(n):.1f}" r="2.6" fill="{c}"/>')
        if l:
            anc="end" if (t>2024 and not l.startswith("22")) else "start"; dx=-5 if anc=="end" else 4
            s.append(text(X(t)+dx,Y(n)+2.5+dy,l,6.3,c,anc,"bold" if n==32 else "normal"))
    s.append(text(6,y1+40,"Race no.",6.5,GREY,"middle",style='transform="rotate(-90 6 52)"'))
    s.append('</svg>'); return "".join(s)

def box(x,y,w,h,title,sub="",fill=LIGHT,stroke=NAVY,tc=NAVY,size=7.2):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="0.8"/>'
    lines=title.split("\n"); subl=sub.split("\n") if sub else []
    tot=len(lines)*(size+1.5)+len(subl)*(size-0.3)
    yy=y+h/2-tot/2+size
    for l in lines: o+=text(x+w/2,yy,l,size,tc,"middle","bold"); yy+=size+1.5
    for l in subl: o+=text(x+w/2,yy,l,size-1.4,"#3a4558","middle"); yy+=size-0.3
    return o
def arrow(x1,y1,x2,y2,c=GREY):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="0.9" marker-end="url(#ah)"/>'
DEFS='<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#6b778c"/></marker></defs>'

def qualification():
    W,H=520,205
    s=[f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">',DEFS]
    steps=[("1. Pre-register team","online form\nopens ~4 Feb 2027"),("2. ICRA 2027\nregistration","each competitor,\nfee paid (early Feb)"),
           ("3. Autonomous video\n+ priced hardware list","due when registration\ncloses ~18 Apr 2027"),("4. Organiser\napproval","registration becomes\nFINAL"),
           ("5. On-site registration\n+ technical inspection","25 May 2027, COEX"),("6. Qualification lap","1 lap, no touching\nor crashing"),
           ("7. Time trial","27 May: fastest lap +\nconsecutive clean laps"),("8. Head-to-head","28 May: seeded by\ntime-trial points")]
    bw,bh,gx=112,44,18
    for i,(t,sub) in enumerate(steps):
        row=i//4; col=i%4 if row==0 else 3-(i%4)
        x=8+col*(bw+gx); y=10+row*95
        fill="#fdf3e1" if i in (2,4,5) else LIGHT
        s.append(box(x,y,bw,bh,t,sub,fill=fill))
        if i<3 and row==0: s.append(arrow(x+bw,y+bh/2,x+bw+gx-1,y+bh/2))
        if i==3: s.append(arrow(x+bw/2,y+bh,x+bw/2,y+95-1))
        if 4<=i<7: s.append(arrow(x,y+bh/2,x-gx+1,y+bh/2))
    # fail branches
    s.append(text(8,72,"Gate failures:",6.8,RED,"start","bold"))
    s.append(text(8,81,"no video / incomplete list by close: not final, cannot race",6.5,RED))
    s.append(text(8,165,"Inspection fail (size 266-326 x 511-625 mm, height <=400 mm, <=5 kg, 1 motor <=0.26 N m, <=4S drive battery,",6.5,RED))
    s.append(text(8,174,"kill switch, 5 cm soft front bumper, 12 x 12 cm signature panel, no GPS, all computing on board): fix and re-inspect.",6.5,RED))
    s.append(text(8,188,"Amber boxes = the three places a team can be stopped. Every date is the organisers' own and marked 'subject to change'.",6.5,GREY))
    s.append('</svg>'); return "".join(s)

def org():
    W,H=520,158
    s=[f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">',DEFS]
    s.append(box(150,4,220,30,"Ahmedabad University (SEAS)","Assoc. Dean approval, funding, purchase, travel",fill="#dfe7f2"))
    s.append(box(20,48,150,34,"Prof. Amol Gedam","Faculty mentor, power electronics,\nsafety sign-off, travel lead",fill="#e3f1e6",stroke=GREEN,tc=GREEN))
    s.append(box(185,48,150,34,"Diyan Patel","Team lead: perception, simulation,\nGPU compute (BFMC exp.)",fill="#dfe7f2"))
    s.append(box(350,48,160,34,"Samarth Prashant Bankar","Technical mentor: author of BFMC\n2026 Brain + Embedded stack",fill="#e3f1e6",stroke=GREEN,tc=GREEN))
    s.append(f'<line x1="260" y1="34" x2="260" y2="48" stroke="{GREY}" stroke-width="0.9"/>')
    s.append(f'<line x1="95" y1="41" x2="430" y2="41" stroke="{GREY}" stroke-width="0.9"/><line x1="95" y1="41" x2="95" y2="48" stroke="{GREY}"/><line x1="430" y1="41" x2="430" y2="48" stroke="{GREY}"/>')
    kids=[("Dhairya Sanathara","Integration, registration,\nbudgets, documentation"),("Philip Ryan Rocha","Visual-inertial odometry,\nbenchmarks"),("Hirva Vekariya","Daily data + test lead:\nsim vs real bridge"),("Vehicle, embedded,\nelectrical","STM32 safety, power,\nchassis (shared)")]
    s.append(f'<line x1="260" y1="82" x2="260" y2="92" stroke="{GREY}"/><line x1="75" y1="92" x2="445" y2="92" stroke="{GREY}"/>')
    for i,(t,sub) in enumerate(kids):
        x=10+i*125; s.append(f'<line x1="{x+65}" y1="92" x2="{x+65}" y2="100" stroke="{GREY}"/>')
        s.append(box(x,100,120,36,t,sub,fill="#fdf3e1" if "Hirva" in t else LIGHT))
    s.append(text(10,152,"Advisers: Prof. Shweta Agarwala (materials, chassis), Prof. Sanjay Chaudhary (Associate Dean, funding). AU HPC team for simulation compute.",6.6,GREY))
    s.append('</svg>'); return "".join(s)

def gantt():
    import datetime as dt
    d0=dt.date(2026,12,1); d1=dt.date(2027,6,30); W,H=520,215; x0,x1=128,512
    X=lambda d:x0+(d-d0).days/(d1-d0).days*(x1-x0)
    D=lambda m,d,y=2027: dt.date(y,m,d)
    s=[f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">']
    months=[(2026,12,"Dec")]+[(2027,m,n) for m,n in zip(range(1,7),["Jan","Feb","Mar","Apr","May","Jun"])]
    for y,m,n in months:
        xx=X(dt.date(y,m,1)); s.append(f'<line x1="{xx}" y1="12" x2="{xx}" y2="{H-6}" stroke="#dde3ec" stroke-width="0.5"/>'); s.append(text(xx+3,9,n,7,GREY))
    rows=[("TEAM: buy + build (V0-V3)",D(12,20,2026),D(2,20),NAVY,"V0 buy 20 Dec, V1 15 Jan, V2 freeze 5 Feb, V3 own chassis 20 Feb"),
          ("TEAM: A/B test, video (V4-V5)",D(2,20),D(3,15),NAVY,"V4 10 Mar, V5 video + list 15 Mar"),
          ("TEAM: race-ready (V6)",D(3,15),D(4,30),NAVY,"V6 30 Apr"),
          ("TEAM: freeze + daily drills",D(4,30),D(5,22),TEAL,""),
          ("OFFICIAL: race registration",D(2,4),D(4,18),RED,"4 Feb - 18 Apr (video + list due at close)"),
          ("OFFICIAL: ICRA registration",D(2,1),D(4,9),RED,"opens early Feb; full refund until 9 Apr"),
          ("OFFICIAL: race week",D(5,24),D(5,28),RED,"24-28 May, COEX Seoul"),
          ("ADMIN: passports + IEEE/RAS",D(12,16,2026),D(1,31),GREEN,"check 6-month validity; join IEEE + RAS"),
          ("ADMIN: travel sanction, letters",D(1,5),D(2,15),GREEN,"NOC, bonafide, funding letter"),
          ("ADMIN: flights + hotel",D(2,5),D(3,10),GREEN,"after paid registration"),
          ("ADMIN: visas (BLS Mumbai)",D(2,20),D(4,15),GREEN,"C-3-1, 10 working days; last safe ~25 Apr"),
          ("AFTER: report + papers",D(5,29),D(6,30),AMBER,"post-event report, paper drafts")]
    for i,(lab,a,b,c,note) in enumerate(rows):
        y=18+i*15.5
        s.append(text(4,y+8,lab,6.6,"#1b2333"))
        s.append(f'<rect x="{X(a):.1f}" y="{y+1}" width="{max(3,X(b)-X(a)):.1f}" height="9" rx="2" fill="{c}" opacity="0.85"/>')
        if note:
            tx=X(b)+3; anc="start"
            if tx>420: tx=X(a)-3; anc="end"
            s.append(text(tx,y+8,note,6.1,GREY,anc))
    for d,l in [(D(5,26),"race")]:
        pass
    s.append('</svg>'); return "".join(s)

def budget(tot):
    # tot: list of (label, low, high, color) in lakh; stacked bars for Low and High
    W,H=520,150; x0=40; x1=505
    mx=max(sum(r[2] for r in tot),1)*1.05
    X=lambda v:x0+v/mx*(x1-x0)
    s=[f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">']
    for v in range(0,int(mx)+1,5):
        s.append(f'<line x1="{X(v)}" y1="8" x2="{X(v)}" y2="92" stroke="#dde3ec" stroke-width="0.5"/>'); s.append(text(X(v),100,f"₹{v} L",6.5,GREY,"middle"))
    for j,(name,idx) in enumerate([("Low",1),("Typical",3),("High",2)]):
        y=10+j*27; acc=0
        s.append(text(x0-4,y+12,name,7.2,"#1b2333","end","bold"))
        for r in tot:
            v=r[idx]; 
            if v<=0: continue
            s.append(f'<rect x="{X(acc):.1f}" y="{y}" width="{X(acc+v)-X(acc):.1f}" height="18" fill="{r[4]}"/>'); acc+=v
        s.append(text(X(acc)+3,y+12,f"₹{acc:.1f} lakh",7.2,NAVY,"start","bold"))
    lx=x0; ly=115
    for r in tot:
        s.append(f'<rect x="{lx}" y="{ly}" width="8" height="8" fill="{r[4]}"/>'); s.append(text(lx+11,ly+7,r[0],6.4)); lx+=len(r[0])*3.2+24
        if lx>440: lx=x0; ly+=12
    s.append('</svg>'); return "".join(s)

def research():
    W,H=520,175
    s=[f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">',DEFS]
    s.append(box(170,4,180,26,"One car, one dataset, four disciplines","every run logged by the data/test lead",fill="#dfe7f2"))
    cols=[("Materials science",["6061-T6 vs carbon-fibre deck:","mass, stiffness, crash damage","Printed PETG/TPU mounts","under repeated impact","Tyre compound vs grip on","off-road surfaces (6 sets, 3 levels)"]),
          ("Mechanical + control",["CoG height vs rollover on ramps","(stock vs own chassis A/B)","Traction control from two hall","sensors (front/rear slip)","Terrain-aware MPC / MPCC","on non-planar tracks"]),
          ("Computer science",["Real-time ROS 2 on embedded","Jetson: latency budgets","3-layer safety: 100 ms","STM32 dead-man watchdog","Sim-to-real transfer and","reproducible test pipeline"]),
          ("Computer vision",["Stereo visual-inertial odometry","on rough terrain (2x D435i)","Depth to 2.5D height map:","ramps vs obstacles","Opponent detection and","tracking for overtaking"])]
    for i,(t,ls) in enumerate(cols):
        x=6+i*129; s.append(arrow(260,30,x+60,44))
        s.append(box(x,44,122,20,t,"",fill="#e3f1e6",stroke=GREEN,tc=GREEN))
        for k,l in enumerate(ls): s.append(text(x+4,76+k*9.5,l,6.5,"#1b2333","start","bold" if k%2==0 else "normal"))
    s.append(text(6,140,"Output path: internal technical reports (7 written) -> workshop paper or poster at ICRA/IROS-family workshops -> journal/letters version",6.6,TEAL,"start","bold"))
    s.append(text(6,150,"(e.g. IEEE RA-L) with an open dataset. Venues and deadlines to be confirmed per call. No paper is promised as accepted.",6.6,TEAL))
    s.append(text(6,163,"Note: ICRA 2027 main paper deadline has passed; RAS student travel grants need an accepted paper, so they do not fund this trip.",6.4,GREY))
    s.append('</svg>'); return "".join(s)
