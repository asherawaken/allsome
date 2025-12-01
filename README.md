# Orders Analytics Processor

A Python program that processes an orders dataset and generates useful analytics including total revenue and best-selling SKU identification.

## Features

- **Total Revenue Calculation**: Sums up all revenue from orders (quantity × price)
- **Best-Selling SKU**: Identifies the SKU with the highest total quantity sold
- **Robust Error Handling**: Validates CSV data and handles missing/invalid entries gracefully
- **JSON Output**: Produces clean, structured JSON output

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Setup

1. Ensure Python 3.6+ is installed on your system:
   ```bash
   python --version
   ```

2. Place the CSV file (`allsome_interview_test_orders.csv`) in the same directory as the script.

3. The CSV file should have the following columns:
   - `order_id`: Unique identifier for each order
   - `sku`: Stock Keeping Unit identifier
   - `quantity`: Number of items ordered
   - `price`: Price per item

## How to Run

### Basic Usage

Run the script from the command line:

```bash
python process_orders.py
```

The program will:
1. Load the CSV file (`allsome_interview_test_orders.csv`)
2. Process the orders data
3. Display the results as JSON in the console
4. Save the results to `orders_analytics.json`

### Example Output

```json
{
  "total_revenue": 610.0,
  "best_selling_sku": {
    "sku": "SKU-A123",
    "total_quantity": 5
  }
}
```

### Programmatic Usage

You can also import and use the functions in your own code:

```python
from process_orders import process_orders

results = process_orders("allsome_interview_test_orders.csv")
print(results)
```

## CSV File Format

The CSV file should be formatted as follows:

```csv
order_id,sku,quantity,price
1001,SKU-A123,2,50
1002,SKU-B456,1,120
1003,SKU-A123,3,50
1004,SKU-C789,5,20
1005,SKU-B456,2,120
```

## Error Handling

The program handles various error scenarios:

- **Missing CSV file**: Clear error message if the file doesn't exist
- **Invalid CSV format**: Validates required columns are present
- **Invalid data types**: Checks that quantity and price are numeric
- **Negative values**: Validates that quantities and prices are non-negative
- **Empty fields**: Ensures required fields (order_id, sku) are not empty
- **Empty dataset**: Handles cases where no valid orders are found

## Code Structure

The program is organized into modular functions:

- `load_orders()`: Loads and validates CSV data
- `calculate_total_revenue()`: Computes total revenue
- `find_best_selling_sku()`: Identifies best-selling SKU
- `process_orders()`: Main processing function
- `main()`: Entry point with error handling

## Testing

To verify the program works correctly:

1. Ensure `allsome_interview_test_orders.csv` exists in the same directory
2. Run: `python process_orders.py`
3. Check that the output JSON matches the expected format
4. Verify `orders_analytics.json` is created with the results

## License

This is a sample project for evaluation purposes.

