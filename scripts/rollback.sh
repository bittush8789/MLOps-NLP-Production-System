#!/bin/bash
kubectl rollout undo deployment/mlops-api -n mlops-prod
echo "Rolled back to previous version."
