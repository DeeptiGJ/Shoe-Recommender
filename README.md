# AnalogDots-Recommender

## Project Objective

The primary objective is to design and implement a shoe recommendation system and personalized service logic, supported by a scalable database schema.

## Chosen Recommendation Algorithm

I have implemented a **hybrid recommendation system** that combines both content-based and collaborative filtering techniques.

* **Content-Based Filtering:** This component leverages the attributes of shoes (e.g., brand, type, material) to recommend items similar to what a user has previously interacted with. It is particularly effective for addressing the "cold-start" problem for new users or new shoes, as it doesn't require a large volume of interaction data to provide a relevant starting point. I've used a simple cosine similarity based on a TF-IDF vectorization of shoe attributes.

* **Collaborative Filtering:** This part of the algorithm identifies patterns in user-item interactions to find similarities between users and items. The approach used here is **Item-Based Collaborative Filtering**, which is generally more scalable than user-based filtering. The system finds shoes that are frequently interacted with by the same users and recommends them as "similar." I have implemented this using the `surprise` library, which provides efficient tools for matrix factorization (SVD).

**Rationale:** The hybrid approach is chosen to mitigate the limitations of each individual method. Collaborative filtering can suffer from the cold-start problem, while content-based filtering can be too narrow, recommending only items that are very similar to what a user has already seen. By combining them, the system can provide both relevant and serendipitous recommendations, leading to a more robust and satisfying user experience.

## Personalized Service Logic

I have designed and implemented the logic for two key personalized service features. The implementation is in the `personalized_services.py` file, which uses the simulated data to demonstrate the logic.

1.  **Proactive Care Notifications:**
    * **Logic:** This service monitors a user's recent shoe usage and past care history. It identifies shoes that are frequently worn but haven't received care in a while, based on a predefined threshold. The system then generates a personalized notification to remind the user to care for those specific shoes.
    * **Example:** A user frequently wears their "white leather sneakers" and the system detects no `care` interaction for them in the last 30 days. The logic will trigger a notification: "Looks like your White Leather Sneakers could use a clean! We recommend the 'Leather Care Mode' on your device."

2.  **Shoe Replacement Suggestions:**
    * **Logic:** This feature estimates the "wear and tear" on a user's shoes. It combines a shoe's inherent `durability_score` with the frequency of `care` interactions (a proxy for usage). When a shoe's estimated lifespan is nearing its end, the system suggests potential replacements based on the user's past preferences and the recommendation algorithm.
    * **Example:** A user bought "running shoes" a year ago. The system sees they've been used in the device over 200 times. Given the low `durability_score` of running shoes, the system sends a notification: "Your running shoes have been with you for a year and have seen a lot of action. It might be time for a new pair! Check out these new models."

## Database Schema Design Rationale

The `schema.sql` file contains the PostgreSQL `CREATE TABLE` statements. The design is based on the following principles:

* **Normalization:** The data is separated into distinct tables (`users`, `shoes`, `user_interactions`, `recommendation_logs`) to reduce redundancy and ensure data integrity.
* **Scalability:** The use of `BIGSERIAL` for interaction IDs is suitable for a large number of user events. Foreign keys (`user_id`, `shoe_id`) are indexed by default in most PostgreSQL installations, which is crucial for fast lookups during recommendation generation.
* **Data Integrity:** Foreign key constraints (`FOREIGN KEY REFERENCES ... ON DELETE CASCADE`) enforce relationships between tables. The `CHECK` constraint on `durability_score` and the `ENUM` type for `interaction_type` ensure data consistency and validity.
* **Query Efficiency:** The `user_interactions` table, as the primary source for the recommendation algorithm, is designed for efficient querying. The combination of `user_id`, `shoe_id`, `interaction_type`, and `timestamp` is a good candidate for a compound index in a real-world scenario to optimize queries that filter by these attributes.

## Synthetic Dataset

The `data/` directory contains CSV files that simulate the required data. This was a necessary step since a real-world dataset was not provided.

* `users.csv`: Simple user profiles with `user_id`, `age`, and `gender`.
* `shoes.csv`: A catalog of shoes with attributes like `brand`, `type`, `material`, `care_requirements`, and a `durability_score`.
* `interactions.csv`: The key dataset containing user behavior. It records `view`, `purchase`, `wishlist`, and `care` events, including `care_mode_used` and a timestamp. The `care` events are a proxy for device-based usage, which is a critical feature for the personalized services.

## Instructions to Run

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/AnalogDots_Competency_Assessment.git](https://github.com/your-username/AnalogDots_Competency_Assessment.git)
    cd AnalogDots_Competency_Assessment
    ```

2.  **Set up a virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

3.  **Run the recommendation system:**
    ```bash
    python recommendation_system/main.py
    ```

This will run the full pipeline: loading the synthetic data, training the hybrid model, generating recommendations for a sample user, and demonstrating the personalized service logic. The output will be printed to the console.

***

### **2. `requirements.txt`**

This file lists the necessary Python libraries.

```txt
pandas
numpy
scikit-learn
scipy
scikit-surprise```