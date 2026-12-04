from github_api.repository import get_repository_info
from github_api.commits import get_recent_commits
from github_api.issues import get_repository_issues
from github_api.contributors import get_repository_contributors


def main():

    print("\nGITHUB API INTEGRATION TEST")

    # Repository
    print("\n--- REPOSITORY ---")
    repository = get_repository_info()

    if repository:
        print("Name:", repository["name"])
        print("Stars:", repository["stars"])
        print("Language:", repository["language"])

    # Commits
    print("\n--- RECENT COMMITS ---")
    commits = get_recent_commits()

    if commits is not None:
        print("Total commits fetched:", len(commits))

        for commit in commits:
            print(commit["id"], "-", commit["message"])

    # Issues
    print("\n--- ISSUES ---")
    issues = get_repository_issues()

    if issues is not None:
        print("Total issues fetched:", len(issues))

    # Contributors
    print("\n--- CONTRIBUTORS ---")
    contributors = get_repository_contributors()

    if contributors is not None:
        print("Total contributors:", len(contributors))

        for contributor in contributors:
            print(
                contributor["username"],
                "-",
                contributor["contributions"],
                "contributions"
            )


if __name__ == "__main__":
    main()
