from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def kmeans_cluster(df):
    X = df[['Age', 'Cost', 'Length_of_Stay', 'Satisfaction']]

    kmeans = KMeans(n_clusters=3, random_state=42)
    df['Cluster'] = kmeans.fit_predict(X)

    plt.scatter(df['Cost'], df['Length_of_Stay'], c=df['Cluster'])
    plt.xlabel("Cost")
    plt.ylabel("Length of Stay")
    plt.title("Patient Health Clusters")
    plt.show()
