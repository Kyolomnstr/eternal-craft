#!/usr/bin/env sh
# Eternal Craft {{VERSION}} - serveur. Installe Forge si besoin, met les mods a jour, puis demarre.
set -e
cd "$(dirname "$0")"
JAVA="${JAVA:-java}"

"$JAVA" -version >/dev/null 2>&1 || { echo "Java introuvable. Installe Java 17 puis relance."; exit 1; }

if [ ! -d "libraries/net/minecraftforge/forge/{{MC}}-{{FORGE}}" ]; then
  echo "Installation de Forge {{MC}}-{{FORGE}}..."
  if [ ! -f forge-installer.jar ]; then
    if command -v curl >/dev/null 2>&1; then curl -fL -o forge-installer.jar "{{FORGE_URL}}";
    else wget -O forge-installer.jar "{{FORGE_URL}}"; fi
  fi
  cp user_jvm_args.txt user_jvm_args.eternal
  "$JAVA" -jar forge-installer.jar --installServer
  mv -f user_jvm_args.eternal user_jvm_args.txt
  rm -f forge-installer.jar forge-installer.jar.log
fi

echo "Mise a jour des mods et des configs..."
"$JAVA" -jar packwiz-installer-bootstrap.jar -g -s server "{{PACK_URL}}"

if ! grep -qi "eula=true" eula.txt; then
  echo "Ouvre eula.txt et remplace eula=false par eula=true (voir LISEZMOI.txt)."
  exit 1
fi

chmod +x run.sh
exec ./run.sh nogui