from github_api.client import github_get


def get_repository_info():

    data = github_get("repos/Jashan-khass/linux-project")

    if data is None:
        return None

    repository = {
        "name": data["full_name"],
        "description": data["description"],
        "stars": data["stargazers_count"],
        "forks": data["forks_count"],
        "language": data["language"],
        "url": data["html_url"]
    }

    return repository
