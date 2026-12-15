# Food Delivery Performance & Restaurant Analytics

## Project Overview
This project analyzes food delivery operations to identify business trends, evaluate restaurant performance, and understand delivery efficiency.

The analysis is based on 1,000 food delivery orders recorded between January and June 2025.

## Objectives
- Analyze total, delivered, and cancelled orders.
- Measure average delivery time and on-time delivery percentage.
- Evaluate restaurant performance.
- Compare city-wise and delivery partner performance.
- Identify monthly order trends.
- Generate business insights through an interactive Power BI dashboard.

## Technology Stack
- Python – Data Cleaning and Analysis
- Pandas, NumPy – Data Processing
- Oracle Database – Data Storage
- SQL – Business Analysis and Views
- Power BI – Dashboard and Visualization
- Git & GitHub – Version Control

## Project Structure
```text
FoodDeliveryAnalysis/
│
├── dataset/
│   ├── raw/
│   └── cleaned/
│
├── python/
│   ├── scripts/
│   ├── notebooks/
│   └── reports/
│
├── oracle_sql/
│   ├── ddl/
│   ├── load/
│   ├── analysis/
│   └── views/
│
├── powerbi/
│
├── documentation/
├── screenshots/
├── demo/
│
├── README.md
└── requirements.txt
```

## Key Business Metrics

| Metric | Result |
|---|---:|
| Total Orders | 1,000 |
| Delivered Orders | 919 |
| Cancelled Orders | 81 |
| Average Delivery Time | 37.04 minutes |
| Average Restaurant Rating | 4.26 |
| On-Time Delivery | 68.88% |
| Cancellation Rate | 8.1% |
| Delivered Sales Value | ₹772,525 |

*On-time delivery is calculated using a 45-minute SLA assumption for this project.*

## Project Workflow
1. Data exploration and quality checks using Python.
2. Data cleaning and preprocessing.
3. Importing cleaned data into Oracle Database.
4. Writing SQL queries for business analysis.
5. Creating analytical SQL views.
6. Building interactive dashboards in Power BI.
7. Extracting business insights from the results.

## Key Insights
- 919 out of 1,000 orders were delivered successfully.
- The cancellation rate was 8.1%.
- On-time delivery performance was 68.88%.
- Biryani House had the lowest average delivery time among the analyzed restaurants.
- Green Bowl had the highest average delivery time.
- Monthly order volume remained relatively consistent from January to June 2025.

## Future Improvements
- Add real-time delivery tracking.
- Build predictive models for delivery delays.
- Develop customer segmentation.
- Add automated data refresh and reporting.

## Author
Akshay Yadav

B.Tech – Computer Science and Engineering
