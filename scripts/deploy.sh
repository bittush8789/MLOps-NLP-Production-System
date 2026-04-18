#!/bin/bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/
echo "Deployment applied to Kubernetes."
