# Architecture Overview - Azure DevOps + Azure ML MLOps Pipeline

1. Developers & Data Scientists push code to Azure Repos / GitHub.
2. Azure Pipelines CI triggers training job or AML pipeline via `azure-pipelines/ci-training.yml`.
3. Model is registered in Azure ML Model Registry.
4. CD pipeline (azure-pipelines/cd-deploy.yml) pulls model, builds Docker image, pushes to ACR.
5. Deployment to ACI/AKS is performed and smoke tests validate the endpoint.
6. Monitoring & drift detection via Azure Monitor, AML monitoring jobs and scheduled retrain.
