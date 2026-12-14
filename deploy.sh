set -euo pipefail
cd "$(dirname "$0")"
APP_UUID="${TRAVEL_HUB_APP_UUID:-kjz6e1apzsdld7fak98lchrf}"
PY_BIN=".venv/bin/python"
if [ ! -x "$PY_BIN" ]; then PY_BIN="python3"; fi
"$PY_BIN" scripts/build_site.py
git add -A
git commit -q -m "${1:-Update travel hub}" || echo "nothing new to commit"
git push -q origin main
TOKEN=$(python3 -c "import json,os;c=json.load(open(os.path.expanduser('~/.config/coolify/config.json')));print(next(x['token'] for x in c['instances'] if x['name']=='ejmercado-c'))")
curl -fsS -m 30 -X POST -H "Authorization: Bearer $TOKEN" -H "Accept: application/json" "https://c.ejmercado.com/api/v1/deploy?uuid=$APP_UUID" >/dev/null
echo "Deploy started: https://travel.ejmercado.com"
