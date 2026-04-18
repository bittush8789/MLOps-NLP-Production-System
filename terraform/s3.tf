resource "aws_s3_bucket" "mlops_data" {
  bucket = "mlops-data-bucket-prod"
}
resource "aws_s3_bucket_versioning" "mlops_versioning" {
  bucket = aws_s3_bucket.mlops_data.id
  versioning_configuration {
    status = "Enabled"
  }
}
