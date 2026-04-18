# Prometheus

## 1. What it is
Prometheus is an open-source systems monitoring and alerting toolkit.

## 2. Why used in project
It continuously scrapes metrics from our KServe prediction pods (e.g., API request latency, total requests, error rates) to ensure the service is healthy.

## 3. Installation
```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm install monitoring prometheus-community/kube-prometheus-stack -n monitoring
```

## 4. Commands
```bash
kubectl port-forward svc/monitoring-kube-prometheus-prometheus 9090:9090 -n monitoring
```

## 5. Configurations
```yaml
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: kserve-monitor
spec:
  endpoints:
  - port: metrics-port
    path: /metrics
```

## 6. Best Practices
- Use `ServiceMonitors` (Prometheus Operator) to automatically discover and scrape new KServe pods.
- Set up Alertmanager rules for high latencies or 5xx errors.

## 7. Troubleshooting
No data in Prometheus: Ensure your FastAPI app exposes a `/metrics` endpoint and that the Pod has the correct Prometheus annotations.

## 8. Real Project Example
Prometheus tracks `http_request_duration_seconds`. If the 99th percentile latency exceeds 500ms, Prometheus Alertmanager fires an alert to our engineering Slack.
