<div align="center">

# HELIX

### A fake company. A real data system.

HELIX generates the data of an invented company, then builds everything needed to understand it.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge)
![Prophet](https://img.shields.io/badge/Prophet-6A1B9A?style=for-the-badge)

</div>

---

<img src="Assests/Dashboard%20Screenshots/executive.png" alt="HELIX executive dashboard with revenue, orders and fulfillment" width="100%">

**Watch:** [full walkthrough](https://youtu.be/j34f0G0s3rk)

## The idea

Most dashboard projects start from a clean CSV. Real companies do not have one. HELIX starts from nothing: it designs the database, creates the records, checks them, loads them, models them and only then builds the dashboards.

## How it works

```mermaid
flowchart TD
    A["Python generates the data"] --> B["Validation scripts check it"]
    B --> C[("MySQL")]
    C --> D["Sales, customer, product, date and supplier tables"]
    D --> E["Prophet forecasts 12 months"]
    D --> F["Six Power BI dashboards"]
    E --> F
```

## The dashboards

| Sales | Inventory |
|:---:|:---:|
| <img src="Assests/Dashboard%20Screenshots/sales.png" alt="Sales dashboard"> | <img src="Assests/Dashboard%20Screenshots/inventory.png" alt="Inventory dashboard"> |
| **Customers** | **Suppliers** |
| <img src="Assests/Dashboard%20Screenshots/customers.png" alt="Customer dashboard"> | <img src="Assests/Dashboard%20Screenshots/supplier.png" alt="Supplier dashboard"> |
| **Forecast** | **About** |
| <img src="Assests/Dashboard%20Screenshots/forecast.png" alt="Forecast dashboard"> | <img src="Assests/Dashboard%20Screenshots/about.png" alt="About page"> |

## The data

All of it is generated for this project. No real company's information is used.

| Dataset | Rows |
|---|---:|
| Dates | 1,826 |
| Orders | 1,000 |
| Inventory | 300 |
| Products | 100 |
| Suppliers | 50 |
| Customers | 10 |

## Run it yourself

You need Python 3.10 or newer and MySQL. Power BI Desktop is needed only to open the dashboards.

```bash
git clone https://github.com/ranjith-nayak/HELIX.git
cd HELIX
pip install -r requirements.txt
```

The data checks work without a database:

```bash
python Python/validate_orders.py
```

To load the data, create the tables with the scripts in `Database/OLTP/Tables`, copy `.env.example` to `.env`, add your MySQL password, and run the `Python/load_*.py` scripts. Then build the reporting tables with the scripts in `SQL/Warehouse`.

## Project structure

```text
HELIX/
├── Python/            Data generation, validation, loading and forecasting
├── Database/          Source table definitions
├── SQL/               Reporting tables, analytics and tests
├── Forecasting(ML)/   Forecast input and output
├── Power BI/          Dashboard file
├── Design/ and Docs/  Requirements, data model and architecture
└── Dataset/Raw/       Generated CSV files
```

## Limitations

- With 10 customers and 1,000 orders, HELIX shows the full process, not enterprise scale.
- The forecast learns from 25 months of generated sales, so it demonstrates the method and does not predict a real business.

## Author

**Ranjith A R** · [GitHub](https://github.com/ranjith-nayak) · [LinkedIn](https://www.linkedin.com/in/ranjith-a-r) · [Portfolio](https://ranjith-a-r.vercel.app)

Licensed under [Apache 2.0](LICENSE).
