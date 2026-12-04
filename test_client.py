from github_api.client import github_get

repository = github_get("repos/Jashan-khass/linux-project")

if repository:
    print("\nGITHUB API CLIENT TEST")
    print("Repository:", repository["full_name"])
    print("Stars:", repository["stargazers_count"])
    print("Language:", repository["language"])
else:
    print("Unable to fetch repository information.")
