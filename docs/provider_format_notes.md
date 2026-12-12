# Cloud Billing Format Analysis

## 1. Introduction

AWS and Azure provide billing information in different formats. Their column names, service descriptions, and cost representations are not always the same.

Our project needs to process this information and convert it into a common structure.

## 2. AWS Billing Format

Our mock AWS dataset contains:

- UsageStartDate
- UnblendedCost
- ProductCode
- UsageType
- ResourceId

AWS Cost and Usage Reports (CUR) provide detailed information about cloud resource usage and associated charges.

## 3. Azure Billing Format

Our mock Azure dataset contains:

- Date
- Cost
- ServiceName
- ResourceId

Azure Cost Management exports provide billing and usage information for Azure resources.

## 4. Main Differences

| AWS | Azure |
|---|---|
| UsageStartDate | Date |
| UnblendedCost | Cost |
| ProductCode | ServiceName |
| UsageType | Not included in current mock dataset |
| ResourceId | ResourceId |

## 5. Why Normalization Is Required

Different column names make it difficult to combine billing information from multiple cloud providers.

We need a common billing structure so that costs can be compared and analyzed together.

Our project will use FOCUS-inspired standardization to achieve this.

## 6. Important Note

The current AWS and Azure datasets are synthetic datasets created for this academic project. They represent simplified billing formats and are not actual provider invoice exports.

Full FOCUS compatibility requires additional fields, definitions, and validation rules.