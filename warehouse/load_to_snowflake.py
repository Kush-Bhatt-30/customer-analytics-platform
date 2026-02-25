"""Placeholder loader to Snowflake
"""

def load_to_snowflake(file_path: str, table: str):
    # Placeholder: integrate with snowflake-connector-python in a real project
    print(f"Loading {file_path} to {table} in Snowflake")


if __name__ == "__main__":
    load_to_snowflake("data/gold/orders.csv", "orders")
