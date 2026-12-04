import requests

BASE_URL = "https://api.github.com"


def github_get(endpoint, params=None):
    url = f"{BASE_URL}/{endpoint}"

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        print("GitHub API Error:", error)
        return None
