# src/callbacks/analysis_callbacks.py
from dash import Input, Output, State, callback_context, html, no_update, dcc
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def register_analysis_callbacks(app, channels_df, age_categories):
    """
    Registers all callbacks specific to the Analysis tab.
    """

    @app.callback(
        Output("overview-tab", "className"),
        Output("analysis-tab", "className"),
        Output("dynamic-sidebar-content", "children"),
        Output("dynamic-main-content", "children"),
        Output("selected-channel-id", "data", allow_duplicate=True),
        Output("active-main-tab", "data"),
        Input("overview-tab", "n_clicks"),
        Input("analysis-tab", "n_clicks"),
        State("active-main-tab", "data"),
        prevent_initial_call=True
    )
    def render_main_tabs(overview_clicks, analysis_clicks, current_active_tab):
        ctx = callback_context

        default_class = "px-7 py-3 rounded-2xl font-medium focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-gray-800 transition-all duration-300 shadow-lg"
        active_class = f"{default_class} text-white bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800"
        inactive_class = f"{default_class} text-gray-400 hover:text-white hover:bg-gray-700"

        current_button_id = None
        if ctx.triggered:
            current_button_id = ctx.triggered[0]['prop_id'].split('.')[0]

        from src.components.overview_components import overview_sidebar_content, overview_main_content
        from src.components.analysis_components import analysis_sidebar_content, analysis_main_content

        if current_button_id == "analysis-tab":
            return inactive_class, active_class, analysis_sidebar_content(age_categories), analysis_main_content(age_categories), None, 'analysis'
        elif current_button_id == "overview-tab":
            default_channel_id = channels_df['channel_id'].iloc[0] if not channels_df.empty else None
            return active_class, inactive_class, overview_sidebar_content(channels_df), overview_main_content(), default_channel_id, 'overview'
        
        if current_active_tab == 'analysis':
            return inactive_class, active_class, analysis_sidebar_content(age_categories), analysis_main_content(age_categories), None, 'analysis'
        else: # Default to overview
            default_channel_id = channels_df['channel_id'].iloc[0] if not channels_df.empty else None
            return active_class, inactive_class, overview_sidebar_content(channels_df), overview_main_content(), default_channel_id, 'overview'

    @app.callback(
        Output('analysis-channel-list-container', 'children'),
        Input('analysis-channel-search-input', 'value'),
        Input('active-main-tab', 'data'),
        Input('analysis-selected-channels-store', 'data')
    )
    def update_analysis_channel_checklist(search_term, active_tab, selected_channels_data):
        if active_tab != 'analysis':
            return no_update

        if channels_df.empty:
            return [html.P("No channel data available.", className="text-gray-400 text-center mt-4")]

        current_selected = selected_channels_data if selected_channels_data is not None else []

        df_search_filtered = channels_df.copy()
        if search_term:
            df_search_filtered = df_search_filtered[df_search_filtered['channel_name'].str.lower().str.contains(search_term.lower())]

        options = []
        for channel_name in df_search_filtered['channel_name'].unique():
            options.append({
                'label': html.Span(channel_name, className="ml-2 text-gray-100 font-medium text-base"),
                'value': channel_name,
                'disabled': False
            })

        return dcc.Checklist(
            id='analysis-channel-checklist',
            options=options,
            value=current_selected,
            className="space-y-2",
            labelClassName="flex items-center p-3 rounded-xl cursor-pointer hover:bg-gray-700 transition-colors duration-200",
            inputClassName="mr-2 h-5 w-5 text-blue-600 rounded border-gray-600 bg-gray-800 focus:ring-blue-500",
            labelStyle={"display": "flex", "align-items": "center"}
        )

    @app.callback(
        Output('analysis-selected-channels-store', 'data'),
        Input('analysis-channel-checklist', 'value'),
        Input('deselect-all-channels-btn', 'n_clicks'),
        State('active-main-tab', 'data'),
        prevent_initial_call=True
    )
    def update_analysis_selected_store(checklist_values, deselect_clicks, active_tab):
        if active_tab != 'analysis':
            return no_update

        ctx = callback_context
        triggered_id = ctx.triggered[0]['prop_id'].split('.')[0]

        if triggered_id == 'deselect-all-channels-btn' and deselect_clicks:
            return []
        
        return checklist_values if checklist_values is not None else []

    @app.callback(
        Output('analysis-table-body', 'children'),
        Output('likes-views-subscribers-scatter', 'figure'),
        Output('top-channels-bar-chart', 'figure'),
        Input('analysis-selected-channels-store', 'data'),
        Input('top-channels-sort-by', 'value'),
        Input('age-category-filter', 'value'),
        State("active-main-tab", "data"),
    )
    def update_analysis_content(selected_channels, sort_by, age_category, active_tab):
        if active_tab != 'analysis':
            empty_figure = go.Figure(layout=go.Layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(visible=False),
                yaxis=dict(visible=False),
                annotations=[dict(text="Select 'Analysis' tab to view charts", xref="paper", yref="paper", showarrow=False, font=dict(color="#9CA3AF", size=16))]
            ))
            return [], empty_figure, empty_figure
        
        if channels_df.empty:
            empty_figure = go.Figure(layout=go.Layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(visible=False),
                yaxis=dict(visible=False),
                annotations=[dict(text="No channel data available to display charts.", xref="paper", yref="paper", showarrow=False, font=dict(color="#9CA3AF", size=16))]
            ))
            return [], empty_figure, empty_figure

        df_filtered = channels_df.copy()

        if selected_channels:
            df_filtered = df_filtered[df_filtered['channel_name'].isin(selected_channels)]
        else:
            df_filtered = pd.DataFrame(columns=channels_df.columns)

        table_rows = []
        df_table_display = df_filtered.sort_values(by='latest_subscribers', ascending=False)
        for _, row in df_table_display.iterrows():
            table_rows.append(
                html.Tr(className="border-b border-gray-600 last:border-b-0 hover:bg-gray-600 transition-colors duration-150", children=[
                    html.Td(row["channel_name"], className="py-3 px-4 text-sm text-white font-medium video-title-cell"),
                    html.Td(row["latest_videos"], className="py-3 px-4 text-sm text-gray-300"),
                    html.Td(f"{row['latest_subscribers'] / 1000:.0f}K" if row['latest_subscribers'] >= 1000 else str(row['latest_subscribers']), className="py-3 px-4 text-sm text-gray-300"),
                    html.Td(f"{row['latest_views'] / 1000000:.1f}M" if row['latest_views'] >= 1000000 else (f"{row['latest_views'] / 1000:.0f}K" if row['latest_views'] >= 1000 else str(row['latest_views'])), className="py-3 px-4 text-sm text-gray-300"),
                    html.Td(row["snapshot_date"].strftime('%m/%d/%y'), className="py-3 px-4 text-sm text-gray-300"),
                ])
            )

        # Clean data for plotting - ensure numeric values
        df_plot = df_filtered.copy()
        df_plot['latest_views'] = pd.to_numeric(df_plot['latest_views'], errors='coerce')
        df_plot['latest_likes'] = pd.to_numeric(df_plot['latest_likes'], errors='coerce')
        df_plot['latest_subscribers'] = pd.to_numeric(df_plot['latest_subscribers'], errors='coerce')
        
        # Remove rows with NaN values for plotting
        df_plot = df_plot.dropna(subset=['latest_views', 'latest_likes', 'latest_subscribers'])
        
        if df_plot.empty:
            # Create empty figure if no valid data
            empty_figure = go.Figure(layout=go.Layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(visible=False),
                yaxis=dict(visible=False),
                annotations=[dict(text="No valid data for plotting", xref="paper", yref="paper", showarrow=False, font=dict(color="#9CA3AF", size=16))]
            ))
            return table_rows, empty_figure, bar_fig
        
        scatter_fig = px.scatter(
            df_plot, 
            x="latest_views", 
            y="latest_likes", 
            size="latest_subscribers", 
            hover_name="channel_name",
            log_x=True,
            log_y=True,
            size_max=40,
            title="",
        )
        scatter_fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color="#D1D5DB",
            xaxis=dict(showgrid=False, title_text="Views", title_font_size=14),
            yaxis=dict(showgrid=False, title_text="Likes", title_font_size=14),
            margin=dict(l=20, r=20, t=20, b=20),
            showlegend=False,
            autosize=True
        )
        scatter_fig.update_traces(marker=dict(color='#3B82F6', line=dict(width=1, color='DarkSlateGrey')))
        scatter_fig.update_xaxes(
            tickvals=[10000, 50000, 100000, 500000, 1000000, 5000000, 10000000, 50000000, 100000000, 200000000, 300000000],
            ticktext=['10K', '50K', '100K', '500K', '1M', '5M', '10M', '50M', '100M', '200M', '300M'],
        )
        scatter_fig.update_yaxes(
            tickformat=".2s",
        )

        df_bar = df_filtered.copy()

        if age_category != 'All':
            df_bar = df_bar[df_bar['age_category'] == age_category]
        
        # Ensure sort_by column is numeric
        df_bar[sort_by] = pd.to_numeric(df_bar[sort_by], errors='coerce')
        df_bar = df_bar.dropna(subset=[sort_by])
        
        df_bar = df_bar.sort_values(by=sort_by, ascending=False).head(10)

        df_bar['channel_name'] = pd.Categorical(df_bar['channel_name'].astype(str), categories=df_bar['channel_name'].astype(str).tolist()[::-1], ordered=True)
        
        bar_fig = px.bar(
            df_bar,
            x=sort_by,
            y="channel_name",
            orientation='h',
            title="",
            color_discrete_sequence=[px.colors.qualitative.Plotly[0]],
        )
        bar_fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color="#D1D5DB",
            xaxis=dict(showgrid=True, gridcolor='#4B5563', title_text=sort_by.replace('latest_', '').capitalize(), title_font_size=14),
            yaxis=dict(showgrid=False, title_text=""),
            margin=dict(l=20, r=20, t=20, b=20),
            autosize=True
        )
        if sort_by == 'latest_subscribers' or sort_by == 'latest_views':
            bar_fig.update_xaxes(tickformat=".2s")
        
        return table_rows, scatter_fig, bar_fig