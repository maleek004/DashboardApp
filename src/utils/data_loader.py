# src/utils/data_loader.py
import pandas as pd
from datetime import datetime

# Define empty DataFrames with the expected schema
channels_df = pd.DataFrame(columns=[
    "snapshot_date", "channel_id", "channel_name", "channel_description", "thumbnail_url", "main_image_url",
    "age_months", "latest_videos", "latest_subscribers", "latest_views", "latest_likes",
    "videos_prev_day", "subscribers_prev_day", "views_prev_day", "likes_prev_day",
    "videos_7days", "subscribers_7days", "views_7days", "likes_7days",
    "videos_30days", "subscribers_30days", "views_30days", "likes_30days",
    "delta_videos_yesterday", "delta_subscribers_yesterday", "delta_views_yesterday", "delta_likes_yesterday",
    "delta_videos_7days", "delta_subscribers_7days", "delta_views_7days", "delta_likes_7days",
    "delta_videos_30days", "delta_subscribers_30days", "delta_views_30days", "delta_likes_30days",
    "growth_rate_subscribers_yesterday", "growth_rate_views_yesterday", "growth_rate_likes_yesterday", "growth_rate_videos_yesterday",
    "growth_rate_subscribers_7days", "growth_rate_views_7days", "growth_rate_likes_7days", "growth_rate_videos_7days",
    "growth_rate_subscribers_30days", "growth_rate_views_30days", "growth_rate_likes_30days", "growth_rate_videos_30days",
    "age_category"
])

videos_df = pd.DataFrame(columns=[
    "LatestSnapshot", "Video ID", "Channel ID", "Release Date", "Scheduled Start Time", "Title",
    "Duration(mins)", "Thumbnail", "URL", "views_latest", "likes_latest", "comments_latest",
    "viewsPrevDay", "likesPrevDay", "commentsPrevDay", "views7Days", "likes7Days", "comments7Days",
    "views30Days", "likes30Days", "comments30Days", "delta_views_prevDay", "delta_likes_prevDay",
    "delta_comments_prevDay", "delta_views_7Days", "delta_likes_7Days", "delta_comments_7Days",
    "delta_views_30Days", "delta_likes_30Days", "delta_comments_30Days", "growth_rate_views_prevDay",
    "growth_rate_likes_prevDay", "growth_rate_comments_prevDay", "growth_rate_views_7Days",
    "growth_rate_likes_7Days", "growth_rate_comments_7Days", "growth_rate_views_30Days",
    "growth_rate_likes_30Days", "growth_rate_comments_30Days"
])

try:
    channels_df = pd.read_excel("data/channels.xlsx")
    channels_df['snapshot_date'] = pd.to_datetime(channels_df['snapshot_date'])
    if 'main_image_url' not in channels_df.columns and 'thumbnail_url' in channels_df.columns:
        channels_df['main_image_url'] = channels_df['thumbnail_url']
    elif 'main_image_url' not in channels_df.columns:
        channels_df['main_image_url'] = "https://placehold.co/200x200/CCCCCC/000000?text=No+Image"
