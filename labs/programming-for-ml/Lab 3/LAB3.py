import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from sklearn.metrics import pairwise_distances_argmin, pairwise_distances

# Open file
df = pd.read_csv("inc_vs_rent.csv")
X = df[["Annual rent sqm", "Avg yearly inc KSEK"]].values
print(df)

"""
Annual rent and avg annual income has two different units.
"""

# Create scatter plots
# Scatter plot Annual rent sqm vs Avg yearly inc KSEK
plt.scatter(df["Annual rent sqm"], df["Avg yearly inc KSEK"])
plt.title("Scatter plot Annual rent sqm vs Avg yearly inc KSEK")

plt.show()


# Implement k_means
def kmeans(X, n_clusters, rseed):
    """
    Input:
        X: the dataset to be clustered
        n_clusters: number of clusters we want our data to be grouped into

    Output:
        centers: np array, the centers coordinates
        labels: np array, the cluster memberships as found by Kmeans
    """

    # Randomly choose clusters:
    rng = np.random.RandomState(rseed)  # Generate a random number
    i = rng.permutation(X.shape[0])[:n_clusters]  # Get the n_cluster first elements from a randomly permulated sequence
    # with length equal to the number of rows in X
    centers = X[i]  # Retrieve from X the elements with index as found above and make those as our first random centers

    # Now that we generated the random centers we need to assign each point to one of these centers.
    # To do that we need to calculate the distances between points and their closest centers.
    while True:
        # Assign labels based on closest center
        # his function computes for each row in X,
        # the index of the row of centers which is closest (according to the specified distance).
        # as a parameter it also gets a metric to use for distance computation, default is euclidean

        labels = pairwise_distances_argmin(X, centers)

        # Find the new center of each cluster by calculating the mean of points of each cluster
        new_centers = []
        for i in range(n_clusters):
            updated_center = (X[labels == i].mean(0))  # Mean of points of cluster i

            new_centers.append(updated_center)

        new_centers = np.array(new_centers)

        # new_centers = np.array([X[labels == i].mean(0)
        # for i in range(n_clusters)])

        # Check for convergence
        if np.all(centers == new_centers):  # Test whether all array elements evaluate to True.
            break
        centers = new_centers

        """fig, ax = plt.subplots()
        ax.scatter(X[:, 0], X[:, 1], c=labels, s=50, cmap='viridis')
        #Plot the centroids also
        ax.scatter(centers[:, 0], centers[:, 1], c='black', s=100, alpha=0.9)
        plt.pause(0.5)
        plt.show()"""

    return centers, labels


def calculate_a_i(X, point, labels):
    cluster_id = labels[point]
    cluster_points = X[labels == cluster_id]  # Each point with the same label (same cluster) as the point considered
    a_i = np.mean(pairwise_distances([X[point]], cluster_points))  # Mean of the distance between the points
    return a_i


def calculate_b_i(X, point, labels, centers):
    cluster_id = labels[point]
    closest_cluster_label = -1
    min_dist = float("inf")

    for i, center in enumerate(centers):
        if i != cluster_id:
            cluster_dist = np.linalg.norm(X[point] - center)  # Euclidean distance to the center
            if cluster_dist < min_dist:  # Update the closest cluster
                min_dist = cluster_dist
                closest_cluster_label = i

    closest_cluster_points = X[labels == closest_cluster_label]
    b_i = np.mean(pairwise_distances([X[point]], closest_cluster_points))

    return b_i


def calculate_s_i(a_i, b_i):
    return (b_i - a_i) / max(a_i, b_i)


def calculate_silhouette_coefficients(X):
    avg_silhouette_list = []
    for n_clusters in range(2, 11):
        centers, labels = kmeans(X, n_clusters, rseed=2)
        silhouette_coefficients = []
        for i in range(len(X)):
            a_i = calculate_a_i(X, i, labels)
            b_i = calculate_b_i(X, i, labels, centers)
            s_i = calculate_s_i(a_i, b_i)
            silhouette_coefficients.append(s_i)
        avg_silhouette_score = np.mean(silhouette_coefficients)
        avg_silhouette_list.append(avg_silhouette_score)

    return avg_silhouette_list


s_score = calculate_silhouette_coefficients(X)
best_s = max(s_score)
best_n_clusters = s_score.index(best_s) + 2
print(f"list of silhouette scores: {s_score}")
print(f"best silhouette score: {best_s}")
print(f"best number of clusters: {best_n_clusters}")

centers, labels = kmeans(X, best_n_clusters, rseed=2)
fig, ax = plt.subplots()
ax.scatter(X[:, 0], X[:, 1], c=labels, s=50, cmap='viridis')
# Plot the centroids also
ax.scatter(centers[:, 0], centers[:, 1], c='black', s=100, alpha=0.9)
plt.pause(0.5)
plt.show()

new_data = [[1010, 320.12], [1258, 320], [980, 292.4]]
new_data_labels_index = pairwise_distances_argmin(new_data,
                                                  centers)  # It returns the index of the centroid that is closest to the new data points

new_data_labels_index.tolist()

for j, label in enumerate(new_data_labels_index):
    print(f"Predicted label for new data point {j + 1}: {label}")

fig, ax = plt.subplots()
# Scatter plot of the data points
scatter = ax.scatter(X[:, 0], X[:, 1], c=labels, s=50, cmap='viridis', label='Data Points')
# Plot the centroids
ax.scatter(centers[:, 0], centers[:, 1], c='black', s=100, alpha=0.9, marker='X', label='Centroids')
new_data = np.array(new_data)
# Plot the new data points with their predicted labels
ax.scatter(new_data[:, 0], new_data[:, 1], c=new_data_labels_index, s=50, cmap='viridis', marker='D', label='New Data')
plt.show()

# Not good prediction
