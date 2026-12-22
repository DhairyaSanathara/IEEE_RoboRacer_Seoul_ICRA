# my tools wait for start-up themselves; this only answers the known OpenGL question in MY SolidWorks
for($i=0;$i -lt 12;$i++){ & "$PSScriptRoot\dlg.ps1" | Out-Null; Start-Sleep 5 } "READY"
