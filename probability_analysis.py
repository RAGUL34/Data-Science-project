import seaborn as sns
import matplotlib.pyplot as plt

def probability_analysis(df):
    sns.kdeplot(df['Length_of_Stay'], fill=True)
    plt.title("Probability Distribution of Length of Stay")
    plt.show()
