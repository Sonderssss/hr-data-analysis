import pandas as pd

def promotion_analysis(df: pd.DataFrame, column: str):

    return (
        df.groupby(column)
        .agg(
            Count=('Promoted', 'count'),
            Promoted=('Promoted', lambda x: (x.mean() * 100).round(2)),
        )
        .sort_values(by='Promoted', ascending=False)
    )


if __name__ == "__main__":
    df = pd.read_parquet("data/processed/hr_data.parquet")

    df['Promoted'] = (df['Last Promotion Date'].notnull()).astype(int)

    print(promotion_analysis(df, 'Gender'))