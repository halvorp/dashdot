import requests

class TransmissionRPCClient:
    def __init__(self, host, port, username=None, password=None):
        self.base_url = f"http://{host}:{port}/transmission/rpc"
        self.session_id = None
        self.auth = (username, password) if username and password else None
        self._get_session_id()

    def _get_session_id(self):
        """
        Initializes the session ID. A 409 Conflict is expected on the first request.
        """
        response = requests.get(self.base_url, auth=self.auth)
        if response.status_code == 409:
            self.session_id = response.headers.get("X-Transmission-Session-Id")
        else:
            response.raise_for_status()

    def _rpc_request(self, method, arguments=None):
        if not self.session_id:
            self._get_session_id()

        headers = {"X-Transmission-Session-Id": self.session_id}
        payload = {"method": method, "arguments": arguments or {}}

        response = requests.post(self.base_url, json=payload, headers=headers, auth=self.auth)

        if response.status_code == 409:
            self.session_id = response.headers.get("X-Transmission-Session-Id")
            return self._rpc_request(method, arguments) # Retry with the new session ID

        response.raise_for_status()
        return response.json()

    def get_torrents(self, fields=None):
        fields = fields or ["id", "name", "rateDownload", "status"]
        return self._rpc_request("torrent-get", {"fields": fields})

    def add_torrent(self, filename):
        return self._rpc_request("torrent-add", {"filename": filename})

    def start_torrent(self, ids):
        return self._rpc_request("torrent-start", {"ids": ids})

    def stop_torrent(self, ids):
        return self._rpc_request("torrent-stop", {"ids": ids})

    def remove_torrent(self, ids, delete_local_data=False):
        return self._rpc_request("torrent-remove", {"ids": ids, "delete-local-data": delete_local_data})
