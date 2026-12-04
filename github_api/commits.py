from github_api.client import github_get


def get_recent_commits():

    data = github_get(
        "repos/Jashan-khass/linux-project/commits",
        params={"per_page": 5}
    )

    if data is None:
        return None

    commits = []

    for item in data:
        commit_info = {
            "id": item["sha"][:7],
            "message": item["commit"]["message"],
            "author": item["commit"]["author"]["name"],
            "date": item["commit"]["author"]["date"]
        }

        commits.append(commit_info)

    return commits
