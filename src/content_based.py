import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


class ContentBased:

    def __init__(self, game_id, dataset, detailed_embeddings, short_embeddings):

        self.game_id = game_id
        self.dataset = dataset.reset_index(drop=True)

        # Store text embeddings separately
        self.detailed_embeddings = np.asarray(detailed_embeddings, dtype=np.float32)

        self.short_embeddings = np.asarray(short_embeddings, dtype=np.float32)

        # Check dataset and embedding dimensions
        assert len(self.dataset) == len(self.detailed_embeddings)
        assert len(self.dataset) == len(self.short_embeddings)

        # Define feature groups
        self.feature_groups = {
            "genres": [c for c in self.dataset.columns if c.startswith("genre_")],
            "categories": [
                c for c in self.dataset.columns if c.startswith("category_")
            ],
            "audio": [c for c in self.dataset.columns if c.startswith("audio_")],
            "platform": ["windows", "mac", "linux"],
            "price": [c for c in self.dataset.columns if c.startswith("price_")],
            "generation": [
                c for c in self.dataset.columns if c.startswith("generation_")
            ],
            "age": [c for c in self.dataset.columns if c.startswith("age_")],
            "dlc": [c for c in self.dataset.columns if c.startswith("dlc_")],
        }

        # Define feature weights
        self.weights = {
            "detailed_description": 0.28,
            "short_description": 0.12,
            "genres": 0.20,
            "categories": 0.15,
            "audio": 0.05,
            "platform": 0.05,
            "price": 0.05,
            "generation": 0.04,
            "age": 0.03,
            "dlc": 0.03,
        }

    def feature_matrices(self):

        feature_matrices = {}

        # Extract One-Hot and binary features
        for group, columns in self.feature_groups.items():

            # Ignore groups with missing columns
            columns = [c for c in columns if c in self.dataset.columns]

            if not columns:
                continue

            feature_matrices[group] = (
                self.dataset[columns].fillna(0).to_numpy(dtype=np.float32)
            )

        # Add text embeddings
        feature_matrices["detailed_description"] = self.detailed_embeddings

        feature_matrices["short_description"] = self.short_embeddings

        return feature_matrices

    def calculate_similarity(self):

        query_index = self.dataset.index[self.dataset["appID"] == self.game_id][0]

        feature_matrices = self.feature_matrices()

        similarities = {}

        for group, matrix in feature_matrices.items():
            query_vector = matrix[query_index].reshape(1, -1)

            sim = cosine_similarity(query_vector, matrix).flatten()

            similarities[group] = sim

        return similarities

    def top_k(self, top_k=50):

        similarities = self.calculate_similarity()

        final_scores = np.zeros(len(self.dataset), dtype=np.float32)

        active_weights = {
            group: weight
            for group, weight in self.weights.items()
            if group in similarities
        }

        total_weight = sum(active_weights.values())

        for group, weight in active_weights.items():
            final_scores += (weight / total_weight) * similarities[group]

        query_index = self.dataset.index[self.dataset["appID"] == self.game_id][0]

        final_scores[query_index] = -1

        top_indices = np.argsort(final_scores)[::-1][:top_k]

        results = self.dataset.iloc[top_indices][["appID", "price", "genres"]].copy()

        results["similarity"] = final_scores[top_indices]

        return results.reset_index(drop=True)
