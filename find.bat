
[19:38:51] === prank start ===
[19:38:51] DBG sys.executable=C:\Users\User\DOWNLO~1\prank.3\python.exe
[19:38:51] DBG sys.argv[0]=C:\Users\User\DOWNLO~1\prank.3\prank.exe
[19:38:51] DBG module=C:\Users\User\Downloads\prank.3\prank.exe
[19:38:51] DBG real_exe=C:\Users\User\DOWNLO~1\prank.3\prank.exe
[19:38:51] admin ok
[19:38:52] run powershell rc=0
[19:38:52] run sc rc=5
[19:38:52] sc stop WinDefend failed rc=5 (protected)
[19:38:52] run sc rc=5
[19:38:52] sc stop WdNisSvc failed rc=5 (protected)
[19:38:52] run sc rc=1062
[19:38:52] sc stop Sense failed rc=1062 (protected)
[19:38:52] run sc rc=5
[19:38:52] sc stop SecurityHealthService failed rc=5 (protected)
[19:38:52] copied exe to payload: C:\Users\User\DOWNLO~1\prank.3\prank.exe
[19:38:52] copied assets: C:\Users\User\DOWNLO~1\prank.3\assets
[19:38:52] payload asset ok: scare.bmp
[19:38:52] payload asset ok: scream.wav
[19:38:52] payload ready: C:\Users\User\AppData\Local\Temp\prank_payload
[19:38:52] Winre found: C:\Windows\System32\Recovery\Winre.wim
[19:38:53] RUN: dism /Mount-Image /ImageFile:C:\Users\User\AppData\Local\Temp\winre_work\Winre.wim /Index:1 /MountDir:C:\Users\User\AppData\Local\Temp\winre_work\mount /ScratchDir:C:\Users\User\AppData\Local\Temp\winre_work\scratch
[19:39:22] RC=0 OUT=
CЁбвҐ¬  DISM
‚ҐабЁп: 10.0.26100.9549

Џ®¤Є«озҐ­ЁҐ ®Ўа § 

[                           1.0%                           ] 

[=                          2.0%                           ] 

[=                          3.0%                           ] 

[==                         4.0%                           ] 

[==                         5.0%                           ] 

[===                        6.0%                           ] 

[====                       7.0%                           ] 

 ERR=
[19:39:22] image asset ok: scare.bmp
[19:39:22] image asset ok: scream.wav
[19:39:22] startnet patched
[19:39:22] RUN: dism /Unmount-Image /MountDir:C:\Users\User\AppData\Local\Temp\winre_work\mount /Commit
