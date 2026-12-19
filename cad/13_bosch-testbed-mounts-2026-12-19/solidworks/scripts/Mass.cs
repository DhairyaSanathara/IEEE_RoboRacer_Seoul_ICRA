// Puts the real (estimated or weighed) masses on parts whose CAD density means nothing: bought electronics, Bosch plates, the reference car.
using System; using System.IO; using SolidWorks.Interop.sldworks; using SolidWorks.Interop.swconst;
class MassTool { static int e=0,w=0;
 static void Set(string rel,double grams,double[] cg){ string f=Path.GetFullPath(G.Root+rel); var d=(IModelDoc2)G.sw.OpenDoc6(f,1,1,"",ref e,ref w); if(d==null){ G.Log("MASS cannot open "+rel); return; }
  var mp=(IMassProperty2)d.Extension.CreateMassProperty2(); var o=(IMassPropertyOverrideOptions)mp.GetOverrideOptions(); o.OverrideMass=true; bool a=o.SetOverrideMassValue(grams/1000),b=true; if(cg!=null){ o.OverrideCenterOfMass=true; b=o.SetOverrideCenterOfMassValue(new[]{cg[1]/1000,cg[2]/1000,cg[0]/1000},""); } bool c=mp.SetOverrideOptions(o,(int)swInConfigurationOpts_e.swAllConfiguration,null);
  ((ICustomPropertyManager)d.Extension.get_CustomPropertyManager("")).Add3("Mass note",30,grams+" g set by hand, weigh the real part and change it (Mass Properties, Override)",2);
  bool s=d.Save3(1,ref e,ref w); var q=(IMassProperty2)d.Extension.CreateMassProperty2(); var cc=(double[])q.CenterOfMass; G.Log("MASS "+rel+" set "+a+b+c+" saved "+s+" reads "+(q.Mass*1000).ToString("F1")+" g  CoG car axes "+(cc[2]*1000).ToString("F1")+" "+(cc[0]*1000).ToString("F1")+" "+(cc[1]*1000).ToString("F1")); G.sw.CloseDoc(d.GetTitle()); }
 [STAThread] static void Main(){ G.Connect();
  foreach(var l in File.ReadAllLines(G.Root+@"reference\masses.txt")){ if(l.Trim()==""||l[0]=='#') continue; var t=l.Split('|'); var ci=System.Globalization.CultureInfo.InvariantCulture; double[] cg=null; if(t.Length>2&&t[2].Trim()!=""){ var z=t[2].Trim().Split(' '); cg=new[]{double.Parse(z[0],ci),double.Parse(z[1],ci),double.Parse(z[2],ci)}; } try{ Set(t[0].Trim(),double.Parse(t[1],ci),cg); }catch(Exception x){ G.Log("EXC "+l+" "+x.Message); } } }
}
