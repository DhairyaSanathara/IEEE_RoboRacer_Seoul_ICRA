// RR27-TB additions: heights given as expressions of the dimension file ("$DECK_Z0+1"), linear pattern with skipped instances, text.
using System; using System.IO; using System.Linq; using System.Collections.Generic; using SolidWorks.Interop.sldworks; using SolidWorks.Interop.swconst;
public partial class Pt {
 public static double E(string e){ return G.Ev(e); }
 // extrude / cut between two expressions; depth and start offset follow the dimension file
 public IFeature X(string nm,string pl,string a,string b,bool cut,params Loop[] ls){ double va=E(a),vb=E(b); if(va>vb){ var t=a;a=b;b=t; var q=va;va=vb;vb=q; }
  var f=Ext(nm,pl,va,vb,cut,ls); if(f==null) return null; if(!a.Contains("$")&&!b.Contains("$")) return f; bool depth=false;
  foreach(var d in Dims(f)){ string fn=d.FullName; if(!fn.Split('@')[1].Equals(nm)) continue; double v=Math.Abs(Val(d)); string ex=null; if(!depth&&Math.Abs(v-(vb-va))<1e-4){ ex="("+b+") - ("+a+")"; depth=true; } else if(Math.Abs(v-Math.Abs(va))<1e-4&&a.Contains("$")) ex=va<0?"0 - ("+a+")":a; if(ex!=null&&ex.Contains("$")) Eqn(d,ex); }
  if(!depth) err.Add("no depth dim "+nm); return f; }
 public List<IDimension> Dims(IFeature f){ var r=new List<IDimension>(); var dd=(IDisplayDimension)f.GetFirstDisplayDimension(); while(dd!=null){ r.Add((IDimension)dd.GetDimension2(0)); dd=(IDisplayDimension)f.GetNextDisplayDimension(dd); } return r; }
 public static double Val(IDimension d){ var v=d.GetSystemValue3(1,null) as double[]; return v==null?0:v[0]*1000; }
 public void Eqn(IDimension d,string ex){ string fn=d.FullName; fn=fn.Substring(0,fn.LastIndexOf('@')); int r=m.GetEquationMgr().Add2(-1,"\""+fn+"\" = "+G.Eq(ex),true); if(r>=0) links++; else err.Add("eq "+fn); }
 public void LinkS(string feat,params string[] gs){ Link(feat+" sketch",gs); }
 // 2-direction pattern along car X (n1 x d1) and car Y (n2 x d2); skip = list of {i,j}
 public IFeature LPat(string nm,int n1,double d1,int n2,double d2,List<int[]> skip,params string[] fs){ m.ClearSelection2(true); Sel("Front Plane","PLANE",false,1); Sel("Right Plane","PLANE",true,2); foreach(var s in fs) if(!Sel(s,"BODYFEATURE",true,4)) err.Add("pat sel "+s);
  var f=(IFeature)fm.FeatureLinearPattern5(n1,d1/1000,n2,d2/1000,false,false,"NULL","NULL",false,false,false,false,false,false,false,false,false,false,0,0,false,false); if(f==null) return Fin(f,nm,null);
  if(skip!=null&&skip.Count>0){ var df=(ILinearPatternFeatureData)f.GetDefinition(); df.AccessSelections(m,null); df.SkippedItemArray=skip.Select(k=>k[0]*n2+k[1]).ToArray(); if(!f.ModifyDefinition(df,m,null)) err.Add("skip "+nm); } return Fin(f,nm,null); }
 // engraved label from reference/labels.txt (SolidWorks sketch text can only run across the car)
 public void Label(double z,double depth=0.6){ var l=new List<Loop>(); bool on=false; foreach(var r in System.IO.File.ReadAllLines(G.Root+@"reference\labels.txt")){ var w=r.Split(' '); if(w[0]=="LABEL"){ on=w[1]==name; continue; } if(on) l.Add(P(0,w.Skip(1).Select(v=>double.Parse(v,System.Globalization.CultureInfo.InvariantCulture)).ToArray())); } int lim=Lim; Lim=0; Ext("ID label","XY",z-depth,z+0.3,true,l.ToArray()); Lim=lim; }
 public void Relabel(double z){ foreach(var n in new[]{"ID engraving","ID label"}){ m.ClearSelection2(true); if(Sel(n,"BODYFEATURE",false,0)) m.Extension.DeleteSelection2(3); } Label(z); m.ForceRebuild3(false); }
 public void Text(string t,double x,double y,double z,double h,double depth){ string pn=Plane("XY",z,"ID plane"); Begin("XY",z,pn); double w=t.Length*h*0.62; string s=Engrave(t,x-w/2,y-h*0.36,h*1.35); if(s==null){ err.Add("text"); return; } CutUp(s,z,depth); }
 public static Loop[] Cs(double r,params double[] xy){ return Enumerable.Range(0,xy.Length/2).Select(i=>C(xy[2*i],xy[2*i+1],r)).ToArray(); }
 // 90 deg countersink (cone) at x,y: radius r0 at z0 growing to r1 at z1
 public IFeature Cone(string nm,bool cut,double x,double y,double z0,double r0,double z1,double r1){ return Rev(nm,"XZ",y,cut,new[]{x,z0-1,x,z1+1},360,P(0,x,z0,x+r0,z0,x+r1,z1,x,z1)); }
}
