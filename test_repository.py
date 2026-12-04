from github_api.repository import get_repository_info


repository = get_repository_info()

if repository:

    print("\nREPOSITORY DETAILS")

    for key, value in repository.items():
        print(f"{key}: {value}")
