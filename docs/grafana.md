# Grafana

## 1. What it is
Grafana is an open-source analytics and interactive visualization web application.

## 2. Why used in project
It connects to Prometheus to provide beautiful, real-time dashboards of our model's performance, infrastructure health, and statistical data drift.

## 3. Installation
```bash
Installed via the `kube-prometheus-stack` Helm chart.
```

## 4. Commands
```bash
kubectl port-forward svc/monitoring-grafana 8080:80 -n monitoring
```

## 5. Configurations
```yaml
apiVersion: 1
datasources:
  - name: Prometheus
    type: prometheus
    url: http://monitoring-kube-prometheus-prometheus.monitoring:9090
```

## 6. Best Practices
- Provision dashboards as code using ConfigMaps to ensure they survive cluster recreations.
- Group related metrics (System vs Model Drift) into separate dashboard panels.

## 7. Troubleshooting
Queries failing: Verify the PromQL syntax in the panel and ensure Prometheus is actively scraping the target.

## 8. Real Project Example
We built a centralized 'MLOps Control Center' dashboard in Grafana showing KServe RPS, EC2 node utilization, and our custom ML drift metrics.
