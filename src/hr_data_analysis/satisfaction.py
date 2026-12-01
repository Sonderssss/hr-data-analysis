import pandas as pd

factors = [
    "Department",
    "Position",
    "Employment Status",
    "Age Band",
    "Gender"
]

def find_satisfaction( df: pd.DataFrame , column:str):
    return (
        df.groupby(column, observed=False)['Job Satisfaction']
        .agg(
            Counts='count',
            **{'Avg Job Satisfaction': 'mean'}
        )
        .round({'Avg Job Satisfaction': 2})
        .sort_values(by='Avg Job Satisfaction', ascending=False)
    )

if __name__ == "__main__":
    df = pd.read_parquet('data/processed/hr_data.parquet')
    print(find_satisfaction(df, 'Age Band'))