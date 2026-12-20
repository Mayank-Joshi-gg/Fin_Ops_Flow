import pandas as pd

FOCUS_VERSION = "1.0"

FOCUS_SCHEMA = {
    "BillingPeriodStart": "Date when billing period starts",
    "BillingPeriodEnd": "Date when billing period ends",
    "ChargePeriodStart": "Date when the charge starts",
    "ChargePeriodEnd": "Date when the charge ends",
    "ProviderName": "Name of cloud provider",
    "PublisherName": "Name of the service publisher",
    "ServiceName": "Name of cloud service",
    "ServiceCategory": "Common category of service",
    "ResourceId": "Unique resource identifier",
    "BillingCurrency": "Currency used for billing",
    "BilledCost": "Cost used for billing",
    "EffectiveCost": "Cost after applicable discounts and amortization",
    "ChargeCategory": "Type of billing charge"
}


def display_focus_schema():

    print("\nFinOpsFlow FOCUS Schema")
    print("FOCUS Version:", FOCUS_VERSION)

    schema_data = []

    for column, description in FOCUS_SCHEMA.items():
        schema_data.append({
            "Column Name": column,
            "Description": description
        })

    schema_df = pd.DataFrame(schema_data)

    print("\nStandard Columns:")
    print(schema_df.to_string(index=False))

    print("\nTotal Columns:", len(FOCUS_SCHEMA))


if __name__ == "__main__":
    display_focus_schema()
