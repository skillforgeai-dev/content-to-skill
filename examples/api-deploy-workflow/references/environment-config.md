# Environment Configuration Reference

Patterns for managing environment-specific configuration across staging and production.

## Configuration Hierarchy

```
base/                    # Shared across all environments
├── deployment.yaml
├── service.yaml
└── configmap.yaml

overlays/
├── staging/             # Staging overrides
│   ├── kustomization.yaml
│   ├── replicas-patch.yaml
│   └── env-configmap.yaml
└── production/          # Production overrides
    ├── kustomization.yaml
    ├── replicas-patch.yaml
    ├── env-configmap.yaml
    └── hpa.yaml          # Auto-scaling (production only)
```

## Key Differences by Environment

| Setting | Staging | Production |
|---------|---------|------------|
| Replicas | 1-2 | 3+ (with HPA) |
| Resource limits | Relaxed | Strict (CPU/memory bounded) |
| Log level | DEBUG | INFO |
| Database | Staging DB (disposable) | Production DB (backed up) |
| Secrets | From staging vault | From production vault |
| Domain | staging-api.example.com | api.example.com |
| TLS | Self-signed OK | Must use CA-signed cert |

## Secrets Management

Never store secrets in git. Use one of:

1. **Kubernetes Secrets** with external secret operator (e.g., External Secrets, Sealed Secrets)
2. **Vault** (HashiCorp) with sidecar injection
3. **Cloud provider** native (AWS Secrets Manager, GCP Secret Manager)

Required secrets per environment:
- `DATABASE_URL` — connection string with credentials
- `API_KEY` — external service API keys
- `JWT_SECRET` — token signing key (must differ between staging and production)

## Common Config Mistakes

| Mistake | Impact | Prevention |
|---------|--------|------------|
| Same DB for staging and production | Data corruption risk | Enforce separate connection strings at infra level |
| Hardcoded URLs in code | Breaks across environments | Use environment variables exclusively |
| Missing resource limits in production | Pod eviction under load | Require limits in production kustomization |
| Shared JWT secret | Token from staging works in production | Generate unique secrets per environment |
