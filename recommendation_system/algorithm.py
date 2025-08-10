# recommendation_system/algorithm.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from surprise import Reader, Dataset, SVD

class HybridRecommender:
    def __init__(self, users_df, shoes_df, interactions_df):
        self.users = users_df
        self.shoes = shoes_df
        self.interactions = interactions_df
        self.svd_model = None
        self.tfidf_matrix = None
        self.content_similarity_matrix = None

    def train_content_based(self):
        """
        Trains the content-based part of the algorithm using TF-IDF and Cosine Similarity.
        """
        print("Training content-based model...")
        self.shoes['combined_features'] = self.shoes['brand'] + ' ' + \
                                          self.shoes['type'] + ' ' + \
                                          self.shoes['material'] + ' ' + \
                                          self.shoes['color']
        
        tfidf = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = tfidf.fit_transform(self.shoes['combined_features'])
        self.content_similarity_matrix = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)
        print("Content-based model trained.")

    def train_collaborative_filtering(self):
        """
        Trains the collaborative filtering part using the Surprise library (SVD).
        """
        print("Training collaborative filtering model...")
        
        # We need a rating-like column for collaborative filtering.
        # Let's create a score based on interaction type.
        # purchase=5, wishlist=3, view=1. 'care' is not a rating, so we'll ignore it for this model.
        interaction_scores = self.interactions[self.interactions['interaction_type'] != 'care'].copy()
        interaction_scores['score'] = interaction_scores['interaction_type'].map({
            'purchase': 5,
            'wishlist': 3,
            'view': 1
        })
        
        reader = Reader(rating_scale=(1, 5))
        data = Dataset.load_from_df(
            interaction_scores[['user_id', 'shoe_id', 'score']], reader
        )
        trainset = data.build_full_trainset()
        
        self.svd_model = SVD(n_factors=50, n_epochs=20, lr_all=0.005, reg_all=0.02)
        self.svd_model.fit(trainset)
        print("Collaborative filtering model trained.")

    def get_content_based_recommendations(self, shoe_id, top_n=5):
        """
        Recommends shoes based on a given shoe's attributes.
        """
        if self.content_similarity_matrix is None:
            raise ValueError("Content-based model is not trained.")
            
        shoe_index = self.shoes[self.shoes['shoe_id'] == shoe_id].index[0]
        similar_shoes_indices = self.content_similarity_matrix[shoe_index].argsort()[-top_n-1:-1][::-1]
        
        recommended_shoe_ids = self.shoes.iloc[similar_shoes_indices]['shoe_id'].tolist()
        return recommended_shoe_ids
        
    def get_collaborative_recommendations(self, user_id, top_n=5):
        """
        Recommends shoes based on user-item interaction patterns.
        """
        if self.svd_model is None:
            raise ValueError("Collaborative filtering model is not trained.")
            
        all_shoes = self.shoes['shoe_id'].tolist()
        user_interactions = self.interactions[self.interactions['user_id'] == user_id]['shoe_id'].tolist()
        
        shoes_to_predict = [shoe_id for shoe_id in all_shoes if shoe_id not in user_interactions]
        
        predictions = [self.svd_model.predict(user_id, shoe_id) for shoe_id in shoes_to_predict]
        predictions.sort(key=lambda x: x.est, reverse=True)
        
        top_n_shoes = [pred.iid for pred in predictions[:top_n]]
        return top_n_shoes

    def get_hybrid_recommendations(self, user_id, top_n=5):
        """
        Generates a final list of recommendations by combining both models.
        """
        print(f"Generating hybrid recommendations for user {user_id}...")
        
        # 1. Get user's most recent interaction for a content-based boost
        last_purchased_shoe = self.interactions[(self.interactions['user_id'] == user_id) & 
                                                (self.interactions['interaction_type'] == 'purchase')].sort_values(by='timestamp', ascending=False)
        
        content_recs = []
        if not last_purchased_shoe.empty:
            last_shoe_id = last_purchased_shoe.iloc[0]['shoe_id']
            content_recs = self.get_content_based_recommendations(last_shoe_id, top_n=3)
        
        # 2. Get collaborative filtering recommendations
        collab_recs = self.get_collaborative_recommendations(user_id, top_n=top_n)
        
        # 3. Combine and de-duplicate recommendations
        hybrid_recs = list(dict.fromkeys(content_recs + collab_recs))
        
        # 4. Filter out items the user has already interacted with
        user_interacted_shoes = self.interactions[self.interactions['user_id'] == user_id]['shoe_id'].unique()
        final_recs = [rec for rec in hybrid_recs if rec not in user_interacted_shoes][:top_n]
        
        print(f"Hybrid recommendations generated for user {user_id}.")
        return final_recs