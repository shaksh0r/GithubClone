from git import Repo
import os

repo_path = "storage/repo/repo_1"

##os.makedirs(repo_path, exist_ok=True)

##repo = Repo.init(repo_path)

repo = Repo(repo_path)

#with open("storage/repo/repo_1/README.md","w") as f:
#    f.write("# My Project\n")


#repo.index.add(["README.md"])

#repo.index.commit("Initial commit")

for branch in repo.branches:
    print(branch.name)