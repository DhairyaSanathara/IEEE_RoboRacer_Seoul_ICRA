$a=(Get-Process SLDWORKS); $c=$a.CPU; Start-Sleep 4; "responding $($a.Responding) cpu4s $((Get-Process SLDWORKS).CPU-$c)"
