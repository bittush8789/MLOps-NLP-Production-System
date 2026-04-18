#!/bin/bash
kubectl port-forward svc/monitoring-grafana 8080:80 -n monitoring
