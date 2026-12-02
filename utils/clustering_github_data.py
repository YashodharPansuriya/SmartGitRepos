from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import PCA
from sklearn.cluster import DBSCAN


# Function to cluster files based on content
def cluster_git_data(files_dict, eps=0.5, min_samples=5):
    file_names = list(files_dict.keys())
    file_contents = list(files_dict.values())
    vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
    X = vectorizer.fit_transform(file_contents)
    pca = PCA(n_components=0.95)
    x = pca.fit_transform(X.toarray())
    
    dbscan = DBSCAN(eps=eps, min_samples=min_samples)
    dbscan.fit(x)
    
    labels = dbscan.labels_
    clusters = {}
    for i, label in enumerate(labels):
        if label in clusters:
            clusters[label].append(file_names[i])
        else:
            clusters[label] = [file_names[i]]
    
    return clusters


