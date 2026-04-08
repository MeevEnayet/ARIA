import requests

from config import api_settings


class USDAClient:
    BASE_URL = "https://marsapi.ams.usda.gov"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def _get(self, path: str, params: dict | None = None) -> dict:
        request_params = params.copy() if params else {}
        request_params["api_key"] = self.api_key

        response = requests.get(
            f"{self.BASE_URL}/{path}",
            params=request_params,
            timeout=30,
        )
        response.raise_for_status()
        return response.json()

    def get_reports(self) -> dict:
        return self._get("reports")


def main() -> None:
    client = USDAClient(api_settings.usda_ams_api_key)

    try:
        data = client.get_reports()
        print(data)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
