# Meet4Real-group2

## Cloning the repository

To clone this repository, run the following command:
```bash
cd existing_repo
git remote add origin https://gitlab.com/milosptr/HUGB_24_G_2.git
git branch -M main
git push -uf origin main
```

## API Documentation
The API documentation can be found under the `docs` folder in the root of the repository as
[API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)

## Git commands

### GIT BASICS
List files you've changed and those you still need to add or commit.
```bash
git status
```
Add specified files to the staging area, `<file>` is the full path to the file.
```bash
git add <file>
```
Add all the files you've changed to the staging area.
```bash
git add .
```
Commit your changes.
```bash
git commit -m "Your message here"
```
Stash changes in a dirty working directory.
```bash
git stash
```
Stash specific files in a dirty working directory.
```bash
git stash push -m "Your message here" <file>
```
Reapply stashed changes to your working directory.
```bash
git stash apply
```
Reapply the most recently stashed changes to your working directory.
```bash
git stash pop
```


---


Push your changes to the main branch of your repo.
```bash
git push origin main
```

---


### UNDOING CHANGES
Revert specific file changes in your working directory to it's original state.
```bash
git checkout -- <file>
```
Discard all local changes in your working directory.<br>(Careful! This will remove all local changes!)
```bash
git reset --hard HEAD
```


---


### GIT BRANCHES
List all of the branches in your repo. Add a `<branch>` argument to
create a new branch with the name `<branch>`
```bash
git branch
```
Create and check out a new branch named `<branch>`.<br>
Drop the -b flag to checkout an existing branch.
```bash
git checkout -b <branch>
```
Delete the branch named `<branch>`.
```bash
git branch -d <branch>
```
Merge <branch> into the current branch. 
```bash
git merge <branch>
```
Usefully when you want to merge a main branch into your branch to get the newest changes.
```bash
git merge origin/main
```
or
```bash
git pull origin main
```
Replace the last commit with the staged changes and last commit
combined. Use with nothing staged to edit the last commit’s message.
```bash
git commit --amend
```


--- 
For more information, take a look at the [Git cheat sheet](https://www.atlassian.com/git/tutorials/atlassian-git-cheatsheet).

---
## Python setup
Make sure you're in the root of the repository where the `requirements.txt`file is located
```bash
.
└── meet4real-group2  <-- HERE
    ├── README.md
    ├── docs
    ├── issue-creator.py
    ├── plantuml.puml
    ├── requirements.txt
    ├── src
    └── venv
```

If you don't have a virtual environment, you can create one by running the following command.
```bash
python3 -m venv venv
```

Then you need to activate the virtual environment.
- **On Windows:**
  ```bash
  venv\Scripts\activate
  ```

- **On macOS/Linux:**
  ```bash
  source venv/bin/activate
  ```

Install all the required packages.
```bash
pip install -r requirements.txt
```
## Running the application
TODO: Add instructions for running the application

---
## Running the tests
>⚠️ If you don't have a virtual environment, read the Python setup section for instructions on how to create one. ⚠️

Then you can run the tests.
```bash
python3 -m unittest discover -v
```
Checking the coverage of the tests.
```bash
pytest --cov=src src/tests/
```
🚨 To check which lines are not covered by tests, you can run the following command.
```bash
pytest --cov=src --cov-report term-missing src/tests/
```

````
Test
````

