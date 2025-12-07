import pandas as pd

# Read the 10th_prediction dataset
df = pd.read_csv('10th_prediction.csv')

# Function to map numeric values to A/B/C/D
def map_value_to_grade(value):
    """
    Map numeric values to letter grades:
    15-20 -> A
    10-15 -> B
    5-10 -> C
    0-5 -> D
    """
    try:
        val = float(value)
        if 15 <= val <= 20:
            return 'A'
        elif 10 <= val < 15:
            return 'B'
        elif 5 <= val < 10:
            return 'C'
        elif 0 <= val < 5:
            return 'D'
        else:
            return 'A'  # Default for out of range
    except:
        return 'A'  # Default for non-numeric

# Get question columns (Q1 to Q8)
question_cols = ['Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7', 'Q8']

# Apply mapping to all question columns
for col in question_cols:
    if col in df.columns:
        df[col] = df[col].apply(map_value_to_grade)

# Rename columns to match the dataset structure
df_transformed = df.rename(columns={
    'Q1': 'Linguistic',
    'Q2': 'Musical',
    'Q3': 'Bodily',
    'Q4': 'Logical - Mathematical',
    'Q5': 'Spatial-Visualization',
    'Q6': 'Interpersonal',
    'Q7': 'Intrapersonal',
    'Q8': 'Naturalist'
})

# Keep only necessary columns
columns_to_keep = ['Job profession', 'Linguistic', 'Musical', 'Bodily', 
                   'Logical - Mathematical', 'Spatial-Visualization', 
                   'Interpersonal', 'Intrapersonal', 'Naturalist']

df_final = df_transformed[columns_to_keep]

# Save the transformed dataset
df_final.to_csv('10th_prediction_transformed.csv', index=False)

print("✅ Dataset transformed successfully!")
print(f"Total records: {len(df_final)}")
print("\nFirst few rows:")
print(df_final.head(10))
print("\nColumn names:")
print(df_final.columns.tolist())
print("\nValue distribution for first column (Linguistic):")
print(df_final['Linguistic'].value_counts())
