# Outputs describe the resources after an approved operation. Treat actual state and account details as private.

# Step 1: Return the region.
output "aws_region" {
  description = "AWS region where the Terraform backend resources were created."
  value       = var.aws_region
}

# Step 2: Return the state bucket name and identifier.
output "state_bucket_name" {
  description = "S3 bucket name for Terraform remote state."
  value       = aws_s3_bucket.terraform_state.id
}

output "state_bucket_arn" {
  description = "S3 bucket ARN for Terraform remote state."
  value       = aws_s3_bucket.terraform_state.arn
}

# Step 3: Return the locking table name and identifier.
output "lock_table_name" {
  description = "DynamoDB table name for Terraform state locking."
  value       = aws_dynamodb_table.terraform_locks.name
}

output "lock_table_arn" {
  description = "DynamoDB table ARN for Terraform state locking."
  value       = aws_dynamodb_table.terraform_locks.arn
}

# Step 4: Group the shared backend settings for other modules.
output "backend_config" {
  description = "Backend configuration values for future Terraform root modules."
  value = {
    bucket         = aws_s3_bucket.terraform_state.id
    key            = "terraform.tfstate"
    region         = var.aws_region
    dynamodb_table = aws_dynamodb_table.terraform_locks.name
    encrypt        = true
  }
}
