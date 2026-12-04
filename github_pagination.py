
import requests

API_URL = "https://api.github.com/repos/Jashan-khass/linux-project/commits"


def get_commits():

    params = {
        "per_page": 5,
        "page": 2
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        commits = response.json()

        print("\nGITHUB PAGINATION")
        print("Page:", params["page"])
        print("Records per page:", params["per_page"])

        for commit in commits:
            print("\nCommit:", commit["sha"][:7])
            print("Message:", commit["commit"]["message"])

    except requests.exceptions.RequestException as error:
        print("GitHub API Error:", error)


if __name__ == "__main__":
    get_commits()
