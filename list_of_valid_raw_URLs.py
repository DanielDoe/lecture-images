import os

repo_url = "https://raw.githubusercontent.com/<your-username>/<repo-name>/main/week1_intro_programming"

for file in os.listdir("week1_intro_programming"):
    if file.endswith((".png", ".jpg", ".jpeg")):
        print(f"{repo_url}/{file}")
