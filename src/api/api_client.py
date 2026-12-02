import requests

from config.config import API_BASE_URL, API_TIMEOUT, API_PAGE_LIMIT


class APIClient:
    """Reusable client for the DummyJSON REST API."""

    def __init__(self):
        self.base_url = API_BASE_URL.rstrip("/")
        self.timeout = API_TIMEOUT
        self.page_limit = API_PAGE_LIMIT
        self.session = requests.Session()

    def get(self, endpoint, params=None):
        """Send a GET request and return the JSON response."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        try:
            response = self.session.get(
                url,
                params=params,
                timeout=self.timeout,
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as error:
            raise RuntimeError(
                f"API request failed for {url}: {error}"
            ) from error

    def get_all_pages(self, endpoint, results_key):
        """Fetch all records from a paginated endpoint."""
        records = []
        skip = 0

        while True:
            data = self.get(
                endpoint,
                params={"limit": self.page_limit, "skip": skip},
            )

            page_records = data.get(results_key, [])
            records.extend(page_records)

            total = data.get("total", len(records))
            skip += len(page_records)

            if not page_records or skip >= total:
                break

        return records