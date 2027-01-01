# Adjustable EKS inputs for the documented training lab.

# Step 1: Select an authorized cloud region.
variable "aws_region" {
  description = "AWS region where the EKS foundation will be created."
  type        = string
  default     = "us-east-1"
}

# Step 2: Name the project.
variable "project_name" {
  description = "Project name used for naming and tagging EKS resources."
  type        = string
  default     = "ai-eks-threat-hunting-platform"
}

# Step 3: Label the environment.
variable "environment" {
  description = "Environment name used for tagging EKS resources."
  type        = string
  default     = "dev"
}

# Step 4: Define the network address range.
variable "vpc_cidr" {
  description = "CIDR block for the Terraform-managed EKS VPC."
  type        = string
  default     = "10.50.0.0/16"
}

# Step 5: Define how many AWS locations the network is designed to span.
variable "az_count" {
  description = "Number of Availability Zones to use for public and private EKS subnets."
  type        = number
  default     = 2

  validation {
    condition     = var.az_count >= 2
    error_message = "EKS requires at least two Availability Zones."
  }
}

# Step 6: Select the intended type of worker computer.
variable "node_instance_types" {
  description = "EC2 instance types for EKS managed worker nodes."
  type        = list(string)
  default     = ["t3.medium"]
}

# Step 7: Set the intended worker count and allowed capacity range.
variable "node_desired_size" {
  description = "Desired number of EKS managed worker nodes."
  type        = number
  default     = 2
}

variable "node_min_size" {
  description = "Minimum number of EKS managed worker nodes."
  type        = number
  default     = 1
}

variable "node_max_size" {
  description = "Maximum number of EKS managed worker nodes."
  type        = number
  default     = 3
}
