# DVC (Data Version Control)

## 1. What it is
Data Version Control (DVC) is an open-source version control system specifically designed for ML projects to version large datasets and models.

## 2. Why used in project
Git cannot handle large CSVs or model files. DVC tracks these files via metadata pointers in Git, while storing the actual heavy files in AWS S3, ensuring our training data is reproducible.

## 3. Installation
```bash
pip install dvc dvc-s3
```

## 4. Commands
```bash
dvc init
dvc add data/raw_data.csv
git add data/raw_data.csv.dvc .gitignore
dvc remote add -d storage s3://my-mlops-bucket/data
dvc push
```

## 5. Configurations
```yaml
['remote "storage"']
    url = s3://my-mlops-bucket/data
[core]
    remote = storage
```

## 6. Best Practices
- Always commit `.dvc` files to Git.
- Do NOT commit raw data to Git.
- Use IAM roles (IRSA) on EKS instead of hardcoding AWS credentials for DVC.

## 7. Troubleshooting
DVC push fails with Access Denied: Verify AWS IAM credentials (`aws configure`) and S3 bucket permissions.

## 8. Real Project Example
We use `dvc add data/dataset.csv` to track our training data. When data changes, we run `dvc push` to upload the new version to S3, and commit the `.dvc` file to GitHub.
