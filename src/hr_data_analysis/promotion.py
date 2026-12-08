import pandas as pd
from scipy.stats import chi2_contingency

def promotion_analysis(df: pd.DataFrame, column: str):

    table = (
        df.groupby(column)
        .agg(
            Count=('Promoted', 'count'),
            Promoted=('Promoted', lambda x: (x.mean() * 100).round(2)),
        )
        .sort_values(by='Promoted', ascending=False)
    )

    p_value = chi2_contingency(pd.crosstab(df[column], df['Last Promotion Date'].notnull()))[1]
    
    gap = round(table['Promoted'].max() - table['Promoted'].min(), 2)

    print(f"--- {column} | Gap: {gap} pp | p-value: {p_value:.4f} ({'Real' if p_value < 0.05 else 'Luck'}) ---")

    return table


if __name__ == "__main__":
    df = pd.read_parquet("data/processed/hr_data.parquet")

    df['Promoted'] = (df['Last Promotion Date'].notnull()).astype(int)

    print(promotion_analysis(df, 'Gender'))