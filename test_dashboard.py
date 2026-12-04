
from github_api.dashboard import get_github_dashboard_data


data = get_github_dashboard_data()

print("\nGITHUB DASHBOARD TEST")

print("\nREPOSITORY:")
print(data["repository"])

print("\nRECENT COMMITS:")
print(data["commits"])

print("\nISSUES:")
print(data["issues"])

print("\nCONTRIBUTORS:")
print(data["contributors"])

print("\nAPI ERRORS:")
print(data["errors"])

print("\nTEST COMPLETED")
