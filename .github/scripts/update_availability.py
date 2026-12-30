import json, os, sys
from pathlib import Path

path = Path('data/availability.json')
try:
    changes = json.loads(os.environ.get('CHANGES_JSON', ''))
except Exception as exc:
    raise SystemExit(f'JSON inválido: {exc}')
if not isinstance(changes, list) or not changes:
    raise SystemExit('Informe uma lista JSON com pelo menos uma alteração.')
if len(changes) > 300:
    raise SystemExit('Limite de 300 alterações por execução excedido.')
data = json.loads(path.read_text(encoding='utf-8'))
products = data.get('products', {})
seen = set()
for item in changes:
    if not isinstance(item, dict):
        raise SystemExit('Cada alteração precisa ser um objeto JSON.')
    name = item.get('product_name')
    available = item.get('available')
    if not isinstance(name, str) or name not in products:
        raise SystemExit(f'Produto não reconhecido: {name!r}')
    if name in seen:
        raise SystemExit(f'Produto repetido no pedido: {name}')
    if not isinstance(available, bool):
        raise SystemExit(f'O status de {name} precisa ser true ou false.')
    seen.add(name)
    products[name]['available'] = available
from datetime import datetime, timezone
data['updated_at'] = datetime.now(timezone.utc).isoformat()
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'{len(seen)} produto(s) atualizado(s).')
