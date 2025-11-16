# Azure MLOps - Customer Churn Prediction (Sample)

This repository is a complete sample demonstrating an **Azure DevOps + Azure Machine Learning (MLOps)** workflow:
- CI pipeline to train and register models in Azure ML
- CD pipeline to build, containerize, and deploy the model to ACI/AKS
- Monitoring and drift detection patterns
- Sample infra (Bicep) to provision resources

> ⚠️ This is a sample scaffold. Replace placeholders (service connections, resource names, secrets) with your environment values before running.

## Repo structure
- `azure-pipelines/` - sample Azure DevOps pipeline YAML for CI/CD
- `aml/` - Azure ML pipeline and related scripts
- `src/` - training & scoring code
- `infra/` - Bicep templates for core infra provisioning (storage, aml workspace, compute)
- `deploy/` - Dockerfile & deployment scripts
- `docs/` - architecture diagram and instructions

## Quickstart (high-level)
1. Create resources: resource group, storage account, AML workspace (use `infra/` Bicep templates).
2. Create Azure DevOps service connection with access to the subscription and ACR.
3. Push code to Azure Repos / GitHub and configure pipelines in `azure-pipelines/`.
4. Run CI (training) → model registered in Azure ML model registry.
5. Run CD (deployment) → ACI/AKS endpoint created, run smoke tests.

## Useful links
- Azure ML docs: https://learn.microsoft.com/azure/machine-learning/
- Azure DevOps YAML: https://learn.microsoft.com/azure/devops/pipelines/
