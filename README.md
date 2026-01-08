# Figma Reddit Data Collection

## Overview

This dataset contains Reddit entries (posts and top-level comments) mentioning Figma from two subreddits: **r/FigmaDesign** and **r/UI_Design**. The data spans approximately 6 months (July 2025 - January 2026) and includes reviews and discussions of Figma and its products.

## Data Summary

| Metric | Value |
|--------|-------|
| **Total Unique Entries** | 1,766 |
| **Posts** | 829 |
| **Comments (Discussion)** | 937 |
| **Date Range** | July 5, 2025 - January 7, 2026 |
| **Subreddits** | r/FigmaDesign, r/UI_Design |

### By Subreddit

| Subreddit | Entries |
|-----------|---------|
| r/FigmaDesign | 1,311 |
| r/UI_Design | 455 |

### Monthly Distribution

| Month | Entries |
|-------|---------|
| 2025-07 | 78 |
| 2025-08 | 82 |
| 2025-09 | 83 |
| 2025-10 | 274 |
| 2025-11 | 321 |
| 2025-12 | 743 |
| 2026-01 | 185 |

## Files Included

### Primary Data Files

1. **`figma_reddit_final.csv`** - Main dataset in CSV format with all entries
2. **`figma_reddit_final.json`** - Main dataset in JSON format with all entries
3. **`figma_reddit_posts_with_discussions_final.json`** - Posts with their top 10 discussion comments nested

### Data Schema

Each entry contains the following fields:

| Field | Type | Description |
|-------|------|-------------|
| `entry_id` | string | Unique identifier (format: `{subreddit}_post_{id}` or `{subreddit}_comment_{id}`) |
| `type` | string | Either "post" or "comment" |
| `subreddit` | string | Source subreddit (FigmaDesign or UI_Design) |
| `username` | string | Reddit username of the author |
| `date_utc` | string | ISO 8601 formatted timestamp in UTC |
| `title` | string | Post title (empty for comments) |
| `body` | string | Post body or comment text |
| `text_content` | string | Combined title and body for posts, body for comments |
| `permalink` | string | Direct URL to the Reddit entry |
| `score` | integer | Reddit score (upvotes - downvotes) |
| `num_comments` | integer | Number of comments (for posts only) |
| `parent_post_id` | string | ID of parent post (for discussion comments) |
| `is_discussion_comment` | boolean | Whether this is a top-level comment on a post |

## Collection Methodology

### Data Sources

- **Reddit Public JSON API**: Used `https://www.reddit.com/r/{subreddit}/new.json` endpoints
- **Subreddits**: r/FigmaDesign, r/UI_Design

### Collection Process

1. Posts were collected chronologically (newest to oldest) from each subreddit
2. Only posts containing "Figma" (case-insensitive) in title or body were included
3. For each post, up to 10 top-level comments (sorted by score) were collected as "discussion"
4. Data was deduplicated by unique entry ID
5. Entries outside the 12-month window were excluded

### Limitations

- Reddit API rate limiting prevented complete historical coverage for some periods
- r/FigmaDesign data is more concentrated in recent months (Oct 2025 - Jan 2026)
- r/UI_Design data has broader coverage (July 2025 - Jan 2026)
- Some comments may have been deleted or removed after collection

### No Filtering Applied

Per requirements, the following were **NOT** applied:
- Sentiment filtering
- Engagement thresholds
- Keyword filtering beyond "Figma"
- Demographic inference
- Intent inference

## Figma Products Covered

The dataset includes discussions of various Figma products mentioned in posts:
- Figma Design (core design tool)
- Dev Mode
- FigJam
- Figma Slides
- Figma Make
- Figma Sites
- Figma Buzz
- Figma Draw

## Usage Notes

1. **For sentiment analysis**: Use the `text_content` field which combines title and body
2. **For discussion context**: Use `figma_reddit_posts_with_discussions_final.json` which nests comments under their parent posts
3. **For time-series analysis**: Use the `date_utc` field for chronological ordering
4. **For source verification**: Use the `permalink` field to access original Reddit content

## Data Collection Date

Data was collected on **January 7, 2026**.

## Sources

- Reddit r/FigmaDesign: https://www.reddit.com/r/FigmaDesign/
- Reddit r/UI_Design: https://www.reddit.com/r/UI_Design/
- Reddit JSON API Documentation: https://www.reddit.com/dev/api/
