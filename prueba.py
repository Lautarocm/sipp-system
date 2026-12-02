import json
from datetime import date
import requests, sys

remitos = []

TOKEN = "82pSubpo4bs5xW9-O3-ORo2Yqy_vke=k6Z5GX3DO4guFN1BCZdN8vnav/CYYE*KZkz2p_ZgkQVkAGt=6SuBlVPsGORLOY7hs+fdQEBkM5=lRs34Aeazc8voRjRAt82pSubpo4bs5xW9-O3-ORo2Yqy"

with open("remitos.json", "r") as f:
    remitos = json.loads("\n".join(f.readlines()))

numeros_remitos = [
    "R-0006-00000065",
    "R-0006-00000264",
    "R-0006-00000129",
    "R-0006-00000246",
    "R-0006-00000329",
    "R-0006-00000538",
    "R-0006-00000403",
    "R-0006-00000427",
    "R-0006-00000519",
    "R-0006-00000546"
]

remitos_filtrados = [r for r in remitos if r['numeroRemito'] in numeros_remitos]

primera_fecha = min(date.fromisoformat(r['fecha']) for r in remitos_filtrados)
ultima_fecha = max(date.fromisoformat(r['fecha']) for r in remitos_filtrados)
hoy = date.today()

fecha_hasta = hoy

i = 1

facturas_ids = set()

while fecha_hasta > primera_fecha:

    print(f"pasada {i}")
    i+=1

    print(f"https://xubio.com/API/1.1/comprobanteVentaBean?fechaDesde={primera_fecha}&fechaHasta={fecha_hasta}")

    response = requests.get(f"https://xubio.com/API/1.1/comprobanteVentaBean?fechaDesde={primera_fecha}&fechaHasta={fecha_hasta}", headers={
        "Authorization": f"Bearer {TOKEN}"
    })

    status = response.status_code

    if status != 200:
        print(json.dumps(response.json()))
        break

    resultados = response.json()

    for r in remitos_filtrados:
        if "factura" not in r:
            f = [f for f in resultados if f['descripcion'] == r['observacion']]
            if f:
                r['factura'] = f"{f[0]['transaccionid']}: {f[0]['numeroDocumento']}"

    # facturas = [f for f in resultados if f['descripcion'] in [r['observacion'] for r in remitos_filtrados]]

    fecha_hasta = date.fromisoformat(min([f['fecha'] for f in resultados]))

print(json.dumps([{
    r['numeroRemito']: r['factura'] if "factura" in r else None
} for r in remitos_filtrados]))