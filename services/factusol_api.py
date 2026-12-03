import requests
from django.conf import settings


class FactusolAPIError(Exception):
    """Error al comunicarse con la API de Factusol."""
    pass


class FactusolAPI:

    def __init__(self):
        self.base_url = settings.FACTUSOL_API_URL

    def _get(self, endpoint):
        url = f"{self.base_url}{endpoint}"

        try:
            response = requests.get(url, timeout=20)

            response.raise_for_status()

            return response.json()
        except requests.RequestException as e:
            raise FactusolAPIError(f"Error al consultar Factusol: {e}") from e
        except ValueError as e:
            raise FactusolAPIError("La API devolvió una respuesta JSON inválida.") from e

    def get_clients(self):
        return self._get("/api/clients")

    def get_client(self, id):
        return self._get(f"/api/clients/{id}")

    def get_products(
            self,
            id: str | None = None,
            desc: str | None = None,
            family_id: int | None = None,
            out_of_stock: bool | None = None
    ):

        params = []
        
        if id:
            params.append(f"id={id.strip()}")
        
        if desc:
            params.append(f"desc={desc.strip()}")

        if family_id is not None:
            params.append(f"family_id={family_id}")

        if out_of_stock:
            params.append(f"out_of_stock={"true" if out_of_stock else "false"}")

        return self._get(f"/api/products{'?'+"&".join(params) if params else ''}")

    def get_product(self, ean):
        return self._get(f"/api/products/{ean}")

    def get_families(self):
        return self._get("/api/families")

    def get_family(self, id):
        return self._get(f"/api/families/{id}")

    def get_orders(
            self,
            ref: str | None = None,
            client_id: int | None = None,
            status: list[str] | None = None
    ):
        params = []

        if ref:
            params.append(f"ref={ref.strip()}")

        if client_id:
            params.append(f"client_id={client_id}")

        for s in (status or []):
            params.append(f"status={s}")


        return self._get(f"/api/orders{'?'+"&".join(params) if params else ''}")

    def get_order(self, series, number):
        return self._get(f"/api/orders/{series}/{number}")

    def get_pending_orders(self):
        return self._get("/api/orders/pending")

    def get_delivery_notes(self):
        return self._get("/api/delivery_notes")

    def get_delivery_note(self, series, number):
        return self._get(f"/api/delivery_notes/{series}/{number}")

    