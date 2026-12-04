
import requests

API_URL = "https://api.github.com/repos/Jashan-khass/linux-project/issues"


def get_github_issues():

    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        issues = response.json()

        print("\nGITHUB ISSUES")

        if not issues:
            print("No issues found.")
            return

        for issue in issues[:5]:

            print("\nIssue Number:", issue["number"])
            print("Title:", issue["title"])
            print("State:", issue["state"])
            print("Created By:", issue["user"]["login"])
            print("URL:", issue["html_url"])

    except requests.exceptions.RequestException as error:
        print("GitHub API Error:", error)


if __name__ == "__main__":
    get_github_issues()
