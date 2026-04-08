---
name: deploy-staging
description: "Deploy service to staging environment with automated health checks and verification"
argument-hint: "[service-name]"
allowed-tools: Read Bash Grep Glob Write
---

# /deploy-staging

Deploy a service to the staging environment with full validation pipeline.

## Usage

```
/api-deploy-workflow:deploy-staging [service-name]
```

## Behavior

1. Validate that all tests pass for the current branch
2. Build and push container image tagged with git SHA
3. Update staging Kubernetes manifests with new image tag
4. Apply manifests to staging namespace
5. Wait for rollout completion (timeout: 300s)
6. Run health check against staging endpoint
7. Report deployment status with version info

If health check fails, automatically trigger rollback and report the failure.
