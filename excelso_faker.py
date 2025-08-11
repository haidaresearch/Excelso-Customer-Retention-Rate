import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_excelso_customer_data(num_orders=10000):
    """
    Generates synthetic customer data for Excelso House of Airlangga
    for customer retention analysis.

    Args:
        num_orders (int): The minimum number of orders to generate.

    Returns:
        pandas.DataFrame: A DataFrame containing the generated customer data.
    """

    start_date = datetime(2024, 1, 1)
    end_date = datetime(2024, 12, 31)
    time_between_dates = end_date - start_date
    total_days = time_between_dates.days

    data = {
        'order_id': [],
        'customer_id': [],
        'category': [],
        'purchase_date': [],
        'amount': []
    }

    # Simulate customer categories and spending habits
    customer_ids = set()
    while len(data['order_id']) < num_orders:
        customer_id = random.randint(10000, 99999)
        customer_ids.add(customer_id)

        # Assign categories based on a rough distribution
        category_choice = random.choices(['Gold', 'Platinum', 'Diamond'], weights=[0.6, 0.3, 0.1], k=1)[0]

        # Simulate multiple orders for some customers
        num_orders_for_customer = random.randint(1, 5)

        for _ in range(num_orders_for_customer):
            if len(data['order_id']) >= num_orders:
                break

            order_id = random.randint(10000000, 99999999)
            # Ensure unique order IDs
            while order_id in data['order_id']:
                 order_id = random.randint(10000000, 99999999)

            # Generate purchase date within the specified range
            random_days = random.randint(0, total_days)
            purchase_date = start_date + timedelta(days=random_days)

            # Simulate amount based on category
            if category_choice == 'Gold':
                amount = round(random.uniform(50000, 250000), 2)
            elif category_choice == 'Platinum':
                amount = round(random.uniform(200000, 700000), 2)
            else: # Diamond
                amount = round(random.uniform(500000, 1500000), 2)

            data['order_id'].append(order_id)
            data['customer_id'].append(customer_id)
            data['category'].append(category_choice)
            data['purchase_date'].append(purchase_date)
            data['amount'].append(amount)

    df = pd.DataFrame(data)

    # Ensure minimum number of orders is met
    if len(df) < num_orders:
        print(f"Warning: Could not generate exactly {num_orders} orders. Generated {len(df)}.")

    return df

# Generate the data
customer_df = generate_excelso_customer_data(num_orders=10000)

# Display the first few rows
print("Generated Customer Data:")
print(customer_df.head())

# Save the DataFrame to an Excel file
excel_filename = "excelso_customer_data.xlsx"
customer_df.to_excel(excel_filename, index=False)

print(f"\nData saved to {excel_filename}")

# Provide a download link in Google Colab
from google.colab import files
files.download(excel_filename)