# Full-catalogue Retail Demand Forecasting

## Scope
- Forecasts every item-store series present in the supplied M5 `sales_train_validation.csv`.
- Generates a 28-day forecast using a Seasonal Naive benchmark (repeats the latest 7 daily sales).
- Detailed model comparisons (SARIMA, Prophet if installed, XGBoost, LightGBM and the experimental hybrid) remain in the representative-series validation section of the notebook.
- Inventory quantities are illustrative scenarios, not operational recommendations.

## Run
1. Run the notebook through the full-catalogue forecast and dashboard-export cells.
2. Open a terminal in `retail_forecasting_deployment`.
3. Run `python -m pip install -r requirements.txt`.
4. Run `streamlit run app.py`.

The notebook writes `all_item_store_forecasts.csv.gz` and `all_item_store_inventory_scenarios.csv` into this folder. Keep these generated files beside `app.py`.
