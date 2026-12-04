from github_api.issues import get_repository_issues

issues = get_repository_issues()

if issues:
    print("\n===== GITHUB REPOSITORY ISSUES =====")

    for issue in issues:
        print("\nIssue Number:", issue["number"])
        print("Title:", issue["title"])
        print("State:", issue["state"])
        print("Creator:", issue["creator"])
        print("URL:", issue["url"])

elif issues == []:
    print("No issues found.")
