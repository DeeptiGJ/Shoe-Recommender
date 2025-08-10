-- schema.sql

-- Drop tables if they exist to allow for clean re-creation
DROP TABLE IF EXISTS recommendation_logs;
DROP TABLE IF EXISTS user_interactions;
DROP TABLE IF EXISTS shoes;
DROP TABLE IF EXISTS users;

-- Users Table: Stores basic user information.
CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    age INT,
    gender VARCHAR(50),
    typical_shoe_usage TEXT
);

-- Shoe Catalog Table: Detailed attributes of all shoes.
CREATE TABLE shoes (
    shoe_id SERIAL PRIMARY KEY,
    brand VARCHAR(255) NOT NULL,
    model VARCHAR(255) NOT NULL,
    type VARCHAR(100) NOT NULL,
    material VARCHAR(255),
    color VARCHAR(100),
    size_eu INT,
    care_requirements TEXT,
    durability_score INT CHECK (durability_score >= 1 AND durability_score <= 10)
);

-- User Interactions/History Table: Records of user actions and device-based care history.
CREATE TYPE interaction_type_enum AS ENUM ('view', 'purchase', 'wishlist', 'care');

CREATE TABLE user_interactions (
    interaction_id BIGSERIAL PRIMARY KEY,
    user_id INT NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    shoe_id INT NOT NULL REFERENCES shoes(shoe_id) ON DELETE CASCADE,
    interaction_type interaction_type_enum NOT NULL,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    care_mode_used VARCHAR(100),
    CONSTRAINT unique_interaction UNIQUE (user_id, shoe_id, interaction_type, timestamp)
);

-- Recommendation Results/Logs Table: Stores generated recommendations. Optional but useful for A/B testing.
CREATE TABLE recommendation_logs (
    log_id BIGSERIAL PRIMARY KEY,
    user_id INT NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    recommended_shoe_id INT NOT NULL REFERENCES shoes(shoe_id) ON DELETE CASCADE,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    algorithm_used VARCHAR(100),
    recommendation_score FLOAT
);