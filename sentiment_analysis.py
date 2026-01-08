"""
Sentiment Analysis for Figma Reddit Posts

This script performs sentiment analysis on Reddit posts and comments
from the figma_reddit_posts_with_discussions_final.json file.
"""

import json
from pathlib import Path
from textblob import TextBlob
from datetime import datetime
import pandas as pd


def load_data(filepath: str) -> list:
    """Load JSON data from file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def analyze_sentiment(text: str) -> dict:
    """
    Analyze sentiment of text using TextBlob.
    
    Returns:
        dict with polarity (-1 to 1), subjectivity (0 to 1), and label
    """
    if not text or text.strip() == "":
        return {"polarity": 0, "subjectivity": 0, "label": "Neutral"}
    
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    
    # Classify sentiment based on polarity thresholds
    if polarity > 0.1:
        label = "Positive"
    elif polarity < -0.1:
        label = "Negative"
    else:
        label = "Neutral"
    
    return {
        "polarity": polarity,
        "subjectivity": subjectivity,
        "label": label
    }


def process_posts(data: list) -> list:
    """
    Process all posts and their discussions.
    
    Returns:
        List of sentiment analysis results for all entries
    """
    results = []
    
    for post in data:
        # Analyze the main post
        text_content = post.get("text_content", "")
        sentiment = analyze_sentiment(text_content)
        
        results.append({
            "entry_id": post.get("entry_id", ""),
            "type": post.get("type", ""),
            "subreddit": post.get("subreddit", ""),
            "username": post.get("username", ""),
            "date_utc": post.get("date_utc", ""),
            "title": post.get("title", ""),
            "text_preview": text_content[:100] + "..." if len(text_content) > 100 else text_content,
            "polarity": sentiment["polarity"],
            "subjectivity": sentiment["subjectivity"],
            "sentiment": sentiment["label"],
            "score": post.get("score", 0),
            "num_comments": post.get("num_comments", 0),
            "permalink": post.get("permalink", "")
        })
        
        # Analyze discussion comments
        for comment in post.get("discussion", []):
            comment_text = comment.get("text_content", "")
            comment_sentiment = analyze_sentiment(comment_text)
            
            results.append({
                "entry_id": comment.get("entry_id", ""),
                "type": comment.get("type", ""),
                "subreddit": comment.get("subreddit", ""),
                "username": comment.get("username", ""),
                "date_utc": comment.get("date_utc", ""),
                "title": comment.get("title", ""),
                "text_preview": comment_text[:100] + "..." if len(comment_text) > 100 else comment_text,
                "polarity": comment_sentiment["polarity"],
                "subjectivity": comment_sentiment["subjectivity"],
                "sentiment": comment_sentiment["label"],
                "score": comment.get("score", 0),
                "num_comments": 0,
                "permalink": comment.get("permalink", "")
            })
    
    return results


def generate_report(results: list, output_dir: str) -> None:
    """Generate sentiment analysis report as markdown."""
    df = pd.DataFrame(results)
    
    # Overall statistics
    total_entries = len(df)
    sentiment_counts = df["sentiment"].value_counts()
    avg_polarity = df["polarity"].mean()
    avg_subjectivity = df["subjectivity"].mean()
    
    # Separate posts and comments
    posts_df = df[df["type"] == "post"]
    comments_df = df[df["type"] == "comment"]
    
    # Generate markdown report
    report = f"""# Figma Reddit Sentiment Analysis Report

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Overview

| Metric | Value |
|--------|-------|
| Total Entries Analyzed | {total_entries} |
| Posts | {len(posts_df)} |
| Comments | {len(comments_df)} |
| Average Polarity | {avg_polarity:.3f} |
| Average Subjectivity | {avg_subjectivity:.3f} |

## Sentiment Distribution

| Sentiment | Count | Percentage |
|-----------|-------|------------|
| Positive | {sentiment_counts.get('Positive', 0)} | {sentiment_counts.get('Positive', 0)/total_entries*100:.1f}% |
| Neutral | {sentiment_counts.get('Neutral', 0)} | {sentiment_counts.get('Neutral', 0)/total_entries*100:.1f}% |
| Negative | {sentiment_counts.get('Negative', 0)} | {sentiment_counts.get('Negative', 0)/total_entries*100:.1f}% |

## Posts Sentiment Breakdown

| Sentiment | Count | Percentage |
|-----------|-------|------------|
| Positive | {posts_df[posts_df['sentiment']=='Positive'].shape[0]} | {posts_df[posts_df['sentiment']=='Positive'].shape[0]/len(posts_df)*100:.1f}% |
| Neutral | {posts_df[posts_df['sentiment']=='Neutral'].shape[0]} | {posts_df[posts_df['sentiment']=='Neutral'].shape[0]/len(posts_df)*100:.1f}% |
| Negative | {posts_df[posts_df['sentiment']=='Negative'].shape[0]} | {posts_df[posts_df['sentiment']=='Negative'].shape[0]/len(posts_df)*100:.1f}% |

