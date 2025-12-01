"""
Orders Analytics Processor

This module processes an orders dataset and calculates:
- Total revenue (sum of quantity × price)
- Best-selling SKU (highest total quantity)
"""

import csv
import json
import sys
from pathlib import Path
from typing import Dict, Tuple


def load_orders(csv_path: str) -> list:
    """
    Load orders from a CSV file.
    
    Args:
        csv_path: Path to the CSV file
        
    Returns:
        List of dictionaries containing order data
        
    Raises:
        FileNotFoundError: If the CSV file doesn't exist
        ValueError: If the CSV file has invalid data
    """
    orders = []
    
    if not Path(csv_path).exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    
    try:
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            # Validate required columns
            required_columns = {'order_id', 'sku', 'quantity', 'price'}
            if not required_columns.issubset(reader.fieldnames):
                missing = required_columns - set(reader.fieldnames)
                raise ValueError(f"Missing required columns: {missing}")
            
            for row_num, row in enumerate(reader, start=2):  # Start at 2 (header is row 1)
                try:
                    # Validate and convert data types
                    order_id = row['order_id'].strip()
                    sku = row['sku'].strip()
                    
                    # Convert quantity and price to numeric values
                    try:
                        quantity = float(row['quantity'].strip())
                        price = float(row['price'].strip())
                    except ValueError as e:
                        raise ValueError(
                            f"Row {row_num}: Invalid numeric value - {e}"
                        )
                    
                    # Validate non-negative values
                    if quantity < 0:
                        raise ValueError(f"Row {row_num}: Quantity cannot be negative")
                    if price < 0:
                        raise ValueError(f"Row {row_num}: Price cannot be negative")
                    
                    # Validate non-empty required fields
                    if not order_id:
                        raise ValueError(f"Row {row_num}: order_id cannot be empty")
                    if not sku:
                        raise ValueError(f"Row {row_num}: sku cannot be empty")
                    
                    orders.append({
                        'order_id': order_id,
                        'sku': sku,
                        'quantity': quantity,
                        'price': price
                    })
                    
                except KeyError as e:
                    raise ValueError(f"Row {row_num}: Missing column - {e}")
                except Exception as e:
                    raise ValueError(f"Row {row_num}: {e}")
                    
    except csv.Error as e:
        raise ValueError(f"CSV parsing error: {e}")
    
    if not orders:
        raise ValueError("No valid orders found in CSV file")
    
    return orders


def calculate_total_revenue(orders: list) -> float:
    """
    Calculate total revenue from orders.
    
    Args:
        orders: List of order dictionaries
        
    Returns:
        Total revenue (sum of quantity × price)
    """
    return sum(order['quantity'] * order['price'] for order in orders)


def find_best_selling_sku(orders: list) -> Tuple[str, float]:
    """
    Find the SKU with the highest total quantity sold.
    
    Args:
        orders: List of order dictionaries
        
    Returns:
        Tuple of (sku, total_quantity)
    """
    sku_totals: Dict[str, float] = {}
    
    for order in orders:
        sku = order['sku']
        quantity = order['quantity']
        sku_totals[sku] = sku_totals.get(sku, 0) + quantity
    
    if not sku_totals:
        raise ValueError("No SKU data available")
    
    # Find SKU with maximum quantity
    best_sku = max(sku_totals.items(), key=lambda x: x[1])
    
    return best_sku[0], best_sku[1]


def process_orders(csv_path: str) -> dict:
    """
    Main function to process orders and generate analytics.
    
    Args:
        csv_path: Path to the CSV file
        
    Returns:
        Dictionary containing analytics results
    """
    orders = load_orders(csv_path)
    total_revenue = calculate_total_revenue(orders)
    best_sku, best_quantity = find_best_selling_sku(orders)
    
    return {
        "total_revenue": round(total_revenue, 2),
        "best_selling_sku": {
            "sku": best_sku,
            "total_quantity": int(best_quantity)
        }
    }


def main():
    """Main entry point for the script."""
    csv_file = "allsome_interview_test_orders.csv"
    
    try:
        results = process_orders(csv_file)
        
        # Output results as JSON
        output_json = json.dumps(results, indent=2)
        print(output_json)
        
        # Also save to file
        output_file = "orders_analytics.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(output_json)
        
        print(f"\nResults saved to {output_file}", file=sys.stderr)
        
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

