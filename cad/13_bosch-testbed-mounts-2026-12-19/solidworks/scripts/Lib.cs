// RR27 part builder: thin layer over the SolidWorks API. All inputs mm, car frame: X forward, Y left, Z up.
// SolidWorks axes: X = car Y (left), Y = car Z (up), Z = car X (forward) so the standard Front/Top/Right views are the car's.
using System; using System.IO; using System.Linq; using System.Collections.Generic; using System.Threading; using System.Globalization;
using System.Runtime.InteropServices; using SolidWorks.Interop.sldworks; using SolidWorks.Interop.swconst;
public class Loop { public string kind; public double[][] p; public double r; public double cx, cy; }
public static class G {
 public static ISldWorks sw; static readonly string HOME_=System.IO.Path.GetFullPath(System.AppDomain.CurrentDomain.BaseDirectory+@"..\"); public static string Root=System.Environment.GetEnvironmentVariable("RR_ROOT")??HOME_; // RR_ROOT = test copy
 public static string DimFile=Root+"RR27-TB_dimensions.txt"; public static Dictionary<string,double> D=new Dictionary<string,double>();
 public const string TP=@"C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2027\templates\Part.PRTDOT", TA=@"C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2027\templates\Assembly.ASMDOT";
 [System.Runtime.InteropServices.DllImport("ole32.dll")] static extern int GetRunningObjectTable(int r,out System.Runtime.InteropServices.ComTypes.IRunningObjectTable t);
 [System.Runtime.InteropServices.DllImport("ole32.dll")] static extern int CreateBindCtx(int r,out System.Runtime.InteropServices.ComTypes.IBindCtx c);
 // only the SolidWorks whose process id is in sw.pid (the one run.sh started), never a window the user opened
 static ISldWorks Mine(){ string want="SolidWorks_PID_"+File.ReadAllText(HOME_+@"scripts\sw.pid").Trim(); System.Runtime.InteropServices.ComTypes.IRunningObjectTable t; GetRunningObjectTable(0,out t); System.Runtime.InteropServices.ComTypes.IEnumMoniker en; t.EnumRunning(out en); var mk=new System.Runtime.InteropServices.ComTypes.IMoniker[1]; while(en.Next(1,mk,IntPtr.Zero)==0){ System.Runtime.InteropServices.ComTypes.IBindCtx bc; CreateBindCtx(0,out bc); string n; mk[0].GetDisplayName(bc,null,out n); if(n==want){ object o; t.GetObject(mk[0],out o); return (ISldWorks)o; } } throw new Exception("not found "+want); }
 public static void Connect(){ for(int i=0;i<40&&sw==null;i++){ try{ sw=Mine(); }catch{ Thread.Sleep(3000);} }
  for(int i=0;i<60;i++){ try{ if(sw.StartupProcessCompleted) break;}catch{} Thread.Sleep(2000);} sw.Visible=true; try{ if(sw.FrameWidth<1500){ sw.FrameState=0; sw.FrameLeft=40; sw.FrameTop=20; sw.FrameWidth=1800; sw.FrameHeight=1000; } }catch{}
  sw.SetUserPreferenceToggle((int)swUserPreferenceToggle_e.swInputDimValOnCreate,false); LoadDims(); }
 public static string Eq(string e){ return System.Text.RegularExpressions.Regex.Replace(e,@"\$(\w+)","\"$1\""); }
 public static double Ev(string e){ string q=System.Text.RegularExpressions.Regex.Replace(e.Replace("$",""),@"[A-Za-z]\w*",k=>"("+D[k.Value].ToString("R",CultureInfo.InvariantCulture)+")"); var t=new System.Data.DataTable(); t.Locale=CultureInfo.InvariantCulture; return Convert.ToDouble(t.Compute(q,""),CultureInfo.InvariantCulture); }
 public static void LoadDims(){ foreach(var l in File.ReadAllLines(DimFile)){ var s=l.Split('\''); int i=s[0].IndexOf('='); if(i<0) continue; string k=s[0].Substring(0,i).Trim().Trim('"'); string v=s[0].Substring(i+1).Replace("mm","").Replace("\"","").Trim(); if(v!="") D[k]=Ev(v); } }
 public static void Log(string s){ Console.WriteLine(s); File.AppendAllText(Root+"build_log.txt",DateTime.Now.ToString("HH:mm:ss ")+s+"\r\n"); }
 public static double[] V(params double[] a){ return a; }
 public static double Rad(double d){ return d*Math.PI/180; }
}
public partial class Pt {
 public ISldWorks sw; public IModelDoc2 m; public string name; public List<string> err=new List<string>(); ISketchManager sm; IFeatureManager fm; double[] T; string pl; double off; int nf=0; public int Lim=40; DateTime t0=DateTime.Now;
 public bool full=System.Environment.GetEnvironmentVariable("RR_NOFULL")==null; int ents=0; // fully define sketches
 public Pt(string n,string path){ name=n; sw=G.sw; int e=0,w=0; m=(IModelDoc2)sw.OpenDoc6(System.IO.Path.GetFullPath(path),1,1,"",ref e,ref w); sm=m.SketchManager; fm=m.FeatureManager; } // open an existing part
 public Pt(string n){ name=n; sw=G.sw; m=(IModelDoc2)sw.NewDocument(G.TP,0,0,0); sm=m.SketchManager; fm=m.FeatureManager;
  m.Extension.SetUserPreferenceInteger((int)swUserPreferenceIntegerValue_e.swUnitSystem,0,(int)swUnitSystem_e.swUnitSystem_MMGS);
  sw.CommandInProgress=true; fm.EnableFeatureTree=false; ((IModelView)m.ActiveView).EnableGraphicsUpdate=false; // before the link: it redraws once per dimension
  if(!n.StartsWith("HW_")){ var eq=m.GetEquationMgr(); eq.FilePath=G.DimFile; eq.LinkToFile=true; eq.UpdateValuesFromExternalEquationFile(); } Tk("new part"); }
 // ---- loops
 public static Loop C(double x,double y,double r){ return new Loop{kind="C",cx=x,cy=y,r=r}; }
 public static Loop P(double r,params double[] xy){ var l=new List<double[]>(); for(int i=0;i+1<xy.Length;i+=2) l.Add(new[]{xy[i],xy[i+1]}); return new Loop{kind="P",p=l.ToArray(),r=r}; }
 public static Loop R(double x0,double y0,double x1,double y1,double r){ return P(r,x0,y0,x1,y0,x1,y1,x0,y1); }
 public static Loop S(params double[] xy){ var l=P(0,xy); l.kind="S"; return l; }              // closed spline
 public static Loop Open(params double[] xy){ var l=P(0,xy); l.kind="O"; return l; }           // open spline
 public static Loop Hex(double cx,double cy,double af,double rot){ var q=new double[12]; for(int i=0;i<6;i++){ double a=G.Rad(60*i+30+rot); q[2*i]=cx+af/Math.Sqrt(3)*Math.Cos(a); q[2*i+1]=cy+af/Math.Sqrt(3)*Math.Sin(a);} return P(0,q); }
 public static Loop Slot(double x0,double y0,double x1,double y1,double w){ double dx=x1-x0,dy=y1-y0,L=Math.Sqrt(dx*dx+dy*dy); dx/=L; dy/=L; double h=w/2*0.999; double nx=-dy*w/2,ny=dx*w/2; double ex=dx*w/2,ey=dy*w/2;
   return P(h,x0-ex-nx,y0-ey-ny,x1+ex-nx,y1+ey-ny,x1+ex+nx,y1+ey+ny,x0-ex+nx,y0-ey+ny); }
 public static double[] In(double d,params double[] q){ int n=q.Length/2; double ar=0; for(int i=0;i<n;i++){ int j=(i+1)%n; ar+=q[2*i]*q[2*j+1]-q[2*j]*q[2*i+1]; } double sg=ar>0?1:-1; var o=new double[2*n];
   for(int i=0;i<n;i++){ int a=(i+n-1)%n,b=(i+1)%n; double ux=q[2*i]-q[2*a],uy=q[2*i+1]-q[2*a+1],vx=q[2*b]-q[2*i],vy=q[2*b+1]-q[2*i+1]; double lu=Math.Sqrt(ux*ux+uy*uy),lv=Math.Sqrt(vx*vx+vy*vy); ux/=lu;uy/=lu;vx/=lv;vy/=lv;
    double n1x=-uy*sg,n1y=ux*sg,n2x=-vy*sg,n2y=vx*sg; double k=1+n1x*n2x+n1y*n2y; o[2*i]=q[2*i]+d*(n1x+n2x)/k; o[2*i+1]=q[2*i+1]+d*(n1y+n2y)/k; } return o; }
 // ---- sketch:  plane XY(x,y) YZ(y,z) XZ(x,z) in car axes
 public static double[] Lift(string pl,double off,double a,double b){ return pl=="XY"?new[]{a,b,off}: pl=="YZ"?new[]{off,a,b}: new[]{a,off,b}; }
 public static double[] ToSw(double[] c){ return new[]{c[1]/1000,c[2]/1000,c[0]/1000}; }
 public static string PlaneName(string pl){ return pl=="XY"?"Top Plane":pl=="YZ"?"Front Plane":"Right Plane"; }
 double[] S2(double a,double b){ var q=ToSw(Lift(pl,off,a,b)); double s=T[12]; return new[]{ (q[0]*T[0]+q[1]*T[3]+q[2]*T[6])*s+T[9], (q[0]*T[1]+q[1]*T[4]+q[2]*T[7])*s+T[10] }; }
 public double nsgn; // sketch normal along + car axis?
 public bool Sel(string n,string t,bool app,int mark){ return m.Extension.SelectByID2(n,t,0,0,0,app,mark,null,0); }
 public string Plane(string p,double o,string nm){ if(Math.Abs(o)<1e-9) return PlaneName(p); m.ClearSelection2(true); Sel(PlaneName(p),"PLANE",false,0);
  var f=(IFeature)fm.InsertRefPlane(8|(o<0?256:0),Math.Abs(o)/1000,0,0,0,0); if(f==null){ err.Add("plane "+nm); return null; } if(nm!=null) f.Name=nm; nm=f.Name; return nm; }
 public void Begin(string p,double o,string planeName){ m.ClearSelection2(true); if(!Sel(planeName,"PLANE",false,0)) err.Add("sel "+planeName); sm.InsertSketch(true); pl=p; off=o; var sk=m.GetActiveSketch2() as ISketch; T=(double[])sk.ModelToSketchTransform.ArrayData;
  int ax= p=="XY"?1:p=="YZ"?2:0; nsgn=Math.Sign(T[ax*3+2]); sm.AddToDB=true; sm.DisplayWhenAdded=false; }
 public void Ln(double[] a,double[] b){ var p=S2(a[0],a[1]); var q=S2(b[0],b[1]); if(Math.Abs(p[0]-q[0])+Math.Abs(p[1]-q[1])<2e-6) return; if(sm.CreateLine(p[0],p[1],0,q[0],q[1],0)==null) err.Add("line"); }
 public void Draw(Loop l){ ents+=l.kind=="P"?l.p.Length*(l.r>0?2:1):1; if(l.kind=="C"){ var c=S2(l.cx,l.cy); if(sm.CreateCircleByRadius(c[0],c[1],0,l.r/1000)==null) err.Add("circle"); return; }
  if(l.kind=="S"||l.kind=="O"){ var q=new List<double>(); foreach(var v in l.p){ var s=S2(v[0],v[1]); q.Add(s[0]); q.Add(s[1]); q.Add(0);} if(l.kind=="S"){ q.Add(q[0]); q.Add(q[1]); q.Add(0);} if(sm.CreateSpline2(q.ToArray(),false)==null) err.Add("spline"); return; }
  int n=l.p.Length; var A=new double[n][]; var B=new double[n][]; var M=new double[n][];
  for(int i=0;i<n;i++){ var c=l.p[i]; double rr=l.r; if(c.Length>2) rr=c[2]; var a=l.p[(i+n-1)%n]; var b=l.p[(i+1)%n]; double ax=a[0]-c[0],ay=a[1]-c[1],bx=b[0]-c[0],by=b[1]-c[1]; double la=Math.Sqrt(ax*ax+ay*ay),lb=Math.Sqrt(bx*bx+by*by); ax/=la;ay/=la;bx/=lb;by/=lb;
   double cs=Math.Max(-1,Math.Min(1,ax*bx+ay*by)),th=Math.Acos(cs); if(rr<=0||Math.PI-th<0.02){ A[i]=B[i]=c; continue; } double t=rr/Math.Tan(th/2); double mx=Math.Min(la,lb)*0.49; if(t>mx){ t=mx; rr=t*Math.Tan(th/2);} 
   A[i]=new[]{c[0]+ax*t,c[1]+ay*t}; B[i]=new[]{c[0]+bx*t,c[1]+by*t}; double hx=ax+bx,hy=ay+by,hl=Math.Sqrt(hx*hx+hy*hy); double d=rr/Math.Sin(th/2)-rr; M[i]=new[]{c[0]+hx/hl*d,c[1]+hy/hl*d}; }
  for(int i=0;i<n;i++){ if(M[i]!=null){ var p=S2(A[i][0],A[i][1]); var q=S2(B[i][0],B[i][1]); var k=S2(M[i][0],M[i][1]); if(sm.Create3PointArc(p[0],p[1],0,q[0],q[1],0,k[0],k[1],0)==null) err.Add("arc"); } Ln(B[i],A[(i+1)%n]); } }
 public string End(string nm){ sm.AddToDB=false; sm.DisplayWhenAdded=true; 
  int en=ents; ents=0; if(full&&en<=Lim){ try{ m.ClearSelection2(true); m.Extension.SelectByID2("Point1@Origin","EXTSKETCHPOINT",0,0,0,false,6,null,0); var o=((ISelectionMgr)m.SelectionManager).GetSelectedObject6(1,-1); int r=sm.FullyDefineSketch(true,true,1023,true,1,o,1,o,1,-1); }catch(Exception e){ err.Add("fd "+e.Message);} }
  m.ClearSelection2(true); sm.InsertSketch(true); var f=(IFeature)m.Extension.GetLastFeatureAdded(); if(f!=null&&nm!=null) f.Name=nm; Tk("  sk "+nm); return f==null?null:f.Name; }
 public string Sketch(string p,double o,string nm,params Loop[] ls){ string pn=Plane(p,o,nm+" plane"); Begin(p,o,pn); foreach(var l in ls) Draw(l); return End(nm+" sketch"); }
 // ---- features. a..b = absolute extent along the plane normal (car axis)
 DateTime tl=DateTime.Now; public static bool Trace=System.Environment.GetEnvironmentVariable("RR_TRACE")!=null; void Tk(string n){ if(Trace) Console.WriteLine("   . "+n+" "+(DateTime.Now-tl).TotalSeconds.ToString("F1")+"s"); tl=DateTime.Now; }
 IFeature Fin(IFeature f,string nm,double[] col){ nf++; Tk(nm+(f==null?" FAILED":"")); if(f==null){ err.Add("FEATURE FAILED "+nm); m.ClearSelection2(true); return null; } if(nm!=null) f.Name=nm; if(col!=null) Col(f,col); return f; }
 public void Col(IFeature f,double[] c){ var v=c.Length>=9?c:new double[]{c[0],c[1],c[2],1,1,c.Length>3?c[3]:0.4,0.4,c.Length>4?c[4]:0,0}; f.SetMaterialPropertyValues2(v,1,null); }
 public IFeature Ext(string nm,string p,double a,double b,bool cut,params Loop[] ls){ return Ext(nm,p,a,b,cut,0,ls); }
 public IFeature Ext(string nm,string p,double a,double b,bool cut,double draft,Loop[] ls){ double lo=Math.Min(a,b),d=Math.Abs(b-a); Begin(p,0,PlaneName(p)); off=0; foreach(var l in ls) Draw(l); double ns=nsgn; string s=End(nm+" sketch"); Sel(s,"SKETCH",false,0);
  // start-from offset measured along the sketch normal; extrude toward + car axis
  bool st=Math.Abs(lo)>1e-9; double so=Math.Abs(lo)/1000; IFeature f; bool dirRev; bool flipOff;
  if(!cut){ dirRev=ns<0; flipOff=(lo<0)!=(ns<0); f=fm.FeatureExtrusion3(true,false,dirRev,0,0,d/1000,0,draft!=0,false,draft>0,false,G.Rad(Math.Abs(draft)),0,false,false,false,false,true,true,true,st?3:0,so,flipOff); }
  else { dirRev=ns>0; flipOff=(lo<0)!=(ns<0); f=fm.FeatureCut4(true,false,dirRev,0,0,d/1000,0,draft!=0,false,draft>0,false,G.Rad(Math.Abs(draft)),0,false,false,false,false,false,true,true,false,false,false,st?3:0,so,flipOff,false); }
  return Fin(f,nm,null); }
 public IFeature Rev(string nm,string p,double o,bool cut,double[] ax,double deg,params Loop[] ls){ string pn=Plane(p,o,nm+" plane"); Begin(p,o,pn); foreach(var l in ls) Draw(l); var u=S2(ax[0],ax[1]); var v=S2(ax[2],ax[3]); var cl=(ISketchSegment)sm.CreateCenterLine(u[0],u[1],0,v[0],v[1],0); string s=End(nm+" sketch");
  m.ClearSelection2(true); Sel(s,"SKETCH",false,0); var sk=(ISketch)((IFeature)((IPartDoc)m).FeatureByName(s)).GetSpecificFeature2(); foreach(object g in (object[])sk.GetSketchSegments()){ var q=(ISketchSegment)g; if(q.ConstructionGeometry){ ((ISketchSegment)g).Select4(true,MarkSel(16)); break; } }
  return Fin(fm.FeatureRevolve2(true,true,false,cut,false,false,0,0,G.Rad(deg),0,false,false,0,0,0,0,0,true,true,true),nm,null); }
 ISelectData MarkSel0(int k){ var d=((ISelectionMgr)m.SelectionManager).CreateSelectData(); d.Mark=k; return d; } SelectData MarkSel(int k){ return (SelectData)MarkSel0(k); }
 public IFeature Loft(string nm,bool cut,bool tanEnds,params string[] sk){ m.ClearSelection2(true); foreach(var s in sk) if(!Sel(s,"SKETCH",true,1)) err.Add("loft sel "+s);
  IFeature f=cut?fm.InsertCutBlend(false,true,false,1,0,0,false,0,0,0,true,true):fm.InsertProtrusionBlend2(false,true,false,1,0,0,1,1,true,true,false,0,0,0,true,true,true,0); return Fin(f,nm,null); }
 public IFeature Sweep(string nm,string path,double dia){ m.ClearSelection2(true); if(!Sel(path,"SKETCH",false,4)) if(!Sel(path,"REFERENCECURVES",false,4)) err.Add("sweep sel"); return Fin(fm.InsertProtrusionSwept4(false,false,0,false,false,0,0,false,0,0,0,0,true,true,true,0,true,true,dia/1000,0),nm,null); }
 public delegate bool EP(double[] mid,double len,IEdge e);
 public delegate bool FP(double[] c,double[] n,double area,IFace2 f); // centre, normal (car axes), mm2
 static double[] Car(double x,double y,double z){ return new[]{z*1000,x*1000,y*1000}; }
 public IEnumerable<IBody2> Bodies(){ var b=(object[])((IPartDoc)m).GetBodies2(0,false); return b==null?new IBody2[0]:b.Cast<IBody2>(); }
 public List<IEdge> Edges(EP t){ var r=new List<IEdge>(); foreach(var b in Bodies()) foreach(object o in (object[])b.GetEdges()){ var e=(IEdge)o; double[] mid; double len; if(!EInfo(e,out mid,out len)) continue; if(t(mid,len,e)) r.Add(e);} return r; }
 public static bool EInfo(IEdge e,out double[] mid,out double len){ mid=null; len=0; try{ var cp=(CurveParamData)e.GetCurveParams3(); var c=(ICurve)e.GetCurve(); double a=cp.UMinValue,b=cp.UMaxValue; len=c.GetLength3(a,b)*1000; var q=(double[])c.Evaluate2((a+b)/2,0); mid=Car(q[0],q[1],q[2]); return true;}catch{return false;} }
 public IFeature Fil(string nm,double r,EP t){ var es=Edges(t); if(es.Count==0){ err.Add("no edges "+nm); return null; } m.ClearSelection2(true); foreach(var e in es) ((IEntity)e).Select4(true,MarkSel(1));
  var f=fm.FeatureFillet3(195,r/1000,0,0,0,0,0,null,null,null,null,null,null,null) as IFeature; return Fin(f,nm,null); }
 public IFeature Cham(string nm,double r,EP t){ var es=Edges(t); if(es.Count==0){ err.Add("no edges "+nm); return null; } m.ClearSelection2(true); foreach(var e in es) ((IEntity)e).Select4(true,MarkSel(0)); return Fin(fm.InsertFeatureChamfer(4,1,r/1000,Math.PI/4,0,0,0,0),nm,null); }
 public List<IFace2> Faces(FP t){ var r=new List<IFace2>(); foreach(var b in Bodies()) foreach(object o in (object[])b.GetFaces()){ var f=(IFace2)o; var bx=(double[])f.GetBox(); var n=(double[])f.Normal; if(t(Car((bx[0]+bx[3])/2,(bx[1]+bx[4])/2,(bx[2]+bx[5])/2),new[]{n[2],n[0],n[1]},f.GetArea()*1e6,f)) r.Add(f);} return r; }
 public bool Shell(string nm,double t,FP fp){ var fs=Faces(fp); if(fs.Count==0){ err.Add("no faces "+nm); return false; } m.ClearSelection2(true); foreach(var f in fs) ((IEntity)f).Select4(true,MarkSel(1)); m.InsertFeatureShell(t/1000,false); var l=(IFeature)m.Extension.GetLastFeatureAdded(); bool ok=l!=null&&l.GetTypeName2()=="Shell"; nf++; if(!ok) err.Add("SHELL FAILED"); else l.Name=nm; return ok; }
 public void Axis(string nm,string p1,double o1,string p2,double o2){ string a=Plane(p1,o1,nm+" pA"),b=Plane(p2,o2,nm+" pB"); m.ClearSelection2(true); Sel(a,"PLANE",false,0); Sel(b,"PLANE",true,0); if(!m.InsertAxis2(true)){ err.Add("axis "+nm); return; } var f=(IFeature)m.Extension.GetLastFeatureAdded(); f.Name=nm; }
 public IFeature CPat(string nm,string axis,int n,params string[] fs){ m.ClearSelection2(true); Sel(axis,"AXIS",false,1); foreach(var s in fs) if(!Sel(s,"BODYFEATURE",true,4)) err.Add("pat sel "+s); return Fin(fm.FeatureCircularPattern4(n,2*Math.PI,false,"NULL",false,true,false),nm,null); }
 public IFeature Mir(string nm,string p,params string[] fs){ m.ClearSelection2(true); Sel(PlaneName(p),"PLANE",false,2); foreach(var s in fs) if(!Sel(s,"BODYFEATURE",true,1)) err.Add("mir sel "+s); return Fin(fm.InsertMirrorFeature2(false,false,true,false,0),nm,null); }
 // link: every dimension of feature/sketch whose value equals the global (or half/double of it) follows RR27_dimensions.txt
 public void Link(string feat,params string[] gs){ var f=(IFeature)((IPartDoc)m).FeatureByName(feat); if(f==null){ err.Add("link? "+feat); return; } int k=0; var dd=(IDisplayDimension)f.GetFirstDisplayDimension(); while(dd!=null){ var d=(IDimension)dd.GetDimension2(0); double v=Math.Abs(d.GetSystemValue3(1,null) is double[]?((double[])d.GetSystemValue3(1,null))[0]*1000:0);
   foreach(var g in gs){ double w=Math.Abs(G.D[g]); string ex=null, q=G.D[g]<0?"abs(\""+g+"\")":"\""+g+"\""; if(Math.Abs(v-w)<1e-4) ex=q; else if(Math.Abs(v-w/2)<1e-4) ex=q+" / 2"; else if(Math.Abs(v-2*w)<1e-4) ex=q+" * 2"; if(ex!=null){ string fn=d.FullName; fn=fn.Substring(0,fn.LastIndexOf('@')); int r=m.GetEquationMgr().Add2(-1,"\""+fn+"\" = "+ex,true); if(r>=0)k++; else err.Add("eq "+fn); break; } }
   dd=(IDisplayDimension)f.GetNextDisplayDimension(dd); } links+=k; }
 // text in the open sketch, then a cut going down from z
 public string Engrave(string t,double x,double y,double h){ var q=S2(x,y); var o=(ISketchText)m.InsertSketchText(q[0],q[1],0,t,0,0,0,100,100); if(o!=null){ var tf=(TextFormat)o.GetTextFormat(); tf.CharHeight=h/1000; o.SetTextFormat(false,tf); } string s=End("ID text sketch"); return o==null?null:s; }
 public void CutUp(string s,double z,double d){ m.ClearSelection2(true); Sel(s,"SKETCH",false,0); Fin(fm.FeatureCut4(true,false,false,0,0,d/1000,0,false,false,false,false,0,0,false,false,false,false,false,true,true,false,false,false,0,0,false,false),"ID engraving",null); }
 public int links=0;
 public void Prop(string k,string v){ ((ICustomPropertyManager)m.Extension.get_CustomPropertyManager("")).Add3(k,30,v,2); }
 public void Mat(string mat){ ((IPartDoc)m).SetMaterialPropertyName2("","SOLIDWORKS Materials",mat); }
 public void Color(params double[] c){ var v=new double[]{c[0],c[1],c[2],1,1,c.Length>3?c[3]:0.4,0.4,c.Length>4?c[4]:0,0}; m.MaterialPropertyValues=v; }
 public double[] Box(){ var b=(double[])((IPartDoc)m).GetPartBox(true); return new[]{b[2]*1000,b[0]*1000,b[1]*1000,b[5]*1000,b[3]*1000,b[4]*1000}; }
 public double Vol(){ double v=0; foreach(var b in Bodies()) v+=((double[])b.GetMassProperties(1))[3]*1e6; return v; }
 public bool Save(string desc,string verify){ Prop("Description",desc); Prop("VERIFY",verify); Prop("Project","RR27-TB Bosch test bed"); m.ForceRebuild3(false); int bad=0; var f=(IFeature)m.FirstFeature(); while(f!=null){ bool w; if(f.GetErrorCode2(out w)!=0&&!w){ bad++; err.Add("feat err "+f.Name);} f=(IFeature)f.GetNextFeature(); }
  HidePlanes(); fm.EnableFeatureTree=true; ((IModelView)m.ActiveView).EnableGraphicsUpdate=true; sw.CommandInProgress=false; m.ShowNamedView2("",7); m.ViewZoomtofit2(); string o=G.Root+@"parts\"+name+".SLDPRT"; Png(G.Root+@"pngs\"+name+".png",7); int e=0,w2=0; bool ok=m.Extension.SaveAs(o,0,1,null,ref e,ref w2); var b=Box();
  G.Log((ok&&err.Count==0?"OK   ":ok?"WARN ":"FAIL ")+name+"  bodies "+Bodies().Count()+"  cm3 "+Vol().ToString("F2")+"  box "+string.Join(" ",b.Select(x=>x.ToString("F1")))+"  links "+links+"  "+(DateTime.Now-t0).TotalSeconds.ToString("F0")+"s"+(err.Count>0?"  !! "+string.Join("; ",err.Distinct()):"")); return ok&&err.Count==0; }
 void HidePlanes(){ var f=(IFeature)m.FirstFeature(); m.ClearSelection2(true); int n=0; while(f!=null){ if(f.GetTypeName2()=="RefPlane"){ f.Select2(n>0,0); n++; } f=(IFeature)f.GetNextFeature(); } if(n>0) m.BlankRefGeom(); m.ClearSelection2(true);
   f=(IFeature)m.FirstFeature(); n=0; while(f!=null){ if(f.GetTypeName2()=="ProfileFeature"){ f.Select2(n>0,0); n++; } f=(IFeature)f.GetNextFeature(); } if(n>0) m.BlankSketch(); m.ClearSelection2(true);
   f=(IFeature)m.FirstFeature(); n=0; while(f!=null){ if(f.GetTypeName2()=="RefAxis"){ f.Select2(n>0,0); n++; } f=(IFeature)f.GetNextFeature(); } if(n>0) m.BlankRefGeom(); m.ClearSelection2(true); }
 public void Png(string file,int view){ if(view>0){ m.ShowNamedView2("",view);} m.ViewZoomtofit2(); m.GraphicsRedraw2(); int e=0,w=0; m.Extension.SaveAs(file,0,1,null,ref e,ref w); }
 public void Close(){ sw.CloseDoc(m.GetTitle()); }
}
