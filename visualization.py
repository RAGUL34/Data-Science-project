import matplotlib.pyplot as plt
import seaborn as sns

def visualize(df):
    # Age distribution
    sns.histplot(df['Age'], kde=True)
    plt.title("Age Distribution")
    plt.show()

    # Cost vs Length of Stay
    sns.scatterplot(x='Cost', y='Length_of_Stay', data=df)
    plt.title("Cost vs Length of Stay")
    plt.show()

    # Correlation heatmap
    sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.show()
