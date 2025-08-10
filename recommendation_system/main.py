# recommendation_system/main.py
import pandas as pd
from recommendation_system.utils import create_synthetic_data
from recommendation_system.algorithm import HybridRecommender
from recommendation_system.personalized_services import PersonalizedServices
import os

if __name__ == "__main__":
    # Ensure data directory exists
    if not os.path.exists('data'):
        os.makedirs('data')

    # Create synthetic data if not already present
    if not os.path.exists('data/users.csv'):
        create_synthetic_data()

    # Load data
    try:
        users_df = pd.read_csv('data/users.csv')
        shoes_df = pd.read_csv('data/shoes.csv')
        interactions_df = pd.read_csv('data/interactions.csv')
        
        # Convert timestamp to datetime
        interactions_df['timestamp'] = pd.to_datetime(interactions_df['timestamp'])
        
        print("\nData loaded successfully.")
    except FileNotFoundError as e:
        print(f"Error: {e}. Please run the script once to generate synthetic data.")
        exit()

    # Initialize and train the hybrid recommender
    recommender = HybridRecommender(users_df, shoes_df, interactions_df)
    recommender.train_content_based()
    recommender.train_collaborative_filtering()
    
    # Generate and display recommendations for a sample user (e.g., user_id=1)
    sample_user_id = 1
    
    # Check if the user exists
    if sample_user_id not in users_df['user_id'].unique():
        print(f"User {sample_user_id} does not exist in the dataset.")
    else:
        print(f"\n--- Generating Recommendations for User {sample_user_id} ---")
        recommendations = recommender.get_hybrid_recommendations(sample_user_id)
        
        print("\nTop 5 Hybrid Recommendations:")
        recommended_shoes = shoes_df[shoes_df['shoe_id'].isin(recommendations)]
        print(recommended_shoes[['shoe_id', 'brand', 'model', 'type', 'color']])
        
        # Initialize and demonstrate personalized services
        services = PersonalizedServices(users_df, shoes_df, interactions_df)
        services.get_proactive_care_notifications(sample_user_id)
        services.get_shoe_replacement_suggestions(sample_user_id, recommender)