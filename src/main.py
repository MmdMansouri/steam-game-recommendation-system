
import json
import numpy as np
import pandas as pd

from content_based import ContentBased
from filter import filter_recommendation


def user_preferences():
    path = "../user_preference/user.json"
    with open(path, "r") as file:
        preferences = json.load(file)

    return preferences


def main():
    path_b = "../popularity_final/bayesian_rank.csv"
    # Step 1: Load Bayesian ranking
    bn_list = pd.read_csv(
        path_b,
        dtype={"appID": str}
    ).to_dict("records")
    path_p = "../popularity_final/popularity_rank.csv"

    # Step 2: Load Popularity ranking
    popularity_list = pd.read_csv(
        path_p,
        dtype={"appID": str}
    ).to_dict("records")

    # Step 3: Load embeddings
    detailed_embeddings = np.load(
        "../models/detailed_embeddings.npy"
    )

    short_embeddings = np.load(
        "../models/short_embeddings.npy"
    )

    # Step 4: Load game dataset
    df = pd.read_parquet("../data/raw/steam_games.parquet")

    df["appID"] = df["appID"].astype(str)

    # Step 5: Select target game
    game_id = "292030"  # The Witcher 3

    # Step 6: Load user preferences
    preferences = user_preferences()

    # Step 7: Content-Based Recommendation
    recommender = ContentBased(
        game_id=game_id,
        dataset=df,
        detailed_embeddings=detailed_embeddings,
        short_embeddings=short_embeddings
    )

    # Generate candidate games
    candidate_list = recommender.top_k(top_k=50)

    print("\n========== Content-Based Candidates ==========")
    print(candidate_list.head())

    # Step 8: Filtering and Ranking
    recommendation_filter = filter_recommendation(
        user_preference=preferences,
        game_id=game_id,
        bn_list=bn_list,
        popularity_list=popularity_list,
        candidate_list=candidate_list
    )

    # Step 9: Generate final recommendations
    final_recommendations = recommendation_filter.filtering(
        final_top_k=8
    )

    # Step 10: Display final results
    # Step 10: Display final results
    final_df = pd.DataFrame(final_recommendations)

    # Get game names from original dataset
    final_df = final_df.merge(
        df[["appID", "name"]],
        on="appID",
        how="left"
    )

    print("\n========== Final Recommendations ==========")

    print(
        final_df[
            ["appID", "name", "price", "genres"]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()
