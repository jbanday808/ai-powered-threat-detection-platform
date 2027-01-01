# Historical AWS Environment Rebuild Notes

[Rebuild overview](../rebuild-aws-environment.md)

> **Historical owner reference:** These original notes describe a prior lab setup and may be outdated. Do not run them for a portfolio review. Resource creation, changes, manual releases and live test activity require separate owner authorization, current configuration and cost validation. Routine main-branch pushes currently build and scan only; they do not publish or deploy AWS.

These notes document a previous rebuild. Infrastructure creation was manual. The current workflow validates and scans routine pushes; publication and deployment are reserved for a separately approved manual release.

## 1. Verify AWS CLI access

**Command 1 — Verify the AWS identity.**

```bash
aws sts get-caller-identity
```

**Command 2 — Verify the AWS Region.**

```bash
aws configure get region
```

Confirm the AWS identity and region before creating resources.

## 2. Recreate Terraform backend

**Command 1 — Enter the indicated folder.**

```bash
cd terraform/backend
```

**Command 2 — Initialize Terraform.**

```bash
terraform init
```

**Command 3 — Review the proposed infrastructure changes.**

```bash
terraform plan
```

**Command 4 — Apply the reviewed plan only with explicit owner approval.**

```bash
terraform apply
```

The backend creates the S3 state bucket and DynamoDB lock table.

## 3. Recreate Amazon ECR

```bash
aws ecr create-repository \
  --repository-name "$ECR_REPOSITORY" \
  --image-scanning-configuration scanOnPush=true \
  --encryption-configuration encryptionType=AES256 \
  --region "$AWS_REGION"
```

## 4. Recreate Amazon EKS

Create a local `terraform.tfvars` from `terraform/eks/terraform.tfvars.example`, then run:

**Command 1 — Enter the indicated folder.**

```bash
cd terraform/eks
```

**Command 2 — Initialize Terraform.**

```bash
terraform init
```

**Command 3 — Review or format Terraform configuration.**

```bash
terraform fmt
```

**Command 4 — Validate Terraform configuration.**

```bash
terraform validate
```

**Command 5 — Review the proposed infrastructure changes.**

```bash
terraform plan
```

**Command 6 — Apply the reviewed plan only with explicit owner approval.**

```bash
terraform apply
```

Terraform apply is intentionally local and manual. It is not run from GitHub Actions.

## 5. Configure kubectl

**Command 1 — Configure access to the approved lab cluster.**

```bash
aws eks update-kubeconfig \
  --region "$AWS_REGION" \
  --name "$EKS_CLUSTER_NAME"
```

**Command 2 — Inspect existing Kubernetes resources.**

```bash
kubectl get nodes
```

## 6. Install Falco

**Command 1 — Register the documented chart repository.**

```bash
helm repo add falcosecurity https://falcosecurity.github.io/charts
```

**Command 2 — Refresh chart information.**

```bash
helm repo update
```

**Command 3 — Install or update only in the approved lab.**

```bash
helm upgrade --install falco falcosecurity/falco \
  --namespace falco \
  --create-namespace \
  -f falco/helm/values.yaml
```

**Command 4 — Inspect existing Kubernetes resources.**

```bash
kubectl get pods -n falco
```

Falco remains the open-source runtime detection layer.

## 7. Enable AWS GuardDuty

**Command 1 — Enable GuardDuty only after approved cost and change review.**

```bash
aws guardduty create-detector --enable --region "$AWS_REGION"
```

**Command 2 — List existing GuardDuty detectors.**

```bash
aws guardduty list-detectors --region "$AWS_REGION"
```

If a detector already exists, reuse it.

## 8. Enable GuardDuty Runtime Monitoring

Enable GuardDuty Runtime Monitoring for EKS from the AWS console or AWS CLI. Validate the detector:

```bash
aws guardduty get-detector \
  --detector-id "$GUARDDUTY_DETECTOR_ID" \
  --region "$AWS_REGION"
```

## 9. Deploy or validate aws-guardduty-agent

If the EKS add-on is available in the selected region:

```bash
aws eks create-addon \
  --cluster-name "$EKS_CLUSTER_NAME" \
  --addon-name aws-guardduty-agent \
  --region "$AWS_REGION"
```

Validate the agent:

**Command 1 — Review the existing AWS add-on.**

```bash
aws eks describe-addon \
  --cluster-name "$EKS_CLUSTER_NAME" \
  --addon-name aws-guardduty-agent \
  --region "$AWS_REGION"
```

**Command 2 — Inspect existing Kubernetes resources.**

```bash
kubectl get pods -A | grep -i guardduty
```

## 10. Create GitHub OIDC provider

```bash
aws iam create-open-id-connect-provider \
  --url https://token.actions.githubusercontent.com \
  --client-id-list sts.amazonaws.com \
  --thumbprint-list 6938fd4d98bab03faadb97b34396831e3780aea1
```

