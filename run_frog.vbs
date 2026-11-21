' Launch run_frog.bat with no console window.
' Paths are resolved from this script's own folder, so the shortcut that
' starts it can live anywhere and have any "Start in" directory.
Set fso = CreateObject("Scripting.FileSystemObject")
Set WshShell = CreateObject("WScript.Shell")
batPath = fso.BuildPath(fso.GetParentFolderName(WScript.ScriptFullName), "run_frog.bat")
WshShell.Run """" & batPath & """", 0, False
