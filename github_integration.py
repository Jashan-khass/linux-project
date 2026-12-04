
import requests

# GitHub repository API URL
API_URL = "https://api.github.com/repos/Jashan-khass/linux-project"


def get_repository_info():
    try:
        # Send GET request to GitHub API
        response = requests.get(API_URL, timeout=10)

        # Check whether the request was successful
        response.raise_for_status()

        # Convert JSON response into Python dictionary
        data = response.json()

        # Display repository information
        print("\nGITHUB REPOSITORY INFORMATION")
        print("Repository Name:", data["full_name"])
        print("Description:", data["description"])
        print("Stars:", data["stargazers_count"])
        print("Forks:", data["forks_count"])
        print("Language:", data["language"])
        print("GitHub URL:", data["html_url"])

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)

    except requests.exceptions.ConnectionError:
        print("Connection Error: Check your internet connection.")

    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)


if __name__ == "__main__":
    get_repository_info()
