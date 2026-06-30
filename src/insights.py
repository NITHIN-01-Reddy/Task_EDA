def generate_insights(df):

    print("\n" + "="*60)
    print("EXPLORATORY DATA ANALYSIS INSIGHTS")
    print("="*60)

    print("\n1. Dataset Shape")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\n2. Missing Values")
    print(df.isnull().sum())

    print("\n3. Average Age")
    print(round(df["Age"].mean(), 2))

    print("\n4. Average Fare")
    print(round(df["Fare"].mean(), 2))

    print("\n5. Survival Rate")

    survival_rate = df["Survived"].mean() * 100
    print(f"{survival_rate:.2f}%")

    print("\n6. Male vs Female")

    print(df["Sex"].value_counts())

    print("\n7. Passenger Class")

    print(df["Pclass"].value_counts())

    print("\n8. Embarked Ports")

    print(df["Embarked"].value_counts())