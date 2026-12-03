import pandas as pd
from scipy.stats import f_oneway, kruskal

factors = [
    "Department",
    "Position",
    "Employment Status",
    "Age Band",
    "Gender",
    "Benefits Enrolled",
    "Joining Date",
    "Salary Band",
    "Performance Score",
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

def analyze_satisfaction(df:pd.DataFrame, factors:list[str]):
    summary_list = []

    for factor in factors:

        table = find_satisfaction(df, factor)

        # Highest group name
        highest_group = table['Avg Job Satisfaction'].idxmax()

        # Highest value
        highest_value = table['Avg Job Satisfaction'].max()

        # Lowest group name
        lowest_group = table['Avg Job Satisfaction'].idxmin()

        # Lowest value
        lowest_value = table['Avg Job Satisfaction'].min()

        # Difference between the highest group and the lowest group
        gap = highest_value - lowest_value

        smallest_group_size = table['Counts'].min()

        groups = [
                group['Job Satisfaction'].dropna().values
                for _, group in df.groupby(factor, observed=False)
                if not group['Job Satisfaction'].dropna().empty
             ]

        if len(groups) >= 2:
            _, p_value_anova = f_oneway(*groups)
            _, p_value_kruskal = kruskal(*groups)
        else: 
            p_value_anova, p_value_kruskal = float('nan'), float('nan')

        row_dict = {
            "Factor": factor,
            "Highest Group": str(highest_group),
            "Highest Value": highest_value,
            "Lowest Group": str(lowest_group),
            "Lowest Value": lowest_value,
            "Gap": round(gap, 2),
            "Smallest Group Size": smallest_group_size,
            "Anova p-value": round(p_value_anova, 4),
            "Kruskal p-value": round(p_value_kruskal, 4)
        }

        summary_list.append(row_dict)

    return pd.DataFrame(summary_list).sort_values(by='Gap', ascending=False)

if __name__ == "__main__":
    # Load df first
    df = pd.read_parquet('data/processed/hr_data.parquet')

     # Ensure we are using plain Years for the analysis
    df['Joining Date'] = df['Joining Date'].dt.year

    # Run the single-factor breakdown
    print("--- Age Band Breakdown ---")
    print(find_satisfaction(df, 'Age Band'))

    # Run the full summary with statistical tests
    print("\n--- All Factors Summary ---")
    summary_df = analyze_satisfaction(df, factors)
    print(summary_df.to_string(index=False))

    # Save it as a Parquet
    print("\n--- Saving Satisfaction Scoreboard ---")
    summary_df.to_parquet('data/processed/job_satisfaction_scoreboard.parquet')
    print("Saved at: 'data/processed/job_satisfaction_scoreboard.parquet' ")