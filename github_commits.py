
import requests

API_URL = "https://api.github.com/repos/Jashan-khass/linux-project/commits"


def get_recent_commits():

    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        commits = response.json()

        print("\nRECENT GITHUB COMMITS")

        for commit in commits[:5]:

            commit_id = commit["sha"]
            message = commit["commit"]["message"]
            author = commit["commit"]["author"]["name"]
            date = commit["commit"]["author"]["date"]

            print("\nCommit ID:", commit_id[:7])
            print("Message:", message)
            print("Author:", author)
            print("Date:", date)

    except requests.exceptions.RequestException as error:
        print("GitHub API Error:", error)


if __name__ == "__main__":
    get_recent_commits()
