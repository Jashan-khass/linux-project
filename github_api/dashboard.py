
from github_api.repository import get_repository_info
from github_api.commits import get_recent_commits
from github_api.issues import get_repository_issues
from github_api.contributors import get_repository_contributors


def get_github_dashboard_data():
    """Collect GitHub repository data for the dashboard."""

    data = {
        "repository": None,
        "commits": None,
        "issues": None,
        "contributors": None,
        "errors": {}
    }

    api_functions = {
        "repository": get_repository_info,
        "commits": get_recent_commits,
        "issues": get_repository_issues,
        "contributors": get_repository_contributors
    }

    for section, api_function in api_functions.items():
        try:
            data[section] = api_function()

            if data[section] is None:
                data["errors"][section] = "No data returned"

        except Exception as error:
            data["errors"][section] = str(error)
            print(f"GitHub {section} Error:", error)

    return data
