import pandas as pd

def load_data(path):
    try:
        # Try comma-separated first
        df = pd.read_csv(path)

        # If only one column exists, try tab-separated
        if df.shape[1] == 1:
            df = pd.read_csv(path, sep="\t")

        return df

    except Exception as e:
        print("Error loading dataset:", e)