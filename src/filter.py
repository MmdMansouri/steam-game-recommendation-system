import pandas as pd
import json

class filter_recommendation:
    def __init__(self, user_preference,game_id,bn_list,popularity_list,candidate_list):
        self.user_preference = user_preference
        self.game_id = game_id
        self.bn_list = bn_list
        self.popularity_list = popularity_list
        self.candidate_list = candidate_list.to_dict("records")
        self.candidate_ids = set(candidate_list["appID"])
        self.top_k_popularity = []
        self.top_k_bn = []
        self.user_top = []
        self.final_list = []

    def bayesian_filter(self, top_k=3):

        matched_games = [
            game for game in self.bn_list
            if str(game["appID"]) in self.candidate_ids
        ]

        top_games = sorted(
            matched_games,
            key=lambda x: float(x["bayesian_score"]),
            reverse=True
        )[:top_k]

        return top_games

    def popularity_filter(self, top_k=3):

        matched_games = [
            game for game in self.popularity_list
            if str(game["appID"]) in self.candidate_ids
        ]

        top_games = sorted(
            matched_games,
            key=lambda x: float(x["popularity_score"]),
            reverse=True
        )[:top_k]

        return top_games

    def user_filter(self, top_k=3):

        liked = set(self.user_preference["genres"]["liked"])
        disliked = set(self.user_preference["genres"]["disliked"])

        user_revenue = self.user_preference["price"]["user_revenue"]
        user_prefer_Paid = self.user_preference["price"]["prefer_Paid"]

        selected_ids = {
            game["appID"]
            for game in self.top_k_popularity + self.top_k_bn
        }

        for_user = []

        for game in self.candidate_list:

            if game["appID"] in selected_ids:
                continue

            if game["appID"] == self.game_id:
                continue

            genres = set(game["genres"])

            if genres & disliked:
                continue

            if not genres & liked:
                continue

            if game["price"] > user_revenue:
                continue

            if not user_prefer_Paid and game["price"] > 0:
                continue

            for_user.append(game)

        return for_user[:top_k]

    def filtering(self, final_top_k=8):

        self.top_k_popularity = self.popularity_filter(top_k=2)
        self.top_k_bn = self.bayesian_filter(top_k=2)
        self.user_top = self.user_filter(top_k=2)

        # Combine results
        self.final_list = (
                self.top_k_popularity +
                self.top_k_bn +
                self.user_top
        )

        # Remove duplicates based on appID
        unique_games = {}

        for game in self.final_list:
            unique_games[game["appID"]] = game

        self.final_list = list(unique_games.values())

        # Fill remaining slots from candidate games
        for game in self.candidate_list:

            if game["appID"] not in unique_games:

                if len(self.final_list) < final_top_k:
                    self.final_list.append(game)
                    unique_games[game["appID"]] = game
                else:
                    break

        return self.final_list[:final_top_k]


