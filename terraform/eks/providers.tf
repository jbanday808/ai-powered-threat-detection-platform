# Software requirements and shared infrastructure record storage.

# Step 1: Define Terraform and AWS provider requirements.
terraform {
  required_version = ">= 1.6.0"

  # Historical shared state configuration. Review the authorized backend before using it.
  backend "s3" {
    bucket         = "ai-eks-threat-hunting-platform-tf-state-dev"
    key            = "eks/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "ai-eks-threat-hunting-platform-tf-locks-dev"
    encrypt        = true
  }

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.50"
    }
  }
}

# Step 2: Select the configured region and apply common resource labels.
provider "aws" {
  region = var.aws_region

  default_tags {
    tags = local.common_tags
  }
}
