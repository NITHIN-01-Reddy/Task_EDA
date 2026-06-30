from src.loader import load_data
from src.insights import generate_insights
from src.statistics import (
    dataset_overview,
    summary_statistics,
    missing_values,
    unique_values
)

from src.visualization import (
    plot_histograms,
    plot_boxplots,
    plot_correlation,
    plot_pairplot,
    plot_countplots,
    survival_analysis,
    scatter_plot
)


def main():

    df = load_data("data/titanic.csv")

    # Statistics
    dataset_overview(df)
    summary_statistics(df)
    missing_values(df)
    unique_values(df)

    # Visualizations
    plot_histograms(df)

    plot_boxplots(df)

    plot_correlation(df)

    plot_pairplot(df)

    plot_countplots(df)

    survival_analysis(df)

    scatter_plot(df)

    generate_insights(df)


if __name__ == "__main__":
    main()