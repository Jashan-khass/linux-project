from github_api.commits import get_recent_commits

commits = get_recent_commits()

if commits:
    print("\nRECENT GITHUB COMMITS")

    for commit in commits:
        print("\nCommit ID:", commit["id"])
        print("Message:", commit["message"])
        print("Author:", commit["author"])
        print("Date:", commit["date"])

elif commits == []:
    print("No commits found.")
