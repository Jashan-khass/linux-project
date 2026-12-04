
import requests

API_URL = "https://api.github.com/repos/Jashan-khass/linux-project/contributors"


def get_contributors():

    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        contributors = response.json()

        print("\nGITHUB CONTRIBUTORS")

        if not contributors:
            print("No contributors found.")
            return

        for contributor in contributors[:5]:

            print("\nUsername:", contributor["login"])
            print("Contributions:", contributor["contributions"])
            print("Profile:", contributor["html_url"])

    except requests.exceptions.RequestException as error:
        print("GitHub API Error:", error)


if __name__ == "__main__":
    get_contributors()
