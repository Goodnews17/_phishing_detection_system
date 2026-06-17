import matplotlib.pyplot as plt
import seaborn as sns

def plot_label_distribution(df, output_path=None):
    plt.figure(figsize=(8, 6))
    sns.countplot(x='label', data=df, palette='viridis')
    plt.title('Distribution of Phishing vs Legitimate URLs')
    if output_path:
        plt.savefig(output_path)
    plt.show()
