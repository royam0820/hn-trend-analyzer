#!/usr/bin/env python3
"""
HackerNews Trend Analyzer
Analyzes top stories from the last 24h, categorizes them, and exports to CSV.
"""

import requests
import csv
import json
from datetime import datetime, timedelta
from collections import Counter
import re

# HackerNews API endpoints
HN_API = "https://hacker-news.firebaseio.com/v0"
TOP_STORIES_URL = f"{HN_API}/topstories.json"
ITEM_URL = f"{HN_API}/item"

def fetch_top_stories(limit=100):
    """Fetch top story IDs from HackerNews."""
    try:
        response = requests.get(TOP_STORIES_URL, timeout=10)
        response.raise_for_status()
        return response.json()[:limit]
    except Exception as e:
        print(f"Error fetching top stories: {e}")
        return []

def fetch_story(story_id):
    """Fetch a single story details."""
    try:
        response = requests.get(f"{ITEM_URL}/{story_id}.json", timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching story {story_id}: {e}")
        return None

def categorize_story(title, text=""):
    """Categorize story into AI, Dev, Business, or Other."""
    content = (title + " " + text).lower()
    
    ai_keywords = ["ai", "llm", "gpt", "machine learning", "neural", "deepseek", "claude", "openai", "algorithm"]
    dev_keywords = ["github", "code", "programming", "rust", "python", "javascript", "react", "framework", "api", "docker"]
    business_keywords = ["startup", "fundraising", "ipo", "business", "company", "market", "revenue", "series", "funded"]
    
    ai_score = sum(1 for kw in ai_keywords if kw in content)
    dev_score = sum(1 for kw in dev_keywords if kw in content)
    business_score = sum(1 for kw in business_keywords if kw in content)
    
    scores = {"AI": ai_score, "Dev": dev_score, "Business": business_score}
    return max(scores, key=scores.get) if max(scores.values()) > 0 else "Other"

def get_stories_last_24h(limit=30):
    """Get stories from the last 24 hours."""
    now = datetime.now().timestamp()
    cutoff = now - (24 * 3600)
    
    print(f"Fetching top {limit} stories...")
    story_ids = fetch_top_stories(limit)
    
    stories = []
    for story_id in story_ids:
        story = fetch_story(story_id)
        if story and story.get("time", 0) > cutoff and story.get("type") == "story":
            stories.append(story)
            if len(stories) >= 10:  # Get top 10
                break
    
    return stories

def analyze_trends(stories):
    """Analyze trends from stories."""
    if not stories:
        print("No stories found.")
        return {}
    
    categories = [categorize_story(s.get("title", ""), s.get("text", "")) for s in stories]
    scores = [s.get("score", 0) for s in stories]
    
    category_counter = Counter(categories)
    dominant_category = category_counter.most_common(1)[0][0] if category_counter else "Other"
    avg_score = sum(scores) / len(scores) if scores else 0
    
    return {
        "total_stories": len(stories),
        "avg_score": round(avg_score, 2),
        "dominant_category": dominant_category,
        "category_breakdown": dict(category_counter),
        "stories": stories,
        "categories": categories
    }

def export_to_csv(trends, filename="hn_trends.csv"):
    """Export stories to CSV."""
    if not trends.get("stories"):
        print("No stories to export.")
        return
    
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Rank", "Title", "Score", "Category", "URL", "Posted"])
        
        for idx, (story, category) in enumerate(zip(trends["stories"], trends["categories"]), 1):
            writer.writerow([
                idx,
                story.get("title", ""),
                story.get("score", 0),
                category,
                story.get("url", ""),
                datetime.fromtimestamp(story.get("time", 0)).isoformat()
            ])
    
    print(f"✅ Exported to {filename}")

def print_summary(trends):
    """Print analysis summary."""
    print("\n" + "="*60)
    print("HackerNews Trends (Last 24h)")
    print("="*60)
    print(f"Stories analyzed: {trends['total_stories']}")
    print(f"Average score: {trends['avg_score']}")
    print(f"Dominant category: {trends['dominant_category']}")
    print(f"Category breakdown: {trends['category_breakdown']}")
    print("="*60)

def main():
    """Main execution."""
    stories = get_stories_last_24h(limit=30)
    trends = analyze_trends(stories)
    
    if trends:
        print_summary(trends)
        export_to_csv(trends)
    else:
        print("No data to analyze.")

if __name__ == "__main__":
    main()
