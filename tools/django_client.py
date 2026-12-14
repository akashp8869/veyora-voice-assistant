import requests
import config


class DjangoClient:
    def __init__(self):
        self.base = config.DJANGO_API_URL.rstrip("/")
        self.headers = {
            "Authorization": f"Token {config.DJANGO_API_TOKEN}",
            "Content-Type": "application/json",
        }

    def _get(self, path, params=None):
        r = requests.get(self.base + path, headers=self.headers,
                         params=params, timeout=10)
        r.raise_for_status()
        return r.json()

    def _post(self, path, json):
        r = requests.post(self.base + path, headers=self.headers,
                          json=json, timeout=10)
        r.raise_for_status()
        return r.json()

    def verify_customer(self, phone, order_id=None):
        payload = {"phone": phone}
        if order_id:
            payload["order_id"] = order_id
        try:
            return self._post("/api/v1/customers/verify/", payload)
        except requests.HTTPError as e:
            return {"verified": False, "error": str(e)}

    def customer_products(self, customer_id):
        try:
            return self._get(f"/api/v1/customers/{customer_id}/products/")
        except requests.HTTPError as e:
            return {"error": str(e)}

    def order_status(self, order_id):
        return self._get(f"/api/v1/orders/{order_id}/status/")

    def order_shipment(self, order_id):
        return self._get(f"/api/v1/orders/{order_id}/shipment/")

    def warranty_eligibility(self, asset_id):
        return self._get(f"/api/v1/warranties/{asset_id}/eligibility/")

    def list_open_service_requests(self, asset_id):
        return self._get("/api/v1/service-requests/",
                         params={"asset_id": asset_id, "status": "OPEN"})

    def create_service_request(self, payload):
        return self._post("/api/v1/service-requests/create/", payload)


_client = None


def get_client():
    global _client
    if _client is None:
        _client = DjangoClient()
    return _client
