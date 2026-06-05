import sys
import json
import urllib.request
import urllib.error

def fetch_github_activity(username):
    url = f"https://api.github.com/users/{username}/events"

    headers = {
        "User-Agent": username
    }

    req = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(req) as response:
            raw_data = response.read()
            events = json.loads(raw_data)
            return events
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"Error: GitHub user '{username}' not found")
        else:
            print(f"Error: Failed to fetch data (HTTP Status: {e.code})")
        return None
    except urllib.error.URLError as e:
        print(f"Error: Network issue occurred ({e.reason})")

def display_activity(events):
    for event in events:
        event_type = event['type']
        repo_name = event['repo']['name']

        if event_type == "PushEvent":
            commit_list = event['payload'].get('commits', [])
            commit_count = len(commit_list)
            print(f"- Pushed {commit_count} commits to {repo_name}")
        elif event_type == "IssuesEvent":
            action = event['payload']['action']
            print(f"- {action.capitalize()} an issue in {repo_name}")
        elif event_type == "WatchEvent":
            print(f"- Starred {repo_name}")

def main():
    if len(sys.argv) < 2:
        print("Please provide a username")
    else:
        username = sys.argv[1]
        print(f"Fetching data for {username}...")
        events = fetch_github_activity(username)
        display_activity(events)

if __name__ == "__main__":
    main()