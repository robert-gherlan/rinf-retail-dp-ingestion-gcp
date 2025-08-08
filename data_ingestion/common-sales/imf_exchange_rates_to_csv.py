import pandas as pd
from tqdm import tqdm
from datetime import datetime

def main():
    # Make a dataframe with dates we want to pull
    exchange_rates_date_range = pd.date_range("2023-01-01", datetime.today())
    df = pd.DataFrame(exchange_rates_date_range, columns=["dates"])
    df["year"] = df["dates"].dt.year
    df["month"] = df["dates"].dt.month
    df = df.groupby(["year", "month"])["dates"].min().reset_index()

    # Extract the IMF data
    mts = []
    for current_date in tqdm(df["dates"]):
        try:
            url = f"https://www.imf.org/external/np/fin/data/rms_mth.aspx?SelectDate={current_date:%Y-%m-%d}&reportType=REP"
            # Read in from the website
            results = pd.read_html(url)
            results[5].columns = results[5].columns.droplevel(0)

            # Table 1
            tempdf = results[5].set_index("Currency").T
            tempdf.index = pd.to_datetime(tempdf.index.str.replace(",", ", "))
            if results[6].shape == (2, 2):
                mts.append(tempdf)
                continue

            # Table 2
            results[6].columns = results[6].columns.droplevel(0)
            tempdf2 = results[6].set_index("Currency").T
            tempdf2.index = pd.to_datetime(tempdf2.index.str.replace(",", ", "))

            # Concat
            monthall = pd.concat([tempdf, tempdf2])
            mts.append(monthall)
        except Exception as e:
            print(f"Broke for month {current_date:%Y-%m-%d}: {e}")
    exchange_data = pd.concat(mts)

    # Clean up the column names
    exchange_data.columns = exchange_data.columns.str.lower() \
        .str.replace('.', '', regex=False) \
        .str.replace('  (1)', '', regex=False) \
        .str.replace('  (2)', '', regex=False) \
        .str.replace(' ', '_', regex=False)

    # Create a dataset that is currency price relative to USD
    to_usd_df = pd.DataFrame(index=exchange_data.index)
    for currency in exchange_data.columns:
        ex_rate_col = currency.lower().replace('  (1)', '').replace(' ', '_') \
            .replace('.', '') + '_to_usd'
        to_usd_df[ex_rate_col] = 1 / exchange_data[currency]
    to_usd_df = to_usd_df.reset_index().rename(columns={'index': 'date'})

    # To CSV
    to_usd_df.set_index('date').to_csv(
        'data_ingestion/common-sales/input/exchange_rate_to_usd.csv')

if __name__ == "__main__":
    main()