If the provider already exists, keep the existing provider.

## 11. Create GitHub Actions IAM role

Create an IAM role that trusts GitHub OIDC and restricts access to this repository and the `main` branch.

Trust policy shape:

```json
{
  "Effect": "Allow",
  "Principal": {
    "Federated": "arn:aws:iam::<AWS_ACCOUNT_ID>:oidc-provider/token.actions.githubusercontent.com"
  },
  "Action": "sts:AssumeRoleWithWebIdentity",
  "Condition": {
    "StringEquals": {
      "token.actions.githubusercontent.com:aud": "sts.amazonaws.com"
    },
    "StringLike": {
      "token.actions.githubusercontent.com:sub": "repo:<GITHUB_OWNER>/<GITHUB_REPO>:ref:refs/heads/main"
    }
  }
}
```

Replace placeholders outside the repository. Do not commit AWS account IDs or private values.

## 12. Configure GitHub repository variables

Add these repository variables:

```text
AWS_REGION
AWS_ACCOUNT_ID
ECR_REPOSITORY
EKS_CLUSTER_NAME
AWS_ROLE_ARN
```

## 13. Validate Python locally

**Command 1 — Check Python syntax.**

```bash
python3 -m py_compile ai-triage/triage.py
```

**Command 2 — Generate local triage output.**

```bash
python3 ai-triage/triage.py
```

**Command 3 — Install the approved test dependency.**

```bash
python3 -m pip install --upgrade pytest
```

**Command 4 — Run automated tests.**

```bash
pytest tests -v
```

## 14. Validate Terraform locally

**Command 1 — Enter the indicated folder.**

```bash
cd terraform/backend
```

**Command 2 — Review or format Terraform configuration.**

```bash
terraform fmt -check
```

**Command 3 — Initialize Terraform.**

```bash
terraform init -backend=false
```

**Command 4 — Validate Terraform configuration.**

```bash
terraform validate
```

**Command 5 — Enter the indicated folder.**

```bash
cd ../eks
```

**Command 6 — Review or format Terraform configuration.**

```bash
terraform fmt -check
```

**Command 7 — Initialize Terraform.**

```bash
terraform init -backend=false
```

**Command 8 — Validate Terraform configuration.**

```bash
terraform validate
```

## 15. Run Trivy filesystem scan

```bash
trivy fs --severity HIGH,CRITICAL --exit-code 1 --ignore-unfixed .
```

## 16. Generate SBOM

```bash
trivy fs --format cyclonedx --output sbom.json .
```

## 17. Build Docker image locally

```bash
docker build -t "$ECR_REPOSITORY:local" .
```

## 18. Scan Docker image locally

```bash
trivy image --severity HIGH,CRITICAL --exit-code 1 --ignore-unfixed "$ECR_REPOSITORY:local"
```

## 19. Push to GitHub

**Command 1 — Review repository changes.**

```bash
git status
```

**Command 2 — Stage reviewed changes.**

```bash
git add .github/workflows Dockerfile k8s/ai-triage docs README.md
```

**Command 3 — Commit the reviewed changes.**

```bash
git commit -m "Add EKS DevSecOps security pipeline"
```

**Command 4 — Push only approved changes.**

```bash
git push origin main
```

## 20. Validate GitHub Actions

For a routine push, expect validation, CodeQL, security scanning and the image build/scan. Publishing to Amazon ECR and deploying to EKS require the separate authorized manual release.

## 21. Validate runtime detection

**Command 1 — Inspect existing Kubernetes resources.**

```bash
kubectl get pods -n detection-lab
```

**Command 2 — Inspect existing Kubernetes resources.**

```bash
kubectl get pods -n falco
```

**Command 3 — Inspect existing Kubernetes resources.**

```bash
kubectl get pods -A | grep -i guardduty
```

Generate controlled test events only in a lab environment.

## 22. Run AI triage

```bash
python3 ai-triage/triage.py
```

## 23. Review incident reports

**Command 1 — List the relevant files.**

```bash
ls ai-triage/reports
```

**Command 2 — Review the report contents.**

```bash
sed -n '1,160p' ai-triage/reports/terminal-shell-report.md
```

## 24. Final checklist

- AWS CLI identity validated
- Terraform backend rebuilt
- ECR repository created
- EKS cluster rebuilt
- kubectl configured
- Falco installed
- GuardDuty enabled
- GuardDuty Runtime Monitoring enabled
- GuardDuty agent validated
- GitHub OIDC provider created
- GitHub Actions IAM role created
- GitHub repository variables configured
- Python validation completed
- Terraform validation completed
- Trivy filesystem scan completed
- SBOM generated
- Docker image built and scanned
- GitHub Actions completed
- EKS deployment validated
- Falco alerts reviewed
- GuardDuty findings reviewed
- AI triage reports generated
