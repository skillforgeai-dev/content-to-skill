---
name: rollback
description: "Roll back a deployment to the previous stable version"
argument-hint: "[service-name] [environment]"
allowed-tools: Read Bash Grep Glob
---

# /rollback

Immediately roll back a service to its previous stable version.

## Usage

```
/api-deploy-workflow:rollback [service-name] [staging|production]
```

## Behavior

1. Identify the current and previous deployment versions
2. Execute `kubectl rollout undo` for the target namespace
3. Wait for rollback rollout to complete
4. Run health check against the rolled-back version
5. Report rollback status with version details
6. If production rollback, alert the team

No user confirmation required — rollback is designed for emergency use.
