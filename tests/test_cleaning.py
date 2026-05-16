import pandas as pd

from app.services.cleaning_service import clean_sales_dataframe


def test_clean_sales_dataframe_maps_columns_and_removes_duplicates():
    raw = pd.DataFrame(
        {
            "Order Date": ["2024-01-01", "2024-01-01", "bad-date"],
            "Sales": ["1,000", "1,000", "500"],
            "Product Name": ["Chair", "Chair", "Desk"],
            "Category": ["Furniture", "Furniture", "Furniture"],
            "Region": ["North", "North", "South"],
        }
    )

    cleaned = clean_sales_dataframe(raw)

    assert list(cleaned.columns) == [
        "order_id",
        "order_date",
        "product",
        "category",
        "region",
        "quantity",
        "sales",
        "profit",
    ]
    assert len(cleaned) == 1
    assert cleaned.loc[0, "sales"] == 1000.0
    assert cleaned.loc[0, "quantity"] == 1


def test_clean_sales_dataframe_handles_superstore_state_and_region_columns():
    raw = pd.DataFrame(
        {
            "Order ID": ["CA-1001"],
            "Order Date": ["2024-01-05"],
            "State": ["California"],
            "Region": ["West"],
            "Product Name": ["Office Chair"],
            "Category": ["Furniture"],
            "Sales": [2500],
            "Profit": [400],
            "Quantity": [2],
        }
    )

    cleaned = clean_sales_dataframe(raw)

    assert len(cleaned) == 1
    assert cleaned.loc[0, "region"] == "West"
    assert cleaned.loc[0, "product"] == "Office Chair"
