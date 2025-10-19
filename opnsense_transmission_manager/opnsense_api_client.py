import requests

class OPNsenseAPIClient:
    def __init__(self, api_key, api_secret, base_url):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.auth = (self.api_key, self.api_secret)

    def _get(self, endpoint):
        response = requests.get(f"{self.base_url}{endpoint}", auth=self.auth)
        response.raise_for_status()
        return response.json()

    def _post(self, endpoint, data=None):
        response = requests.post(f"{self.base_url}{endpoint}", auth=self.auth, json=data)
        response.raise_for_status()
        return response.json()

    def get_interface_statistics(self):
        return self._get("api/interfaces/overview/getInterfaceStatistics")

    def get_wireguard_status(self):
        return self._get("api/wireguard/service/getStatus")

    def get_alias(self, alias_name):
        return self._get(f"api/firewall/alias/get/{alias_name}")

    def add_alias_item(self, alias_name, item):
        return self._post(f"api/firewall/alias/addItem/{alias_name}", data={"address": item})

    def update_alias(self, alias_name, content):
        # The documentation states the full alias configuration is required.
        # This will require fetching the alias first, then modifying it.
        alias_data = self.get_alias(alias_name)
        alias_data['content'] = content
        return self._post(f"api/firewall/alias/update/{alias_name}", data=alias_data)

    def apply_alias_changes(self):
        return self._post("api/firewall/filter/reconfigure")
