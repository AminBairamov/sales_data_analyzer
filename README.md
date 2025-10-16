# README.md — Sales Data Analyzer

##  Sales Data Analyzer

**Sales Data Analyzer** is a simple yet powerful Python tool for analyzing sales data from a CSV file.  
It calculates total sales, average product price, identifies the best-selling product, and visualizes results with clear charts.

---

##  Features

-  Reads and processes sales data from a CSV file (`sales_data.csv`)
-  Calculates:
  - Total number of sales entries
  - Total revenue
  - Average product price
  - Most popular (best-selling) product
-  Generates a bar chart of sales by product using **Matplotlib**
-  Handles common errors (missing file, empty data, invalid values)

---

##  Project Structure
sales_data_analyzer/
│
├── main.py # Main program logic
├── sales_data.csv # Example sales dataset
└── README.md # Documentation


---

## Installation and Usage

### Clone the repository or download the project
```bash
git clone https://github.com/AminBairamov/sales_data_analyzer.git
cd sales_data_analyzer

```
# Make sure you have a sales_data.csv file

# Example CSV structure:
Product,Price,Quantity
Laptop,1200,3
Phone,800,5
Headphones,150,10
Monitor,300,4
Make sure the column names match exactly: Product, Price, Quantity.

## Run the program

python main.py

# Example Output

--- Sales Data Report ---
Total entries: 4
Total revenue: $10,100.00
Average price: $612.50
Most popular product: Headphones
--------------------------

The program will display a bar chart showing the number of items sold per product.

# Technologies Used

Python 3.10+

pandas — for data manipulation

matplotlib — for data visualization

csv — for CSV file handling (standard library)

# Future Improvements
Export analysis to report.txt or report.xlsx

Add date-based filtering

Include revenue trends by month or product

Build a web version with Flask or Streamlit

# Author

# Amin Bairamov
# Email: bajramovamin52@gmail.com
# Github: https://github.com/AminBairamov

# License
This project is licensed under the MIT License.
You are free to use, modify, and distribute it with proper attribution.
