from sklearn.preprocessing import StandardScaler, LabelEncoder

def transform_data(df):
    print("\nDataset BEFORE transformation:")
    print(df.head())

    # Encode categorical columns
    cat_cols = ['Gender', 'Condition', 'Procedure', 'Readmission', 'Outcome']
    encoder = LabelEncoder()

    print("\nEncoding categorical columns:")
    for col in cat_cols:
        df[col] = encoder.fit_transform(df[col])
        print(f"{col} encoded")

    # Scale numeric features
    scaler = StandardScaler()
    num_cols = ['Age', 'Cost', 'Length_of_Stay', 'Satisfaction']

    print("\nScaling numerical columns:")
    df[num_cols] = scaler.fit_transform(df[num_cols])
    print("Numeric columns scaled")

    print("\nDataset AFTER transformation:")
    print(df.head())

    return df
