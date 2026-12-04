from github_api.client import github_get


def get_repository_issues():

    data = github_get(
        "repos/Jashan-khass/linux-project/issues",
        params={
            "state": "all",
            "per_page": 10
        }
    )

    if data is None:
        return None

    issues = []

    for item in data:

        # Pull requests ko exclude karo
        if "pull_request" in item:
            continue

        issue = {
            "number": item["number"],
            "title": item["title"],
            "state": item["state"],
            "creator": item["user"]["login"],
            "url": item["html_url"]
        }

        issues.append(issue)

    return issues
