import pandas as pd 


def extract(file_path):
    df = pd.read_csv(file_path)

    print("Data loded successfully\n")

    print("First 5 rows")
    print(df.head(),"\n")

    print("shape:", df.shape)
    print("columns:", df.columns.tolist(),"\n")

    print("Data info:")
    print(df.info())

    return df 
