# Publish this project on GitHub

## Recommended repository settings

- Repository name: `bayesian-bridge-monitoring-fusion`
- Description: `Reproducible Bayesian fusion of synthetic bridge monitoring data and serviceability reliability analysis.`
- Visibility: Public only after all authors and relevant institutions approve public release of the code, manuscript, and data package.
- Add a README, license, or `.gitignore` through GitHub's creation form only if the repository is empty. This package already contains those files.

## Upload with Git

1. Extract the ZIP archive.
2. Open a terminal in the extracted `bayesian-bridge-monitoring-fusion` folder.
3. Create an empty GitHub repository with the recommended name. Do not initialize it with another README, license, or `.gitignore`.
4. Run:

```bash
git init
git add .
git status
git commit -m "Initial release: SHMII-14 Bayesian bridge monitoring fusion"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/bayesian-bridge-monitoring-fusion.git
git push -u origin main
```

Replace `YOUR-USERNAME` with the GitHub account or organization that will own the repository.

## Before making it public

- Confirm that every coauthor agrees to the public release and the stated licenses.
- Confirm institutional or funder rules for releasing the code and manuscript.
- Check the source publication's terms for the transcribed Table 10 measurements. The original article PDF is intentionally not included.
- Review the manuscript's funding and competing-interest statements before conference submission. Repository publication does not complete the conference submission workflow.

## Verify after upload

- Confirm GitHub displays the root `README.md` and detects the MIT `LICENSE`.
- Confirm `LICENSE-DATA` and its scope exclusions remain visible.
- Check that the Actions tab runs the Python test workflow.
- Clone the repository into a clean folder and follow the Quick start in `README.md`.
