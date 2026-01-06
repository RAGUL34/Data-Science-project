from data_import_export import import_data, export_data
from data_cleaning import clean_data
from data_transformation import transform_data
from descriptive_statistics import descriptive_stats
from visualization import visualize
from probability_analysis import probability_analysis

from kmeans_clustering import kmeans_cluster

df = import_data()
df = clean_data(df)
df = transform_data(df)

descriptive_stats(df)
visualize(df)
probability_analysis(df)

kmeans_cluster(df)

export_data(df)
