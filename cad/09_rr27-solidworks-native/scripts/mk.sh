#!/bin/bash
cd "$(dirname "$0")"; m=$1; shift; /c/Windows/Microsoft.NET/Framework64/v4.0.30319/csc.exe -nologo -platform:x64 -nowarn:0168,0219,0414 -r:SolidWorks.Interop.sldworks.dll -r:SolidWorks.Interop.swconst.dll -out:$m.exe Lib.cs $m.cs Reg.cs Parts_*.cs || exit 1; ./$m.exe "$@"
