import pandas as pd
import matplotlib.pyplot as plt

CSV_PATH = 'sample_data.csv'


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df


def summarize_data(df: pd.DataFrame) -> pd.DataFrame:
    return df.describe()


def plot_feature(df: pd.DataFrame, feature: str) -> None:
    plt.figure(figsize=(8, 4))
    df[feature].hist(bins=20)
    plt.title(f'Distribution of {feature}')
    plt.xlabel(feature)
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('feature_distribution.png')
    plt.close()


def main() -> None:
    try:
        df = load_data(CSV_PATH)
    except FileNotFoundError:
        print(f'Please add {CSV_PATH} to the project folder.')
        return

    print('Summary statistics:')
    print(summarize_data(df))
    if 'value' in df.columns:
        plot_feature(df, 'value')
        print('Saved feature_distribution.png')


if __name__ == '__main__':
    main()
