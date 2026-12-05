copy /y "R:\Recovery\WindowsRE\Winre.wim" "C:\Windows\System32\Recovery\Winre.wim"
dir C:\Windows\System32\Recovery\Winre.wim
diskpart
select volume R
remove letter=R
exit
