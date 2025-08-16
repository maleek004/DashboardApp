# src/utils/helpers.py

def calculate_change_and_trend(value, avg):
    if avg == 0:
        change = 0
        trend = "neutral"
    else:
        change = ((value - avg) / avg) * 100
        if change > 0:
            trend = "up"
        elif change < 0:
            trend = "down"
        else:
            trend = "neutral"
    return {"value": value, "avg": avg, "change": change, "trend": trend}

def format_metric_value(value, metric_key):
    if isinstance(value, (int, float)):
        if metric_key in ["subscribers", "total_views", "likes_latest", "views_latest", "comments_latest"]:
            if value >= 1000000:
                return f"{value / 1000000:.1f}M"
            elif value >= 1000:
                return f"{value / 1000:.0f}K"
            return f"{value:,}" # Format with comma for thousands
        elif metric_key in ["subscribers_per_video", "views_per_video"]:
            if value >= 1000:
                return f"{value / 1000:.1f}K"
            return f"{value:.0f}"
        else: # For age, videos
            return f"{value:.0f}"
    return str(value) # Return as string for non-numeric values

def get_metric_display_elements(data_dict, metric_key):
    data = data_dict.get(metric_key, {"value": "-", "avg": "-", "change": 0, "trend": "up"})
    value = data["value"]
    avg = data["avg"]
    change = data["change"]
    trend = data["trend"]

    color_class = "text-green-400" if trend == "up" else "text-red-400"
    icon = "▲" if trend == "up" else "▼"
    change_text = f"{abs(change):.1f}%" if isinstance(change, (int, float)) else ""

    return (
        format_metric_value(value, metric_key),
        f"Dataset Avg: {format_metric_value(avg, metric_key)}",
        icon,
        change_text,
        f"font-medium {color_class}",
        f"ml-2 text-lg {color_class}",
        f"ml-1 font-semibold {color_class}"
    )