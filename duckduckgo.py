# DuckDuckGo Search

# Contains python script to find prices of an item, and outputs the Mean, Mode and Median of the prices it found. 

import re
import time
import statistics
from ddgs import DDGS
from xlsx_parser import parse_xlsx

FILENAME = "budget.xlsx"

def estimate_price(item_name: str):
    """
    Searches for the item's price and returns statistical estimates (Avg, Median, Mode).
    """
    query = f"{item_name} price in India"
    max_retries = 2
    
    # Regex for INR prices
    price_pattern = r'(?:(?:₹|Rs\.?|INR)\s?((?:\d{1,3}(?:,\d{3})*|\d+)(?:\.\d{1,2})?))|(?:((?:\d{1,3}(?:,\d{3})*|\d+)(?:\.\d{1,2})?)\s?(?:INR|Rs\.?|₹))'
    found_prices = []

    for attempt in range(max_retries):
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=12))
                
                for result in results:
                    text = f"{result.get('title', '')} {result.get('body', '')}"
                    for match in re.finditer(price_pattern, text, re.IGNORECASE):
                        price_str = match.group(1) or match.group(2)
                        try:
                            val = float(price_str.replace(",", ""))
                            if val > 0: # Filter out zero prices
                                found_prices.append(val)
                        except ValueError:
                            continue
            if found_prices:
                break
        except Exception:
            if attempt == max_retries - 1:
                break
            time.sleep(2)
        
    if not found_prices:
        return None

    try:
        avg = statistics.mean(found_prices)
        med = statistics.median(found_prices)
        try:
            mod = statistics.mode(found_prices)
        except statistics.StatisticsError:
            mod = "N/A"
            
        return {
            "avg": avg,
            "med": med,
            "mod": mod
        }
    except statistics.StatisticsError:
        return None

def main():
    print(f"Price Estimation for {FILENAME} (Avg/Med/Mode)")
    
    try:
        items_data = parse_xlsx(FILENAME)
        
        if not items_data:
            print("Error: No data found in Excel.")
            return

        print(f"\n{'Item Name':<35} | {'Avg (Mean)':<12} | {'Median':<12} | {'Mode':<12}")
        print("-" * 85)

        for row in items_data:
            item_name = row.get("Item Name")
            if not item_name or not str(item_name).strip():
                continue
                
            clean_name = item_name.strip()
            stats = estimate_price(clean_name)
            
            if stats:
                avg_str = f"₹{stats['avg']:,.2f}"
                med_str = f"₹{stats['med']:,.2f}"
                
                if isinstance(stats['mod'], (int, float)):
                    mod_str = f"₹{stats['mod']:,.2f}"
                else:
                    mod_str = str(stats['mod'])
                
                print(f"{clean_name:<35} | {avg_str:<12} | {med_str:<12} | {mod_str:<12}")
            else:
                print(f"{clean_name:<35} | {'Not Found':<12} | {'Not Found':<12} | {'Not Found':<12}")
            
            # Polite delay
            time.sleep(1.5)

    except Exception as e:
        print(f"Error: {e}")

    print("\n------------------------")

if __name__ == "__main__":
    main()