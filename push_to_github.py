"""
Vāyu Yantra - GitHub Push Helper
Pushes the local repository to https://github.com/CodeMohit447/V-yu-Yantra.git
Usage:
    python push_to_github.py <GITHUB_PERSONAL_ACCESS_TOKEN>
"""

import sys
import dulwich.porcelain as dp

REPO_URL = "https://github.com/CodeMohit447/V-yu-Yantra.git"

def push_repo(token: str = None):
    r = dp.open_repo(".")
    
    if token:
        # Authenticated URL
        auth_url = f"https://oauth2:{token}@github.com/CodeMohit447/V-yu-Yantra.git"
        print(f"Pushing main branch to {REPO_URL} using provided token...")
        try:
            dp.push(r, auth_url, "refs/heads/main:refs/heads/main")
            print("Successfully pushed all code, models, and README to GitHub!")
        except Exception as e:
            print("Push failed with error:", e)
    else:
        print("No token provided.")
        print("Usage: python push_to_github.py <YOUR_GITHUB_TOKEN>")

if __name__ == "__main__":
    token_arg = sys.argv[1] if len(sys.argv) > 1 else None
    push_repo(token_arg)
