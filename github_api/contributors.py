from github_api.client import github_get


def get_repository_contributors():

    data = github_get(
        "repos/Jashan-khass/linux-project/contributors",
        params={"per_page": 10}
    )

    if data is None:
        return None

    contributors = []

    for item in data:
        contributor = {
            "username": item["login"],
            "contributions": item["contributions"],
            "profile": item["html_url"]
        }

        contributors.append(contributor)

    return contributors
