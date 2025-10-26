#%%
import time
import json
import requests
import pandas as pd
import datetime 

#%%
df = pd.read_csv("Stock Symbol.csv", 
                 dtype={"Symbol": "string", "Company Name": "string"},
                 usecols=["Symbol", "Company Name"],
                 encoding="cp1252")
#df = df.head(2)
#print(df)

df["API_URL"] = "https://www.nseindia.com/api/event-calendar?index=equities&symbol=" + df["Symbol"] + "&issuer=" + df["Company Name"].str.replace(" ", "%20")
#print(df)

PAGE_URL = "https://www.nseindia.com/companies-listing/corporate-filings-event-calendar"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": PAGE_URL,
    "Origin": "https://www.nseindia.com",
}



s = requests.Session()   
s.get(PAGE_URL, headers=HEADERS, timeout=10)
time.sleep(0.5)
print("hi")

#%%
# Define a function to get stock result dates
def get_stock_result_dates(url: str) -> list:
    resp = s.get(url, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    data = resp.json()
    pretty_data = json.dumps(data, indent=4)

    result_dates = []
    event_list = [
    "Financial Results",
    "Financial Results/Dividend",
    "Financial Results/Other business matters",
    "Financial Results/Dividend/Other business matters",
    "Financial Results/Fund Raising",
    "Financial Results/Dividend/Fund Raising/Other business matters"
    ]
    for record in data:
        if record["purpose"] in event_list:
            result_dates.append(record["date"])
            #print (record["date"])
    return result_dates[-5:]


df["Result_Dates"] = df["API_URL"].apply(get_stock_result_dates)

df.to_csv("Stock_Symbol_API_URLs.csv", index=False, encoding="cp1252")
print("hello")

# %%

