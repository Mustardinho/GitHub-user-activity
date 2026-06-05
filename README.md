# GitHub Activity Tracker CLI

A simple command-line interface (CLI) application that fetches and displays the recent public activity of any GitHub user directly in your terminal. 

This project was built entirely using Python's standard library (`urllib`, `json`, `sys`), meaning it requires **no external dependencies** or frameworks.

---

## ⚙️ Setup

1. Make sure you have Python installed on your system.
2. Save the application code in a file named `github-activity.py`.
3. Open your terminal (or command prompt) and navigate to the folder containing the script.

---

## 🛠️ Usage

To use the application, run the script and provide a GitHub username as a command-line argument.

**Syntax:**
`python github-activity.py <username>`

### Example 1: Fetching User Activity

When you provide a valid GitHub username, the app will connect to the GitHub API, download their recent events, and display them in a clean, human-readable list.

```bash
$ python github-activity.py kamranahmedse
Fetching data for kamranahmedse...
- Pushed 3 commits to kamranahmedse/developer-roadmap
- Opened an issue in kamranahmedse/developer-roadmap
- Starred torvalds/linux
```

Project URL: https://roadmap.sh/projects/github-user-activity
