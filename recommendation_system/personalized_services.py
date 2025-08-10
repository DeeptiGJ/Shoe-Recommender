# recommendation_system/personalized_services.py
from datetime import datetime, timedelta

class PersonalizedServices:
    def __init__(self, users_df, shoes_df, interactions_df):
        self.users = users_df
        self.shoes = shoes_df
        self.interactions = interactions_df

    def get_proactive_care_notifications(self, user_id):
        """
        Logic for Proactive Care Notifications.
        Identifies frequently used shoes that haven't been cared for recently.
        """
        print(f"\n--- Checking for Proactive Care Notifications for user {user_id} ---")
        
        user_cares = self.interactions[(self.interactions['user_id'] == user_id) & 
                                       (self.interactions['interaction_type'] == 'care')].copy()
        
        # Define thresholds
        care_threshold_days = 30
        
        # Find frequently cared-for shoes
        if not user_cares.empty:
            care_counts = user_cares.groupby('shoe_id').size().reset_index(name='care_count')
            frequent_shoes = care_counts[care_counts['care_count'] > 2]['shoe_id'].tolist()
            
            for shoe_id in frequent_shoes:
                last_care_date = user_cares[user_cares['shoe_id'] == shoe_id]['timestamp'].max()
                days_since_care = (datetime.now(last_care_date.tzinfo) - last_care_date).days
                
                if days_since_care > care_threshold_days:
                    shoe_info = self.shoes[self.shoes['shoe_id'] == shoe_id].iloc[0]
                    message = f"Notification for User {user_id}: Your {shoe_info['brand']} {shoe_info['model']} " \
                              f"({shoe_info['material']}) haven't been cared for in {days_since_care} days. " \
                              f"Based on their care requirements, we recommend a clean soon!"
                    print(message)
        else:
            print("No care history found for this user. No notifications generated.")

    def get_shoe_replacement_suggestions(self, user_id, recommender):
        """
        Logic for Shoe Replacement Suggestions.
        Estimates wear and suggests replacements using the recommendation algorithm.
        """
        print(f"\n--- Checking for Shoe Replacement Suggestions for user {user_id} ---")
        
        user_purchases = self.interactions[(self.interactions['user_id'] == user_id) & 
                                         (self.interactions['interaction_type'] == 'purchase')].copy()
        
        if not user_purchases.empty:
            for _, purchase in user_purchases.iterrows():
                shoe_id = purchase['shoe_id']
                purchase_date = purchase['timestamp']
                
                # Use care interactions as a proxy for usage
                usage_count = len(self.interactions[(self.interactions['user_id'] == user_id) & 
                                                    (self.interactions['shoe_id'] == shoe_id) &
                                                    (self.interactions['interaction_type'] == 'care')])
                                                    
                shoe_info = self.shoes[self.shoes['shoe_id'] == shoe_id].iloc[0]
                
                # Heuristic for estimated wear
                estimated_wear = usage_count / (shoe_info['durability_score'] * 10)
                
                # Define a replacement threshold (e.g., 80% wear)
                if estimated_wear >= 0.8:
                    message = f"Notification for User {user_id}: It looks like your {shoe_info['brand']} {shoe_info['model']} " \
                              f"are nearing their end of life. Based on your usage, we suggest a replacement soon!"
                    print(message)
                    
                    # Generate recommendations for a new pair
                    recs = recommender.get_hybrid_recommendations(user_id, top_n=3)
                    rec_shoes = self.shoes[self.shoes['shoe_id'].isin(recs)]
                    print("Here are some replacement suggestions:")
                    print(rec_shoes[['brand', 'model', 'type', 'color']])
        else:
            print("No purchase history found for this user. No replacement suggestions generated.")