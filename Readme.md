# Kubernetes & OpenShift YAML Manifests

Declarative YAML manifests for Kubernetes and OpenShift workloads, networking, storage, autoscaling, security, and cluster policies.

## Repository Structure

- `cluster/` — Namespaces, `ResourceQuota`, `LimitRange`, `Role`, and `RoleBinding`
- `workloads/` — `Deployment`, `StatefulSet`, `DaemonSet`, `Job`, and `CronJob`
- `networking/` — `Service` (`ClusterIP`, `NodePort`), `Ingress`, and `NetworkPolicy`
- `openshift/` — OpenShift `Route` (edge and re-encrypt TLS), `SecurityContextConstraints`, `BuildConfig`, and `ImageStream`
- `config/` — `ConfigMap` and `Secret`
- `storage/` — `PersistentVolumeClaim` (`ReadWriteOnce` and `ReadWriteMany`)
- `autoscaling/` — `HorizontalPodAutoscaler`
- `resilience/` — `PodDisruptionBudget`
- `security/` — `ServiceAccount`
- `observability/` — Health probe configurations (`livenessProbe`, `readinessProbe`, `startupProbe`)
- `scheduling/` — Zone spread/affinity and `PriorityClass`

## Usage

1. Inspect the manifest and adjust namespaces, image tags, storage classes, and resource limits for your cluster.
2. Perform a client-side dry run before applying:

   ```bash
   kubectl apply --dry-run=client -f <path/to/manifest.yaml>
