def clean_data(df):
    print("\nDataset BEFORE cleaning:")
    print(df.head())
    print(df.shape)

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Handle missing values
    df.fillna(method='ffill', inplace=True)

    print("\nDataset AFTER cleaning:")
    print(df.head())
    print(df.shape)

    return df
