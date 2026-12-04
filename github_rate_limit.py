
import requests

API_URL = "https://api.github.com/rate_limit"


def check_rate_limit():

    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        data = response.json()

        core = data["resources"]["core"]

        print("\nGITHUB API RATE LIMIT")
        print("Total Requests:", core["limit"])
        print("Remaining Requests:", core["remaining"])
        print("Used Requests:", core["used"])

    except requests.exceptions.RequestException as error:
        print("GitHub API Error:", error)


if __name__ == "__main__":
    check_rate_limit()
