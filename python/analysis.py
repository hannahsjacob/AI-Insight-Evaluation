import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/ai_response_evaluation.csv")

print("AI Response Evaluation Data:\n")
print(df)

# Basic analysis
avg_accuracy = df["Accuracy_Score"].mean()
avg_clarity = df["Clarity_Score"].mean()

print("\n--- Analysis Results ---")
print(f"Average Accuracy Score: {avg_accuracy}")
print(f"Average Clarity Score: {avg_clarity}")

# Correlation Analysis
correlation = df["Accuracy_Score"].corr(df["Clarity_Score"])

print("\n--- Correlation Analysis ---")
print(f"Correlation between Accuracy and Clarity: {correlation:.2f}")

if correlation > 0:
    print("Higher clarity tends to come with higher accuracy.")
elif correlation < 0:
    print("Higher clarity does NOT mean higher accuracy.")
else:
    print("No clear relationship between clarity and accuracy.")

# Identify weak responses
weak_responses = df[df["Accuracy_Score"] < 4]

print("\n--- Weak AI Responses (Accuracy < 4) ---")
print(weak_responses[["Accuracy_Score", "Clarity_Score"]])

print(f"\nTotal weak responses: {len(weak_responses)}")

if len(weak_responses) > 0:
    print("Some AI responses have low accuracy and need improvement.")
else:
    print("All AI responses are performing well.")

plt.figure(figsize=(10,4))

# Scatter plot
plt.subplot(1,2,1)
plt.scatter(df["Accuracy_Score"], df["Clarity_Score"])
plt.xlabel("Accuracy Score")
plt.ylabel("Clarity Score")
plt.title("Accuracy vs Clarity")

# Histogram
plt.subplot(1,2,2)
plt.hist(df["Accuracy_Score"])
plt.xlabel("Accuracy Score")
plt.ylabel("Frequency")
plt.title("Accuracy Distribution")

plt.tight_layout()
plt.show()

# Add Summary Statistics
print("\n--- Dataset Statistics ---")
print(df.describe())

weak_responses.to_csv("weak_ai_responses.csv", index=False)
print("\nWeak responses saved to 'weak_ai_responses.csv'")