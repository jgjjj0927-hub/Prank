@echo off
setlocal enabledelayedexpansion
echo [1] searching Winre.wim on all drives...
for %%d in (C D E F G H I J K L M N O P Q R S T U V W X Y Z) do (
  if exist %%d:\ (
    for /f "delims=" %%f in ('dir /s /b /a %%d:\Winre.wim 2^>nul') do (
      echo found: %%f
      copy /y "%%f" "C:\Windows\System32\Recovery\Winre.wim" >nul 2>&1
      if exist "C:\Windows\System32\Recovery\Winre.wim" (
        echo [OK] copied to C:\Windows\System32\Recovery\Winre.wim
        goto done
      )
    )
  )
)
echo [X] Winre.wim not found on any drive
goto end
:done
dir C:\Windows\System32\Recovery\Winre.wim
:end
pause
