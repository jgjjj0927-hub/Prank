copy /y "R:\Recovery\WindowsRE\Winre.wim" "C:\Windows\System32\Recovery\Winre.wim"
dir R:\ /s /b /a | findstr /i winre > %TEMP%\winre_path.txt
notepad %TEMP%\winre_path.txt
