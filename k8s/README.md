# Kubernetes deployment

This directory contains Kubernetes manifests for running the full Cineverse stack:

- `backend` deployment and service
- `frontend` deployment and service
- `admin` deployment and service
- persistent storage for `/app/uploads`
- ingress for public access

## Before you apply

1. Push your Docker images and replace the placeholder image names in:
   - `backend-deployment.yaml`
   - `frontend-deployment.yaml`
   - `admin-deployment.yaml`
2. Copy `backend-secret.template.yaml` to a real secret file or edit it in-place with your actual values.
3. Replace ingress hosts in `ingress.yaml`:
   - `app.example.com`
   - `admin.example.com`
4. Set `CLIENT_URL` in `backend-configmap.yaml` to your frontend public URL.

## Apply

```bash
kubectl apply -f k8s/backend-secret.template.yaml
kubectl apply -k k8s/
```

Or with plain manifests:

```bash
kubectl apply -f k8s/
```

## Important note about uploads

The backend stores uploaded files on a persistent volume mounted at `/app/uploads`.

Because this project uses local filesystem uploads, the backend deployment is set to `replicas: 1`.
If you want to scale backend replicas horizontally, move uploads to shared storage such as EFS, S3, or another object/file storage solution.
