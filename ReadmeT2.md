# Task 2: Data Visualization and Storytelling

## Project overview
This project analyzes a Superstore-style sales dataset and presents the findings as a visual business report.

## Dataset
- File: `superstore_style_sales.csv`
- Rows: 720
- Period: 2024-01-01 to 2025-12-31
- Fields: Order ID, Order Date, Region, Segment, Category, Sub-Category, Quantity, Sales, Discount, Profit

**Important:** The dataset is simulated and generated for this internship exercise. It is not real company data.

## Deliverables
- `Task_2_Data_Visualization_and_Storytelling_Report.pdf` — completed visual report
- `superstore_style_sales.csv` — dataset used
- `charts/` — chart images used in the report
- `analysis.py` — reproducible analysis and chart-generation script

## Key analysis
1. Monthly sales trend
2. Sales and profit by category
3. Profit by region
4. Average profit by discount band

## Main findings from this simulated sample
- Total sales: $390,384.16
- Total profit: $37,483.02
- Overall profit margin: 9.60%
- Highest-sales category: Technology
- Highest-profit region: South
- Highest-sales month: 2024-04

## Tools
Python, pandas, NumPy, Matplotlib and ReportLab. The PDF can be used as the visual report deliverable; charts can also be recreated in Tableau or Power BI if required.

## How to reproduce
Install the dependencies:
```bash
pip install pandas numpy matplotlib reportlab
```
Run:
```bash
python analysis.py
```

## Submission note
Create a new public or private GitHub repository for this task, upload the files in this folder, and submit that repository URL using the internship submission link. No GitHub repository or submission link has been created by this package.
