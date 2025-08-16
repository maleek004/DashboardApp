# src/callbacks/overview_callbacks.py
import dash
from dash import Input, Output, State, callback_context, html, no_update
import pandas as pd
from src.utils.helpers import get_metric_display_elements, calculate_change_and_trend

def register_overview_callbacks(app, channels_df, videos_df):
    """
    Registers all callbacks specific to the Overview tab.
    """

    @app.callback(
        Output("channel-list-container", "children"),
        Input("channel-search-input", "value"),
        Input("active-main-tab", "data") # Trigger when tab changes to Overview
    )
    def update_channel_list(search_term, active_tab):
        if active_tab != 'overview':
            return no_update # Only run for Overview tab

        if channels_df.empty:
            return [html.P("No channel data available.", className="text-gray-400 text-center mt-4")]

        filtered_channels_df = channels_df.copy()
        if search_term:
            filtered_channels_df = filtered_channels_df[filtered_channels_df['channel_name'].str.lower().str.contains(search_term.lower())]

        channel_items = []
        for index, channel in filtered_channels_df.iterrows():
            channel_items.append(
                html.Div(
                    id={'type': 'channel-item', 'index': channel['channel_id']},
                    className="flex items-center space-x-3 p-3 rounded-xl cursor-pointer hover:bg-gray-700 transition-colors duration-200 channel-item-class",
                    children=[
                        html.Img(src=channel["thumbnail_url"], className="w-14 h-14 rounded-full object-cover border-2 border-gray-600"),
                        html.P(channel["channel_name"], className="text-gray-100 font-medium text-base"),
                    ]
                )
            )
        return channel_items

    @app.callback(
        Output('selected-channel-id', 'data', allow_duplicate=True),
        Input({'type': 'channel-item', 'index': dash.ALL}, 'n_clicks'),
        State('selected-channel-id', 'data'),
        State("active-main-tab", "data"),
        prevent_initial_call=True
    )
    def select_channel_from_list(n_clicks, current_selected_channel_id, active_tab):
        if active_tab != 'overview':
            return no_update

        ctx = callback_context
        if not ctx.triggered:
            return current_selected_channel_id
        
        button_id = ctx.triggered[0]['prop_id'].split('.')[0]
        try:
            clicked_channel_id = eval(button_id)['index']
            return clicked_channel_id
        except Exception as e:
            print(f"Error parsing clicked channel ID: {e}")
            return current_selected_channel_id

    @app.callback(
        Output("main-channel-thumbnail", "src"),
        Output("main-channel-name", "children"),
        Output("channel-age-value", "children"),
        Output("channel-age-avg-text", "children"),
        Output("channel-age-change-icon", "children"),
        Output("channel-age-change-value", "children"),
        Output("channel-age-avg-text", "className"),
        Output("channel-age-change-icon", "className"),
        Output("channel-age-change-value", "className"),
        Output("num-videos-value", "children"),
        Output("num-videos-avg-text", "children"),
        Output("num-videos-change-icon", "children"),
        Output("num-videos-change-value", "children"),
        Output("num-videos-avg-text", "className"),
        Output("num-videos-change-icon", "className"),
        Output("num-videos-change-value", "className"),
        Output("num-subscribers-value", "children"),
        Output("num-subscribers-avg-text", "children"),
        Output("num-subscribers-change-icon", "children"),
        Output("num-subscribers-change-value", "children"),
        Output("num-subscribers-avg-text", "className"),
        Output("num-subscribers-change-icon", "className"),
        Output("num-subscribers-change-value", "className"),
        Output("subs-per-video-value", "children"),
        Output("subs-per-video-avg-text", "children"),
        Output("subs-per-video-change-icon", "children"),
        Output("subs-per-video-change-value", "children"),
        Output("subs-per-video-avg-text", "className"),
        Output("subs-per-video-change-icon", "className"),
        Output("subs-per-video-change-value", "className"),
        Output("total-views-value", "children"),
        Output("total-views-avg-text", "children"),
        Output("total-views-change-icon", "children"),
        Output("total-views-change-value", "children"),
        Output("total-views-avg-text", "className"),
        Output("total-views-change-icon", "className"),
        Output("total-views-change-value", "className"),
        Output("views-per-video-value", "children"),
        Output("views-per-video-avg-text", "children"),
        Output("views-per-video-change-icon", "children"),
        Output("views-per-video-change-value", "children"),
        Output("views-per-video-avg-text", "className"),
        Output("views-per-video-change-icon", "className"),
        Output("views-per-video-change-value", "className"),
        Output("video-table-body", "children"),
        Output({'type': 'channel-item', 'index': dash.ALL}, 'className'),
        Input("selected-channel-id", "data"),
        State({'type': 'channel-item', 'index': dash.ALL}, 'id'),
        State("active-main-tab", "data"),
    )
    def display_channel_details(selected_channel_id, all_channel_ids, active_tab):
        if active_tab != 'overview':
            return (no_update, ) * 44 # Return no_update for all 44 outputs

        if channels_df.empty:
            empty_metrics = ["-", "Dataset Avg: -", "", "", "", "", ""]
            return (
                "https://placehold.co/200x200/CCCCCC/000000?text=No+Data", "No Channel Selected",
                *empty_metrics, *empty_metrics, *empty_metrics, *empty_metrics, *empty_metrics, *empty_metrics,
                [], []
            )

        if not selected_channel_id:
            selected_channel_id = channels_df['channel_id'].iloc[0]

        selected_channel_row = channels_df[channels_df['channel_id'] == selected_channel_id].iloc[0]

        main_thumbnail = selected_channel_row["main_image_url"]
        main_name = selected_channel_row["channel_name"]

        avg_age = channels_df['age_months'].mean()
        avg_videos = channels_df['latest_videos'].mean()
        avg_subscribers = channels_df['latest_subscribers'].mean()
        avg_total_views = channels_df['latest_views'].mean()
        
        subs_per_video = selected_channel_row['latest_subscribers'] / selected_channel_row['latest_videos'] if selected_channel_row['latest_videos'] > 0 else 0
        views_per_video = selected_channel_row['latest_views'] / selected_channel_row['latest_videos'] if selected_channel_row['latest_videos'] > 0 else 0
        
        avg_subs_per_video = (channels_df['latest_subscribers'] / channels_df['latest_videos']).replace([float('inf'), -float('inf')], 0).mean()
        avg_views_per_video = (channels_df['latest_views'] / channels_df['latest_videos']).replace([float('inf'), -float('inf')], 0).mean()

        metrics = {
            "age": calculate_change_and_trend(selected_channel_row['age_months'], avg_age),
            "videos": calculate_change_and_trend(selected_channel_row['latest_videos'], avg_videos),
            "subscribers": calculate_change_and_trend(selected_channel_row['latest_subscribers'], avg_subscribers),
        }

        engagement_metrics = {
            "subscribers_per_video": calculate_change_and_trend(subs_per_video, avg_subs_per_video),
            "total_views": calculate_change_and_trend(selected_channel_row['latest_views'], avg_total_views),
            "views_per_video": calculate_change_and_trend(views_per_video, avg_views_per_video),
        }

        age_val, age_avg, age_icon, age_change_text, age_avg_class, age_icon_class, age_val_class = get_metric_display_elements(metrics, "age")
        videos_val, videos_avg, videos_icon, videos_change_text, videos_avg_class, videos_icon_class, videos_val_class = get_metric_display_elements(metrics, "videos")
        subscribers_val, subscribers_avg, subscribers_icon, subscribers_change_text, subscribers_avg_class, subscribers_icon_class, subscribers_val_class = get_metric_display_elements(metrics, "subscribers")

        subs_per_video_val, subs_per_video_avg, subs_per_video_icon, subs_per_video_change_text, subs_per_video_avg_class, subs_per_video_icon_class, subs_per_video_val_class = get_metric_display_elements(engagement_metrics, "subscribers_per_video")
        total_views_val, total_views_avg, total_views_icon, total_views_change_text, total_views_avg_class, total_views_icon_class, total_views_val_class = get_metric_display_elements(engagement_metrics, "total_views")
        views_per_video_val, views_per_video_avg, views_per_video_icon, views_per_video_change_text, views_per_video_avg_class, views_per_video_icon_class, views_per_video_val_class = get_metric_display_elements(engagement_metrics, "views_per_video")
        
        current_videos = videos_df[videos_df['Channel ID'] == selected_channel_id].to_dict('records')
        video_rows = []
        for video in current_videos:
            video_rows.append(
                html.Tr(className="border-b border-gray-700 last:border-b-0 hover:bg-gray-600 transition-colors duration-150", children=[
                    html.Td(html.Img(src=video["Thumbnail"], className="w-24 h-14 object-cover rounded-md p-1"), className="py-3 px-4"),
                    html.Td(video["Release Date"].strftime('%Y-%m-%d') if pd.notna(video["Release Date"]) else "N/A", className="py-3 px-4 text-sm text-gray-300"),
                    html.Td(video["Title"], className="py-3 px-4 text-base text-white font-medium video-title-cell"),
                    html.Td(f"{video['Duration(mins)']:.2f} mins", className="py-3 px-4 text-sm text-gray-300"),
                    html.Td(f"{video['views_latest']:,}", className="py-3 px-4 text-sm text-gray-300"),
                    html.Td(f"{video['comments_latest']:,}", className="py-3 px-4 text-sm text-gray-300"),
                    html.Td(f"{video['likes_latest']:,}", className="py-3 px-4 text-sm text-gray-300"),
                ])
            )

        sidebar_class_names = []
        for channel in channels_df.to_dict('records'):
            default_class = "flex items-center space-x-3 p-3 rounded-xl cursor-pointer hover:bg-gray-700 transition-colors duration-200 channel-item-class"
            if channel['channel_id'] == selected_channel_id:
                sidebar_class_names.append(f"{default_class} bg-blue-700 border border-blue-500 shadow-lg")
            else:
                sidebar_class_names.append(default_class)

        return (
            main_thumbnail,
            main_name,
            age_val, age_avg, age_icon, age_change_text, age_avg_class, age_icon_class, age_val_class,
            videos_val, videos_avg, videos_icon, videos_change_text, videos_avg_class, videos_icon_class, videos_val_class,
            subscribers_val, subscribers_avg, subscribers_icon, subscribers_change_text, subscribers_avg_class, subscribers_icon_class, subscribers_val_class,
            subs_per_video_val, subs_per_video_avg, subs_per_video_icon, subs_per_video_change_text, subs_per_video_avg_class, subs_per_video_icon_class, subs_per_video_val_class,
            total_views_val, total_views_avg, total_views_icon, total_views_change_text, total_views_avg_class, total_views_icon_class, total_views_val_class,
            views_per_video_val, views_per_video_avg, views_per_video_icon, views_per_video_change_text, views_per_video_avg_class, views_per_video_icon_class, views_per_video_val_class,
            video_rows,
            sidebar_class_names
        )

    @app.callback(
        Output("channel-metrics-tab", "className"),
        Output("engagement-metrics-tab", "className"),
        Output("channel-metrics-cards-container", "className"),
        Output("engagement-metrics-cards-container", "className"),
        Input("channel-metrics-tab", "n_clicks"),
        Input("engagement-metrics-tab", "n_clicks"),
        State("active-main-tab", "data"),
        prevent_initial_call=False
    )
    def render_metrics_tabs(channel_clicks, engagement_clicks, active_tab):
        if active_tab != 'overview':
            return no_update, no_update, no_update, no_update

        ctx = callback_context

        default_tab_class = "px-7 py-3 rounded-2xl font-medium focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-gray-800 transition-all duration-300 shadow-lg"
        active_tab_class = f"{default_tab_class} text-white bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800"
        inactive_tab_class = f"{default_tab_class} text-gray-400 hover:text-white hover:bg-gray-700"

        channel_content_base_class = "grid grid-cols-1 md:grid-cols-3 gap-6 mb-6 transition-opacity duration-300"
        engagement_content_base_class = "grid grid-cols-1 md:grid-cols-3 gap-6 mb-6 transition-opacity duration-300" 

        current_button_id = None
        if ctx.triggered:
            current_button_id = ctx.triggered[0]['prop_id'].split('.')[0]

        if current_button_id == "engagement-metrics-tab":
            return inactive_tab_class, active_tab_class, f"{channel_content_base_class} hidden opacity-0", engagement_content_base_class
        else:
            return active_tab_class, inactive_tab_class, channel_content_base_class, f"{engagement_content_base_class} hidden opacity-0"