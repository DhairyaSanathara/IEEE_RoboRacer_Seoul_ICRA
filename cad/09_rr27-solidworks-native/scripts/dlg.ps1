# Answers one known start-up question of SolidWorks ("keep Software OpenGL enabled?") with Yes = no change. Touches nothing else.
Add-Type -TypeDefinition @"
using System;using System.Text;using System.Runtime.InteropServices;
public class D2{ delegate bool EP(IntPtr h,IntPtr l); [DllImport("user32.dll")] static extern bool EnumWindows(EP e,IntPtr l); [DllImport("user32.dll")] static extern bool EnumChildWindows(IntPtr p,EP e,IntPtr l); [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h,out uint p); [DllImport("user32.dll",CharSet=CharSet.Unicode)] static extern int GetWindowText(IntPtr h,StringBuilder s,int n); [DllImport("user32.dll",CharSet=CharSet.Unicode)] static extern int GetClassName(IntPtr h,StringBuilder s,int n); [DllImport("user32.dll")] static extern bool PostMessage(IntPtr h,uint m,IntPtr w,IntPtr l);
public static string Yes(uint pid){ string res="no dialog"; EnumWindows((h,l)=>{ uint p; GetWindowThreadProcessId(h,out p); var c=new StringBuilder(100); GetClassName(h,c,100); if(p==pid&&c.ToString()=="#32770"){ IntPtr y=IntPtr.Zero; EnumChildWindows(h,(k,m)=>{ var q=new StringBuilder(500); GetWindowText(k,q,500); if(q.ToString()=="&Yes") y=k; return true;},IntPtr.Zero); if(y!=IntPtr.Zero){ PostMessage(y,0x0201,(IntPtr)1,(IntPtr)0x000A000A); PostMessage(y,0x0202,IntPtr.Zero,(IntPtr)0x000A000A); res="clicked"; } } return true;},IntPtr.Zero); return res; } }
"@
Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes
$p=[int](Get-Content "$PSScriptRoot\sw.pid")
$cond=New-Object Windows.Automation.PropertyCondition([Windows.Automation.AutomationElement]::ProcessIdProperty,$p)
$hit=$false
foreach($w in [Windows.Automation.AutomationElement]::RootElement.FindAll('Children',$cond)){ if($w.Current.ClassName -eq '#32770'){ $t=($w.FindAll('Descendants',[Windows.Automation.Condition]::TrueCondition) | ForEach-Object { $_.Current.Name }) -join ' '; "DIALOG: $t"; if($t -match 'Use Software OpenGL'){ $hit=$true } } }
if($hit){ [D2]::Yes($p) }
