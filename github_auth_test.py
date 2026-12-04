
import os
import requests

API_URL = "https://api.github.com/repos/Jashan-khass/linux-project"


def test_github_authentication():

    token = os.getenv("GITHUB_TOKEN")

    if not token:
        print("Error: GitHub token not found.")
        return

    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28"
    }

    try:
        response = requests.get(
            API_URL,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        print("\nGITHUB AUTHENTICATION")
        print("Authentication: Successful")
        print("Repository:", data["full_name"])
        print("Visibility:", data["visibility"])

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)

    except requests.exceptions.RequestException as error:
        print("Connection Error:", error)


if __name__ == "__main__":
    test_github_authentication()
