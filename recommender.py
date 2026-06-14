import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
data = pd.read_csv("raw_skills.csv")

# User input
user_skills = input("Enter your skills separated by space: ")

# Combine user profile with dataset
all_text = [user_skills] + data["Skills"].tolist()

# TF-IDF
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(all_text)

# Similarity
similarity_scores = cosine_similarity(
    tfidf_matrix[0:1],
    tfidf_matrix[1:]
)

# Add scores
data["Score"] = similarity_scores[0]

# Sort
recommendations = data.sort_values(
    by="Score",
    ascending=False
)

# Top 3
print("\nTop Recommendations:\n")

for index, row in recommendations.head(3).iterrows():
    print(f"Role: {row['Role']}")
    print(f"Match Score: {row['Score']:.2f}")
    print("-" * 30)