except FileNotFoundError:
    print("Error: channels.xlsx not found. Using empty DataFrame for channels.")
    if channels_df.empty:
        print("Populating channels_df with minimal dummy data for display purposes due to missing file.")
        channels_df = pd.DataFrame([{
            "snapshot_date": datetime(2025, 7, 20), "channel_id": "default-channel", "channel_name": "Default Channel",
            "channel_description": "Default description", "thumbnail_url": "https://placehold.co/100x100/CCCCCC/000000?text=Default",
            "main_image_url": "https://placehold.co/200x200/CCCCCC/000000?text=Default", "age_months": 0,
            "latest_videos": 0, "latest_subscribers": 0, "latest_views": 0, "latest_likes": 0,
            "videos_prev_day": 0, "subscribers_prev_day": 0, "views_prev_day": 0, "likes_prev_day": 0,
            "videos_7days": 0, "subscribers_7days": 0, "views_7days": 0, "likes_7days": 0,
            "videos_30days": 0, "subscribers_30days": 0, "views_30days": 0, "likes_30days": 0,
            "delta_videos_yesterday": 0, "delta_subscribers_yesterday": 0, "delta_views_yesterday": 0, "delta_likes_yesterday": 0,
            "delta_videos_7days": 0, "delta_subscribers_7days": 0, "delta_views_7days": 0, "delta_likes_7days": 0,
            "delta_videos_30days": 0, "delta_subscribers_30days": 0, "delta_views_30days": 0, "delta_likes_30days": 0,
            "growth_rate_subscribers_yesterday": 0, "growth_rate_views_yesterday": 0, "growth_rate_likes_yesterday": 0, "growth_rate_videos_yesterday": 0,
            "growth_rate_subscribers_7days": 0, "growth_rate_views_7days": 0, "growth_rate_likes_7days": 0, "growth_rate_videos_7days": 0,
            "growth_rate_subscribers_30days": 0, "growth_rate_views_30days": 0, "growth_rate_likes_30days": 0, "growth_rate_videos_30days": 0,
            "age_category": "N/A"
        }])

try:
    videos_df = pd.read_excel("data/videos.xlsx")
    if 'LastestSnapshot' in videos_df.columns:
        videos_df.rename(columns={'LastestSnapshot': 'LatestSnapshot'}, inplace=True)
    if 'Release Date' in videos_df.columns:
        videos_df['Release Date'] = pd.to_datetime(videos_df['Release Date'])
    else:
        print("Warning: 'Release Date' column not found in videos.xlsx. Assigning NaT.")
        videos_df['Release Date'] = pd.NaT
    if 'LatestSnapshot' in videos_df.columns:
        videos_df['LatestSnapshot'] = pd.to_datetime(videos_df['LatestSnapshot'])
    else:
        print("Warning: 'LatestSnapshot' column not found in videos.xlsx. Assigning NaT.")
        videos_df['LatestSnapshot'] = pd.NaT
except FileNotFoundError:
    print("Error: videos.xlsx not found. Using empty DataFrame for videos.")
    if videos_df.empty and not channels_df.empty:
        print("Populating videos_df with minimal dummy data for display purposes due to missing file.")
        videos_df = pd.DataFrame([{
            "LatestSnapshot": datetime(2025, 7, 20), "Video ID": "default-vid", "Channel ID": channels_df['channel_id'].iloc[0],
            "Release Date": datetime(2025, 1, 1), "Scheduled Start Time": "12:00", "Title": "Default Video",
            "Duration(mins)": 0, "Thumbnail": "https://placehold.co/100x60/CCCCCC/000000?text=Default", "URL": "#",
            "views_latest": 0, "likes_latest": 0, "comments_latest": 0,
            "viewsPrevDay": 0, "likesPrevDay": 0, "commentsPrevDay": 0, "views7Days": 0, "likes7Days": 0, "comments7Days": 0,
            "views30Days": 0, "likes30Days": 0, "comments30Days": 0, "delta_views_prevDay": 0, "delta_likes_prevDay": 0,
            "delta_comments_prevDay": 0, "delta_views_7Days": 0, "delta_likes_7Days": 0, "delta_comments_7Days": 0,
            "delta_views_30Days": 0, "delta_likes_30Days": 0, "delta_comments_30Days": 0, "growth_rate_views_prevDay": 0,
            "growth_rate_likes_prevDay": 0, "growth_rate_comments_prevDay": 0, "growth_rate_views_7Days": 0,
            "growth_rate_likes_7Days": 0, "growth_rate_comments_7Days": 0, "growth_rate_views_30Days": 0,
            "growth_rate_likes_30Days": 0, "growth_rate_comments_30Days": 0
        }])

# Define categories for channel age for filtering (derived from channels_df)
age_categories = sorted(channels_df['age_category'].unique().tolist()) if not channels_df.empty else []