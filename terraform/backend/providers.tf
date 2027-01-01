# Software requirements for the backend module.

# Step 1: Specify the supported Terraform and AWS provider versions.
terraform {
  required_version = ">= 1.6.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.50"
    }
  }
}

# Step 2: Select the configured AWS region and apply consistent labels.
provider "aws" {
  region = var.aws_region

  default_tags {
    tags = local.common_tags
  }
}
