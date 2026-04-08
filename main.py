import requests


from config import api_settings

from datetime import datetime
from pathlib import Path
import json

class USDAClient:
    BASE_URL = "https://marsapi.ams.usda.gov/services/v1.2"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def _get(self, path: str, params: dict | None = None) -> dict:
        request_params = params.copy() if params else {}

        response = requests.get(
            f"{self.BASE_URL}/{path}",
            auth = (self.api_key, ""),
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
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        output_path = Path(f"data/raw/usda/reports_{timestamp}.json")
        output_path.parent.mkdir(parents=True,exist_ok= True)
        with open(output_path, "w") as f:
            json.dump(data,f, indent = 2)
        print(f"Saved data to {output_path}")
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
