<div align="center">

# AtlasFit CRM

### Customer Relationship Management dashboard for a sportswear brand, built with Power BI

![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-2A78D6?style=for-the-badge)
![Power Query](https://img.shields.io/badge/Power%20Query-217346?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

**4 dashboard pages · 8 tables · 800 customers · 2 years of data**

**Author: [Hibatallah Achir](https://github.com/HIBA-ACHIR)**

![Sales overview](screenshots/1_overview.png)

</div>

> **Note:** AtlasFit is a fictional brand and all data is generated (January 2025 to 26 December 2026), in Moroccan dirham (MAD). The images in this README are previews drawn from that data, **not Power BI screenshots**.

---

## Contents

- [Project overview](#project-overview)
- [Dashboard](#dashboard)
- [Key findings](#key-findings)
- [Data model](#data-model)
- [Customer segmentation](#customer-segmentation)
- [KPIs](#kpis)
- [Getting started](#getting-started)
- [Project structure](#project-structure)
- [Limits and next steps](#limits-and-next-steps)
- [Author](#author)

---

## Project overview

A sportswear brand sells through an online shop and five stores, and also sells team kits to clubs, gyms and schools. Its customer information is useful only if the teams can read it in one place.

**Goal:** give the sales, marketing and customer service teams one view of the customer, to help them:

| | Objective |
|---|---|
| | Follow sales, margin and growth |
| | Know the best customers and spot those who are leaving |
| | Manage the B2B sales pipeline |
| | Measure what each marketing campaign brings back |
| | Monitor the quality of after-sales service |

**Sports covered:** Running · Football · Fitness · Outdoor · Swimming

---

## Dashboard

### 1. Sales overview
*How much do we sell, at what margin, and where?*

Sales, gross margin, orders, average order value and yearly growth, with the monthly trend and the split by channel, category, store and product.

![Sales overview](screenshots/1_overview.png)

### 2. Customer 360
*Who are our best customers, and who are we losing?*

Segments, repeat rate, age groups, acquisition sources and a customer list with recency, frequency and spend.

![Customer segmentation](screenshots/2_customers.png)

### 3. B2B pipeline
*Which team-kit deals are open, won or lost?*

Open and weighted pipeline, win rate, value by stage and results by sales representative.

![B2B pipeline](screenshots/3_pipeline.png)

### 4. Marketing and service
*Which campaigns pay off, and how good is our support?*

Budget, response rate, sales and return for each campaign, plus support tickets and satisfaction.

![Campaigns and customer service](screenshots/4_marketing_service.png)

---

## Key findings

These describe the generated sample data, so they show how to read the dashboard rather than facts about a real market.

| Finding | Possible action |
|---|---|
| Sales grew **13%**, from 2.26M MAD (2025) to 2.51M MAD (2026) | Keep tracking growth by category and store |
| **Outdoor** brings 32% of sales, **Swimming** only 9% | Review the swimming range and its seasonal offer |
| The **online shop** makes 38% of sales, more than any single store | Keep investing in the online experience |
| The top **20% of buyers** make 52% of sales | Create a loyalty programme for them |
| **165 customers** are at risk (no purchase for 91 to 180 days) | Send a win-back offer before they are lost |
| **Size exchanges** are 37% of support tickets | Improve the size guide on product pages |
| **Summer Swim 2025** is the only campaign with a negative return (-17%) | Rethink its channel or budget |

---

## Data model

A star schema: fact tables in the middle of the analysis, linked to descriptive tables.

```mermaid
erDiagram
    CUSTOMERS ||--o{ SALES : places
    PRODUCTS  ||--o{ SALES : "sold in"
    STORES    ||--o{ SALES : records
    CAMPAIGNS ||--o{ SALES : drives
    CALENDAR  ||--o{ SALES : dates
    CUSTOMERS ||--o{ TICKETS : opens
    CALENDAR  ||--o{ TICKETS : dates
    CALENDAR  ||--o{ OPPORTUNITIES : dates
```

| Table | Type | Rows | Content |
|---|---|---:|---|
| Sales | Fact | 7,850 | One row per order line |
| Tickets | Fact | 650 | Exchanges, delays, quality issues, refunds, questions |
| Opportunities | Fact | 220 | B2B deals |
| Customers | Dimension | 800 | Profile, city, favourite sport, acquisition source |
| Products | Dimension | 36 | Name, category, product line, price, cost |
| Stores | Dimension | 6 | Online shop and 5 stores |
| Campaigns | Dimension | 8 | Channel, budget, people reached, responses |
| Calendar | Dimension | 730 | Date table for time analysis |

---

## Customer segmentation

Based on **RFM** (Recency, Frequency, Monetary value). Rules are applied from top to bottom. Recency is counted from the latest sale in the data.

| Segment | Rule | Customers |
|---|---|---:|
| No purchase | Registered, never bought | 90 |
| Lost | Last purchase more than 180 days ago | 127 |
| At risk | Last purchase 91 to 180 days ago | 165 |
| Champion | Recent, 10 or more orders | 142 |
| Loyal | Recent, 4 to 9 orders | 168 |
| Occasional | Recent, 1 to 3 orders | 108 |

**Loyalty tiers** by total spend: Gold from 8,000 MAD · Silver from 3,000 MAD · Bronze below.

---

## KPIs

| Area | Measures |
|---|---|
| Sales | Total Sales, Gross Margin, Margin %, Orders, Average Order Value, Sales YoY % |
| Customers | Active Customers, Repeat Rate %, Revenue per Customer, Customers At Risk |
| B2B | Open Pipeline, Weighted Pipeline, Won Value, Win Rate % |
| Marketing | Response Rate %, Campaign Sales, Campaign ROI % |
| Service | Open Tickets, Avg Resolution Days, Avg Satisfaction |

**Main formulas**

```dax
Margin % = DIVIDE ( [Gross Margin], [Total Sales] )

Average Order Value = DIVIDE ( [Total Sales], [Orders] )

Repeat Rate % = DIVIDE ( [Repeat Customers], [Active Customers] )

Weighted Pipeline =
CALCULATE (
    SUMX ( Opportunities, Opportunities[DealValue] * Opportunities[Probability] ),
    NOT Opportunities[Stage] IN { "5. Won", "6. Lost" }
)
```

- **Sales YoY %** compares the latest year in the selection with the same period of the year before.
- **Campaign ROI** = (gross margin of campaign sales − budget) / budget.

---

## Getting started

**Requirements:** Windows and [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free). Python 3 is needed only to regenerate the data.

1. Double-click `SportCRM.pbip`.
2. Set the data folder if the project is not in its original location: **Home → Transform data → Edit parameters → DataFolder** (end the path with `\`).
3. Click **Refresh** on the Home ribbon. Visuals are empty until you do.
4. To share a single file, use **File → Save as → .pbix**.

If `.pbip` does not open, update Power BI Desktop, or enable the Power BI Project options under **File → Options → Preview features**.

**Regenerate the data:**

```bash
python generate_data.py
```

---

## Project structure

```
crm/
├── SportCRM.pbip               # Open this file in Power BI Desktop
├── SportCRM.SemanticModel/     # Tables, relationships, DAX measures
├── SportCRM.Report/            # The 4 report pages
├── data/                       # CSV source files
├── screenshots/                # Page previews
├── generate_data.py            # Sample data generator
└── README.md
```

---

## Limits and next steps

**Current limits**
- The data is generated, not real.
- The project has not yet been tested in Power BI Desktop.

**Ideas to go further**
- Replace the CSV files with a real database
- Add a sales forecast by sport and season
- Predict which customers are likely to leave
- Publish to the Power BI Service with scheduled refresh

---

## Author

**Hibatallah Achir**, [github.com/HIBA-ACHIR](https://github.com/HIBA-ACHIR)
