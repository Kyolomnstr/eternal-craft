@echo off
rem Eternal Craft {{VERSION}} - serveur. Installe Forge si besoin, met les mods a jour, puis demarre.
setlocal
cd /d "%~dp0"
if not defined JAVA set "JAVA=java"

"%JAVA%" -version >nul 2>&1 || (echo Java introuvable. Installe Java 17 ^(Temurin^) puis relance. & pause & exit /b 1)

if not exist "libraries\net\minecraftforge\forge\{{MC}}-{{FORGE}}" (
  echo Installation de Forge {{MC}}-{{FORGE}}...
  if not exist forge-installer.jar powershell -NoProfile -Command "Invoke-WebRequest -UseBasicParsing -Uri '{{FORGE_URL}}' -OutFile forge-installer.jar" || goto :error
  copy /y user_jvm_args.txt user_jvm_args.eternal >nul
  "%JAVA%" -jar forge-installer.jar --installServer || goto :error
  copy /y user_jvm_args.eternal user_jvm_args.txt >nul
  del /q forge-installer.jar forge-installer.jar.log user_jvm_args.eternal 2>nul
)

echo Mise a jour des mods et des configs...
"%JAVA%" -jar packwiz-installer-bootstrap.jar -g -s server {{PACK_URL}} || goto :error

findstr /i /c:"eula=true" eula.txt >nul || (echo Ouvre eula.txt et remplace eula=false par eula=true ^(voir LISEZMOI.txt^). & pause & exit /b 1)

call run.bat nogui
exit /b 0

:error
echo Une etape a echoue, lis les messages ci-dessus.
pause
exit /b 1