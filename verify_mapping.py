import pandas as pd

# Read original dataset
df_original = pd.read_csv('10th_prediction.csv')
print("=" * 60)
print("ORIGINAL DATASET (10th_prediction.csv)")
print("=" * 60)
print("\nFirst 5 rows of numeric data:")
print(df_original[['Job profession', 'Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7', 'Q8']].head())

# Read transformed dataset
df_transformed = pd.read_csv('10th_prediction_transformed.csv')
print("\n" + "=" * 60)
print("TRANSFORMED DATASET (10th_prediction_transformed.csv)")
print("=" * 60)
print("\nFirst 5 rows with letter grades:")
print(df_transformed.head())

# Show mapping verification
print("\n" + "=" * 60)
print("MAPPING VERIFICATION")
print("=" * 60)
print("\nOriginal Q1 values → Transformed Linguistic values:")
for i in range(5):
    orig_val = df_original.loc[i, 'Q1']
    trans_val = df_transformed.loc[i, 'Linguistic']
    
    # Determine expected grade
    if 15 <= orig_val <= 20:
        expected = 'A'
    elif 10 <= orig_val < 15:
        expected = 'B'
    elif 5 <= orig_val < 10:
        expected = 'C'
    else:
        expected = 'D'
    
    status = "✅" if trans_val == expected else "❌"
    print(f"Row {i}: {orig_val} → {trans_val} (Expected: {expected}) {status}")

print("\n" + "=" * 60)
print("DATASET STATISTICS")
print("=" * 60)
print(f"\nTotal records: {len(df_transformed)}")
print(f"Total unique careers: {df_transformed['Job profession'].nunique()}")
print("\nTop 10 careers:")
print(df_transformed['Job profession'].value_counts().head(10))

print("\n" + "=" * 60)
print("GRADE DISTRIBUTION")
print("=" * 60)
for col in ['Linguistic', 'Musical', 'Bodily', 'Logical - Mathematical', 
            'Spatial-Visualization', 'Interpersonal', 'Intrapersonal', 'Naturalist']:
    print(f"\n{col}:")
    print(df_transformed[col].value_counts().sort_index())
