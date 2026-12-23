# CloudForge Incident Runbook: Readiness Probe Failure

## Incident ID
CF-INC-001

## Severity 
SEV-3 (Local simulation)

## Summary
A Kubernetes Deployment rollout was unable to complete because the application readiness probe targeted an invalid HTTP endpoint.

## Environment
- Platform: CloudForge

- Cluster: kind-cloudforge

- Namespace: cloudforge

- Application: demo-api

## Symptoms
- New application pod remained unready.

- Readiness probe returned HTTP 404.

- Kubernetes rollout did not complete.

- Existing healthy pod could remain available.

## Detection
Commands:
kubectl --context kind-cloudforge -n cloudforge get pods

kubectl --context kind-cloudforge -n cloudforge describe pods -l app=demo-api

kubectl --context kind-cloudforge -n cloudforge rollout status deployment/demo-api --timeout=30s

## Root Cause
The Deployment readiness probe was incorrectly configured to request:

/health/broken

The application only implements:

/health/ready

The invalid endpoint returned HTTP 404.

## Impact
The replacement pod was excluded from ready Service endpoints.
The existing healthy pod could continue serving traffic during the failed rolling update.
No production systems were affected.

## Mitigation
Restore the correct readiness endpoint.

## Recovery Validation
- Deployment rollout completes.
- Pod becomes 1/1 Ready.
- Readiness endpoint returns HTTP 200.
- Application is accessible through port forwarding.

## Prevention

- Validate Kubernetes manifests.
- Test application health endpoints.
- Monitor rollout status.
- Use deployment health checks.
- Introduce automated deployment verification.

## Lessons Learned
Readiness and liveness probes serve different purposes.
A failed readiness probe prevents a pod from receiving normal Service traffic but does not independently restart the container.
A rolling Deployment can preserve availability when a replacement pod fails readiness.
