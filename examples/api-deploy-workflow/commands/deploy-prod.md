---
name: deploy-prod
description: "Deploy service to production after staging verification succeeds"
argument-hint: "[service-name]"
allowed-tools: Read Bash Grep Glob Write
---

# /deploy-prod

Deploy a service to production. Requires prior successful staging deployment.

## Usage

```
/api-deploy-workflow:deploy-prod [service-name]
```

## Behavior

1. Verify staging deployment is healthy (refuse if staging has errors)
2. Confirm with user before proceeding — production deploys require explicit approval
3. Apply production Kubernetes manifests with the same image tag as staging
4. Monitor rollout with 300s timeout
5. Run production health check
6. Tag the git release and push tag
7. Generate deployment summary with before/after metrics

If any step fails, halt and prompt user for manual decision (rollback or investigate).
