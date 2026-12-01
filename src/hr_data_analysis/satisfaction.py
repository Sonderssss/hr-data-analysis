import pandas as pd

factors = [
    "Department",
    "Position",
    "Employment Status",
    "Age Band",
    "Gender"
]

def find_satisfaction( df: pd.DataFrame , column:str):
    # Get count of each Positions 
    column_satisfaction_counts = df.groupby(column)['Job Satisfaction'].agg('count')

    # Calculate the average Job Satisfaction per Position
    columnn_satisfaction_means = pd.pivot_table(df, 
                                                index=column, 
                                                values='Job Satisfaction', 
                                                aggfunc='mean').round(2).sort_values(by='Job Satisfaction', ascending=False)

    # Combine the two tables 
    result = pd.concat([column_satisfaction_counts, columnn_satisfaction_means], axis=1)
    result.columns = ['Counts', 'Avg Job Satisfaction']
    print(result)

if __name__ == "__main__":
    df = pd.read_parquet('data/processed/hr_data.parquet')
    find_satisfaction(df, 'Age Band')