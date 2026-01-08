import pandas as pd
import matplotlib.pyplot as plt
import re

# Read the report
with open("/home/ubuntu/sentiment_report.md", "r") as f:
    lines = f.readlines()

data = []
for line in lines:
    if "|" in line:
        parts = line.split("|")
        sentiment_part = parts[0].strip()
        # Extract sentiment from "1. Positive" or "Positive/Neutral"
        sentiment = re.search(r"(Positive|Negative|Neutral)", sentiment_part)
        if sentiment:
            data.append(sentiment.group(1))

df = pd.DataFrame(data, columns=["Sentiment"])
counts = df["Sentiment"].value_counts()

# Plotting
plt.figure(figsize=(10, 6))
counts.plot(kind='pie', autopct='%1.1f%%', colors=['#4CAF50', '#F44336', '#FFC107'])
plt.title('Figma Sentiment Distribution (Reddit)')
plt.ylabel('')
plt.savefig('/home/ubuntu/sentiment_distribution.png')

# Summary statistics
summary = f"""
## Sentiment Summary Statistics
- **Total Comments Analyzed:** {len(data)}
- **Positive:** {counts.get('Positive', 0)} ({counts.get('Positive', 0)/len(data)*100:.1f}%)
- **Negative:** {counts.get('Negative', 0)} ({counts.get('Negative', 0)/len(data)*100:.1f}%)
- **Neutral:** {counts.get('Neutral', 0)} ({counts.get('Neutral', 0)/len(data)*100:.1f}%)
"""

with open("/home/ubuntu/sentiment_summary.md", "w") as f:
    f.write(summary)

print("Visualization and summary complete.")
