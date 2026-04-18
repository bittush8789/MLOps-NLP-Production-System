# GitHub Actions

## 1. What it is
GitHub Actions is a CI/CD platform integrated directly into GitHub.

## 2. Why used in project
It completely automates our pipeline. On every commit, it runs tests, pulls data via DVC, executes training, builds a Docker image, and pushes it to AWS ECR.

## 3. Installation
```bash
None. Just create a `.github/workflows/main.yml` directory in your repo.
```

## 4. Commands
```bash
Triggered automatically via Git.
git commit -m "fix: update model"
git push origin main
```

## 5. Configurations
```yaml
name: CI/CD Pipeline
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - run: make train
    - run: docker build -t my-app .
```

## 6. Best Practices
- Cache dependencies to speed up pipeline execution.
- Use GitHub OIDC to securely authenticate with AWS instead of storing long-lived access keys.
- Fail fast: Run linting and unit tests before long training jobs.

## 7. Troubleshooting
Build fails: Click the Actions tab in GitHub to read the specific step logs. Often related to missing secrets.

## 8. Real Project Example
On merge to main, an action authenticates with AWS IAM, builds the `mlops-app` container, pushes it to ECR, and updates the KServe deployment manifest.
