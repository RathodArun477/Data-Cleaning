# Superstore Data Cleaning 🧹

## Objective
Acquire, clean, and prepare the Superstore Sales dataset for analysis.

## Dataset
- Source: Kaggle - Superstore Sales Dataset
- Rows: 9,800 | Columns: 18

## Issues Found & Fixed
| Issue | Fix Applied |
|---|---|
| 11 missing Postal Codes | Filled with 5401 (Burlington, Vermont) |
| Dates stored as strings | Converted to datetime format |
| Country column (single value) | Dropped — no analytical value |
| Sales outliers (1,145 rows) | Flagged with Sales_Outlier column |

## New Columns Added
- `Delivery Days` — days between Order Date and Ship Date
- `Sales_Outlier` — True/False flag for unusually high sales

## Files
| File | Description |
|---|---|
| `train.csv` | Original raw dataset |
| `cleaning.py` | Python cleaning script |
| `cleaned_superstore.csv` | Final cleaned dataset |

## Tools Used
- Python 3
- Pandas
- NumPy
