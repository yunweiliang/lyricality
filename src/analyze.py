from pathlib import Path 
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans 
from sklearn.decomposition import PCA 
from sklearn.metrics import silhouette_score

from src.load import load_sonnets 
from src.features import sonnet_features 

SEED = 42
FIG = Path("reports/figures"); FIG.mkdir(parents=True, exist_ok=True) 
Path("data/processed".mkdir(parents=True, exist_ok=True))

def build_table():
    rows = [sonnet_features(s) for s in load_sonnets()]
    df = pd.DataFrame(rows) 
    df.insert(0, "sonnet", range(1, len(df) + 1))
    df.to_csv("data/processed/features.csv", index=False)
    return df 

def main():
    df = build_table() 
    X = df. drop(columns="sonnet")  

    # relationships between features 
    plt.figure(figsize=(8, 6))
    sns.heatmap(X.corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.tight_layout(); plt.savefig(FIG / "correlations.png", dpi=150); plt.close()

    # scale 
    Xs = StandardScaler().fit_transform(X)

    # how many clusters 
    scores = {}

    for k in range(2, 7):
        labels = KMeans(n_clusters=k, n_init=10, random_state=SEED).fit_predict(X) 
        scores[k] = silhouette_score(Xs, labels)
        print("Silhouette by k:", {k: round(v, 3) for k, v in scores.items()})
        best_k = max(scores, key=scores.get)

        df["cluster"] = KMeans (n_clusters=best_k, n_init=10, random_state=SEED).fit_predict(Xs)

        # visualize
        pca = PCA(n_components=2, random_state=SEED)
        Z = pca.fit_transform(Xs)
        print("Explained vairance:", pca.explained_variance_ratio_.round(3))
        plt.scatter(Z[:, 0], Z[:, 1], c=df["cluster"], cmap="tab10", s=25)
        plt.xlabel("PC1"); plt.ylabel("PC2"); plt.title(f"Sonnets, k={best_k}")
        plt.savefig(FIG / "pac_clusters.png", dpi=150); plt.close()

        # interpret 
        print(df.groupby("cluster").mean(numeric_only=True).round(2).T)

        print(pd.DataFrame(pca.components_, columns=Xs.columns, index=["PC1", "PC2"]).round(2).T)

if __name__ == "__main__":
    main()
              