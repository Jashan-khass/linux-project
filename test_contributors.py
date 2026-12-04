from github_api.contributors import get_repository_contributors

contributors = get_repository_contributors()

if contributors:
    print("\nGITHUB CONTRIBUTORS")

    for contributor in contributors:
        print("\nUsername:", contributor["username"])
        print("Contributions:", contributor["contributions"])
        print("Profile:", contributor["profile"])

elif contributors == []:
    print("No contributors found.")
