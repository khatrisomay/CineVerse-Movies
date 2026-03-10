# CineVerse Terraform Deployment

This Terraform stack automates:

1. Creating 3 ECR repositories (`backend`, `frontend`, `admin`).
2. Building Docker images locally and pushing them to ECR.
3. Creating an EC2 instance with IAM permissions to pull from ECR.
4. Pulling and running containers on EC2 automatically through `user_data`.

## Prerequisites

- Terraform installed.
- Docker installed and running on the machine where you run Terraform.
- AWS CLI installed and authenticated (`aws configure`).
- Permissions to create ECR, EC2, IAM, VPC SG resources.

## Deploy

1. Copy `terraform.tfvars.example` to `terraform.tfvars`.
2. Fill values, especially `backend_env_file_base64`.
3. Run:

```powershell
cd terraform
terraform init
terraform apply
```

## Access

After `apply`:

- Frontend: `http://<ec2_public_ip>:5173`
- Admin: `http://<ec2_public_ip>:5174`
- Backend API: `http://<ec2_public_ip>:5000`

Use outputs:

```powershell
terraform output
```

## Redeploy New Images

Update `image_tag` (or modify Dockerfiles) and run `terraform apply` again.

## Notes

- `backend_env_file_base64` is written to `/opt/cineverse/backend.env` on EC2.
- Uploaded files are persisted at `/opt/cineverse/uploads`.
- Security group currently exposes ports `22`, `5000`, `5173`, `5174` to `allowed_cidr_blocks`.
