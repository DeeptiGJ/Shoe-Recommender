# recommendation_system/utils.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def create_synthetic_data(num_users=100, num_shoes=50, num_interactions=2000):
    """
    Creates and saves synthetic datasets for the project.
    """
    print("Generating synthetic data...")

    # Users Data
    users_data = {
        'user_id': range(1, num_users + 1),
        'username': [f'user_{i}' for i in range(1, num_users + 1)],
        'email': [f'user_{i}@example.com' for i in range(1, num_users + 1)],
        'age': np.random.randint(18, 65, num_users),
        'gender': np.random.choice(['Male', 'Female'], num_users),
        'typical_shoe_usage': np.random.choice(['casual', 'sports', 'formal'], num_users)
    }
    users_df = pd.DataFrame(users_data)
    users_df.to_csv('data/users.csv', index=False)

    # Shoes Data
    brands = ['Nike', 'Adidas', 'Puma', 'New Balance', 'Vans', 'Converse']
    types = ['running', 'sneakers', 'formal', 'sandals', 'boots']
    materials = ['leather', 'suede', 'canvas', 'synthetic', 'rubber']
    care_requirements = ['daily wipe', 'bi-weekly deep clean', 'monthly polish']
    
    shoes_data = {
        'shoe_id': range(1, num_shoes + 1),
        'brand': np.random.choice(brands, num_shoes),
        'model': [f'model_{i}' for i in range(1, num_shoes + 1)],
        'type': np.random.choice(types, num_shoes),
        'material': np.random.choice(materials, num_shoes),
        'color': np.random.choice(['white', 'black', 'red', 'blue', 'green'], num_shoes),
        'size_eu': np.random.randint(35, 48, num_shoes),
        'care_requirements': np.random.choice(care_requirements, num_shoes),
        'durability_score': np.random.randint(1, 11, num_shoes)
    }
    shoes_df = pd.DataFrame(shoes_data)
    shoes_df.to_csv('data/shoes.csv', index=False)

    # Interactions Data
    interactions = []
    interaction_types = ['view', 'purchase', 'wishlist', 'care']
    care_modes = ['quick_clean', 'deep_sanitize', 'deodorize']
    
    start_date = datetime.now() - timedelta(days=365)
    
    for i in range(num_interactions):
        user_id = np.random.randint(1, num_users + 1)
        shoe_id = np.random.randint(1, num_shoes + 1)
        interaction_type = np.random.choice(interaction_types, p=[0.5, 0.2, 0.1, 0.2])
        timestamp = start_date + timedelta(days=np.random.randint(0, 365), seconds=np.random.randint(0, 86400))
        
        care_mode = None
        if interaction_type == 'care':
            care_mode = np.random.choice(care_modes)
            
        interactions.append([i+1, user_id, shoe_id, interaction_type, timestamp, care_mode])
        
    interactions_df = pd.DataFrame(interactions, columns=['interaction_id', 'user_id', 'shoe_id', 'interaction_type', 'timestamp', 'care_mode_used'])
    interactions_df.to_csv('data/interactions.csv', index=False)

    print("Synthetic data generation complete.")