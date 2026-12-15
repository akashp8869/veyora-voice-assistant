import time
import requests
import config


class DjangoClient:
    def __init__(self):
        self.base = config.DJANGO_API_URL.rstrip("/")
        self.headers = {
            "Authorization": f"Token {config.DJANGO_API_TOKEN}",
            "Content-Type": "application/json",
        }

    def _request_with_retry(self, method, url, **kwargs):
        """
        Retry on timeout / connection error.

        Render free tier spins down after 15 min idle. First request after
        spin-down takes 30-60 s to wake. The read timeout is 90 s to allow
        that, and 3 attempts with backoff survive any transient failure.
        """
        last_exc = None
        for attempt in range(3):
            try:
                return requests.request(
                    method,
                    url,
                    headers=self.headers,
                    timeout=(5, 90),   # (connect, read) seconds
                    **kwargs,
                )
            except (requests.ConnectionError, requests.Timeout) as e:
                last_exc = e
                print(f"[django_client] {method} {url} attempt {attempt+1}/3 failed: {e}")
                time.sleep(3 * (attempt + 1))   # 3s, 6s, 9s
        raise last_exc

    def _get(self, path, params=None):
        r = self._request_with_retry("GET", self.base + path, params=params)
        r.raise_for_status()
        return r.json()

    def _post(self, path, json):
        r = self._request_with_retry("POST", self.base + path, json=json)
        r.raise_for_status()
        return r.json()

    def verify_customer(self, phone, order_id=None):
        payload = {"phone": phone}
        if order_id:
            payload["order_id"] = order_id
        try:
            return self._post("/api/v1/customers/verify/", payload)
        except (requests.HTTPError, requests.Timeout, requests.ConnectionError) as e:
            return {"verified": False, "error": str(e)}

    def customer_products(self, customer_id):
        try:
            return self._get(f"/api/v1/customers/{customer_id}/products/")
        except (requests.HTTPError, requests.Timeout, requests.ConnectionError) as e:
            return {"error": str(e)}

    def order_status(self, order_id):
        return self._get(f"/api/v1/orders/{order_id}/status/")

    def order_shipment(self, order_id):
        return self._get(f"/api/v1/orders/{order_id}/shipment/")

    def warranty_eligibility(self, asset_id):
        return self._get(f"/api/v1/warranties/{asset_id}/eligibility/")

    def list_open_service_requests(self, asset_id):
        return self._get(
            "/api/v1/service-requests/",
            params={"asset_id": asset_id, "status": "OPEN"},
        )

    def create_service_request(self, payload):
        return self._post("/api/v1/service-requests/create/", payload)


_client = None


def get_client():
    global _client
    if _client is None:
        _client = DjangoClient()
    return _client