param($h) # press one button given its window handle
Add-Type -TypeDefinition 'using System;using System.Runtime.InteropServices;public class K{[DllImport("user32.dll")]public static extern bool PostMessage(IntPtr h,uint m,IntPtr w,IntPtr l);}'
$b=[IntPtr][int64]$h; [K]::PostMessage($b,0x201,[IntPtr]1,[IntPtr]0xA000A)|Out-Null; [K]::PostMessage($b,0x202,[IntPtr]0,[IntPtr]0xA000A)|Out-Null
