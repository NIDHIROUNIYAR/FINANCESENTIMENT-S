import os
import pandas as pd
from sentiment import process_stock_csv

def process_sector(folder_path, sector_name):
    results = []
    for filename in os.listdir(folder_path):
        if filename.endswith('.csv'):
            filepath = os.path.join(folder_path, filename)
            symbol = filename.replace(".csv", "")
            result = process_stock_csv(filepath, symbol, sector_name)
            results.append(result)
    return results

if __name__ == "__main__":
    base_dir = "datasets"

    sectors = {
    "commercial_banking": "Commercial Banking",
    "DEVBANK": "Development Bank",
    "finance": "Finance",
    "HOTELS": "Hotels",
    "Hydropower": "Hydropower",
    "Investment": "Investment",
    "Life_Insurance": "Life Insurance",
    "Manufacturing_&_Processing": "Manufacturing & Processing",
    "microfinance": "Microfinance",
    "NONLIFEINSURANCE": "Non-life Insurance",
    "OTHER": "Other",
    "Trading": "Trading"
    }

    all_results = []

    for folder, display_name in sectors.items():
        folder_path = os.path.join(base_dir, folder)
        sector_results = process_sector(folder_path, display_name)
        all_results.extend(sector_results)

    final_df = pd.DataFrame(all_results)
    final_df.to_csv("sentiment_results.csv", index=False)
    print("Sentiment analysis complete. Results saved to sentiment_results.csv")