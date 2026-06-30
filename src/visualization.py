import os
import matplotlib.pyplot as plt
import seaborn as sns

# Create outputs directory
os.makedirs("outputs", exist_ok=True)

# Better plot style
sns.set_theme(style="whitegrid")


def plot_histograms(df):
    """Generate histograms for all numerical columns."""

    numeric_cols = df.select_dtypes(include=["number"]).columns

    df[numeric_cols].hist(figsize=(15, 10), bins=20)

    plt.suptitle("Histograms of Numerical Features", fontsize=16)

    plt.tight_layout()

    plt.savefig("outputs/histograms.png")

    plt.close()


def plot_boxplots(df):
    """Generate boxplots for numerical columns."""

    numeric_cols = df.select_dtypes(include=["number"]).columns

    for col in numeric_cols:

        plt.figure(figsize=(8, 4))

        sns.boxplot(x=df[col].dropna())

        plt.title(f"Boxplot - {col}")

        plt.tight_layout()

        plt.savefig(f"outputs/{col}_boxplot.png")

        plt.close()


def plot_correlation(df):
    """Generate correlation heatmap."""

    numeric_df = df.select_dtypes(include=["number"])

    plt.figure(figsize=(10, 8))

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        linewidths=0.5
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig("outputs/correlation_heatmap.png")

    plt.close()


def plot_pairplot(df):
    """Generate pairplot."""

    data = df[["Age", "Fare", "Pclass", "Survived"]].dropna()

    g = sns.pairplot(
        data,
        hue="Survived",
        diag_kind="hist"
    )

    g.savefig("outputs/pairplot.png")

    plt.close("all")


def plot_countplots(df):
    """Generate countplots."""

    categorical_columns = [
        "Sex",
        "Pclass",
        "Embarked",
        "Survived"
    ]

    for col in categorical_columns:

        plt.figure(figsize=(6, 4))

        sns.countplot(data=df, x=col)

        plt.title(f"{col} Distribution")

        plt.tight_layout()

        plt.savefig(f"outputs/{col}_countplot.png")

        plt.close()


def survival_analysis(df):
    """Generate survival analysis plots."""

    plt.figure(figsize=(7, 5))

    sns.countplot(
        data=df,
        x="Sex",
        hue="Survived"
    )

    plt.title("Survival by Gender")

    plt.tight_layout()

    plt.savefig("outputs/survival_gender.png")

    plt.close()

    plt.figure(figsize=(7, 5))

    sns.countplot(
        data=df,
        x="Pclass",
        hue="Survived"
    )

    plt.title("Survival by Passenger Class")

    plt.tight_layout()

    plt.savefig("outputs/survival_class.png")

    plt.close()


def scatter_plot(df):
    """Generate scatter plot."""

    plt.figure(figsize=(8, 5))

    sns.scatterplot(
        data=df,
        x="Age",
        y="Fare",
        hue="Survived"
    )

    plt.title("Age vs Fare")

    plt.tight_layout()

    plt.savefig("outputs/age_vs_fare.png")

    plt.close()