## Comments Sentiment Breakdown

| Sentiment | Count | Percentage |
|-----------|-------|------------|
| Positive | {comments_df[comments_df['sentiment']=='Positive'].shape[0]} | {comments_df[comments_df['sentiment']=='Positive'].shape[0]/len(comments_df)*100:.1f}% |
| Neutral | {comments_df[comments_df['sentiment']=='Neutral'].shape[0]} | {comments_df[comments_df['sentiment']=='Neutral'].shape[0]/len(comments_df)*100:.1f}% |
| Negative | {comments_df[comments_df['sentiment']=='Negative'].shape[0]} | {comments_df[comments_df['sentiment']=='Negative'].shape[0]/len(comments_df)*100:.1f}% |

## Top 10 Most Positive Posts

| Sentiment | Title | Score | Polarity |
|-----------|-------|-------|----------|
"""
    
    # Add most positive posts
    top_positive = posts_df.nlargest(10, "polarity")
    for _, row in top_positive.iterrows():
        title_short = row["title"][:50] + "..." if len(row["title"]) > 50 else row["title"]
        report += f"| {row['sentiment']} | {title_short} | {row['score']} | {row['polarity']:.3f} |\n"
    
    report += """
## Top 10 Most Negative Posts

| Sentiment | Title | Score | Polarity |
|-----------|-------|-------|----------|
"""
    
    # Add most negative posts
    top_negative = posts_df.nsmallest(10, "polarity")
    for _, row in top_negative.iterrows():
        title_short = row["title"][:50] + "..." if len(row["title"]) > 50 else row["title"]
        report += f"| {row['sentiment']} | {title_short} | {row['score']} | {row['polarity']:.3f} |\n"
    
    report += """
## High Engagement Posts Analysis

Top 10 posts by score with sentiment:

| Sentiment | Title | Score | Comments | Polarity |
|-----------|-------|-------|----------|----------|
"""
    
    # Add high engagement posts
    top_engagement = posts_df.nlargest(10, "score")
    for _, row in top_engagement.iterrows():
        title_short = row["title"][:40] + "..." if len(row["title"]) > 40 else row["title"]
        report += f"| {row['sentiment']} | {title_short} | {row['score']} | {row['num_comments']} | {row['polarity']:.3f} |\n"
    
    # Add subreddit breakdown
    report += """
## Subreddit Breakdown

| Subreddit | Entries | Avg Polarity | Positive | Neutral | Negative |
|-----------|---------|--------------|----------|---------|----------|
"""
    
    for subreddit in df["subreddit"].unique():
        sub_df = df[df["subreddit"] == subreddit]
        pos_count = sub_df[sub_df["sentiment"] == "Positive"].shape[0]
        neu_count = sub_df[sub_df["sentiment"] == "Neutral"].shape[0]
        neg_count = sub_df[sub_df["sentiment"] == "Negative"].shape[0]
        avg_pol = sub_df["polarity"].mean()
        report += f"| {subreddit} | {len(sub_df)} | {avg_pol:.3f} | {pos_count} | {neu_count} | {neg_count} |\n"
    
    # Save report
    report_path = Path(output_dir) / "sentiment_report.md"
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"Report saved to: {report_path}")


def save_results_csv(results: list, output_dir: str) -> None:
    """Save detailed results to CSV."""
    df = pd.DataFrame(results)
    csv_path = Path(output_dir) / "sentiment_results.csv"
    df.to_csv(csv_path, index=False)
    print(f"CSV results saved to: {csv_path}")


def main():
    """Main execution function."""
    # Configuration
    script_dir = Path(__file__).parent
    input_file = script_dir / "figma_reddit_posts_with_discussions_final.json"
    output_dir = script_dir
    
    print("=" * 60)
    print("Figma Reddit Sentiment Analysis")
    print("=" * 60)
    
    # Load data
    print(f"\nLoading data from: {input_file}")
    data = load_data(input_file)
    print(f"Loaded {len(data)} posts")
    
    # Process sentiment
    print("\nAnalyzing sentiment...")
    results = process_posts(data)
    print(f"Analyzed {len(results)} entries (posts + comments)")
    
    # Generate outputs
    print("\nGenerating report...")
    generate_report(results, output_dir)
    
    print("\nSaving CSV results...")
    save_results_csv(results, output_dir)
    
    # Print summary
    df = pd.DataFrame(results)
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total entries: {len(df)}")
    print(f"  - Posts: {len(df[df['type'] == 'post'])}")
    print(f"  - Comments: {len(df[df['type'] == 'comment'])}")
    print(f"\nSentiment Distribution:")
    for sentiment, count in df["sentiment"].value_counts().items():
        pct = count / len(df) * 100
        print(f"  - {sentiment}: {count} ({pct:.1f}%)")
    print(f"\nAverage Polarity: {df['polarity'].mean():.3f}")
    print(f"Average Subjectivity: {df['subjectivity'].mean():.3f}")
    print("=" * 60)


if __name__ == "__main__":
    main()
