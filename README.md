# ScreenShare

Simple screen sharing/capture project.

## Run (Windows)

- Use the bundled batch runner:

```powershell
.\
un.bat
```

- Or run with Python:

```powershell
python main.py
```

## Notes
- Project created locally as a Git repository in this workspace.
- To push to GitHub, either create a repo on github.com and add it as a remote, or use the `gh` CLI.

## How to push to GitHub (example)

With `gh` installed and logged in:

```powershell
gh repo create my-username/ScreenShare --public --source=. --remote=origin --push
```

Or manually:

```powershell
git remote add origin https://github.com/<your-username>/<repo>.git
git push -u origin main
```
