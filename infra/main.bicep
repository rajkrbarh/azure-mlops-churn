// Minimal Bicep template to create a storage account and AML workspace (example)
param location string = resourceGroup().location
param workspaceName string

resource storage 'Microsoft.Storage/storageAccounts@2022-09-01' = {
  name: '${workspaceName}stg'
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
}

resource aml 'Microsoft.MachineLearningServices/workspaces@2023-04-01' = {
  name: workspaceName
  location: location
  properties: {
    friendlyName: workspaceName
  }
}

output storageName string = storage.name
output amlName string = aml.name
