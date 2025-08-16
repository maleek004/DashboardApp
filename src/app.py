# src/app.py
import dash
from dash import dcc, html
import pandas as pd # Keep pandas import here if consolidated_dataframes is accessed directly

from src.utils.data_loader import channels_df, videos_df, age_categories
from src.components.overview_components import overview_sidebar_content, overview_main_content
from src.components.analysis_components import analysis_sidebar_content, analysis_main_content
from src.callbacks.overview_callbacks import register_overview_callbacks
from src.callbacks.analysis_callbacks import register_analysis_callbacks

# Initialize the Dash app
app = dash.Dash(__name__, external_scripts=[
    "https://cdn.tailwindcss.com",
], suppress_callback_exceptions=True)

# Define inline CSS (can also be moved to a .css file, but for inline, keep it here or in index_string)
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}\
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
        <style>
            body {
                font-family: 'Inter', sans-serif;
            }
            .custom-scrollbar::-webkit-scrollbar {
                width: 8px;
            }
            .custom-scrollbar::-webkit-scrollbar-track {
                background: #1F2937; /* Tailwind gray-800 */
                border-radius: 10px;
            }
            .custom-scrollbar::-webkit-scrollbar-thumb {
                background: #4B5563; /* Tailwind gray-600 */
                border-radius: 10px;
            }
            .custom-scrollbar::-webkit-scrollbar-thumb:hover {
                background: #6B7280; /* Tailwind gray-500 */
            }
            /* Adjust focus ring for buttons to be consistent */
            button:focus:not(.no-focus-ring) {
                outline: none !important;
                box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.5) !important; /* Blue-500 with opacity */
            }
            .video-table td, .video-table th {
                white-space: nowrap;
            }
            .video-table .video-title-cell {
                white-space: normal;
                min-width: 150px;
            }
            /* Custom styles for Plotly dropdowns to match theme */
            .dash-dropdown .Select-control {
                background-color: #374151 !important; /* gray-700 */
                border-color: #4B5563 !important; /* gray-600 */
                color: #D1D5DB !important; /* gray-300 */
                border-radius: 0.75rem !important; /* rounded-xl */
                padding: 0.5rem 1rem !important;
                box-shadow: none !important;
            }
            .dash-dropdown .Select-value-label {
                color: #D1D5DB !important;
            }
            .dash-dropdown .Select-placeholder {
                color: #9CA3AF !important; /* gray-400 */
            }
            .dash-dropdown .Select--single > .Select-control .Select-value {
                padding-right: 30px !important; /* Make space for arrow */
            }
            .dash-dropdown .Select-arrow {
                border-color: #D1D5DB transparent transparent transparent !important;
                margin-top: -3px; /* Adjust vertical position */
            }
            .dash-dropdown .Select-menu-outer {
                background-color: #374151 !important;
                border-color: #4B5563 !important;
                border-radius: 0.75rem !important;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06); /* shadow-md */
                overflow: hidden;
            }
            .dash-dropdown .Select-option {
                background-color: #374151 !important;
                color: #D1D5DB !important;
                padding: 0.75rem 1rem !important;
            }
            .dash-dropdown .Select-option.is-focused {
                background-color: #4B5563 !important; /* gray-600 on hover/focus */
            }
            .dash-dropdown .Select-option.is-selected {
                background-color: #2563EB !important; /* blue-600 for selected */
                color: white !important;
            }
            /* Multi-select specific styles */
            .dash-dropdown .Select--multi .Select-value {
                background-color: #4B5563 !important; /* gray-600 */
                color: #D1D5DB !important;
                border: 1px solid #6B7280 !important; /* gray-500 */
                border-radius: 0.5rem !important; /* rounded-lg */
                padding: 0.2rem 0.5rem 0.2rem 0.8rem !important;
                margin: 0.2rem 0.3rem !important;
            }
            .dash-dropdown .Select--multi .Select-value-icon {
                font-size: 1.2em; /* Increase size of remove 'x' */
                color: #9CA3AF !important;
            }
            .dash-dropdown .Select--multi .Select-value-icon:hover {
                background-color: transparent !important;
                color: white !important;
            }
            .dash-dropdown .Select--multi .Select-input {
                margin-left: 0.5rem !important;
            }

            /* Custom Checkbox Styling for Analysis Page */
            .analysis-checklist .form-checkbox {
                height: 1.25rem; /* h-5 */
                width: 1.25rem; /* w-5 */
                color: #3B82F6; /* text-blue-600 */
                background-color: #1F2937; /* bg-gray-800 */
                border-color: #4B5563; /* border-gray-600 */
                border-radius: 0.25rem; /* rounded */
                cursor: pointer;
                box-shadow: none;
                flex-shrink: 0; /* Prevent checkbox from shrinking */
            }
            .analysis-checklist .form-checkbox:focus {
                outline: none;
                box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.5); /* focus:ring-blue-500 */
            }
            /* Style for the container around each checkbox label */
            .analysis-checklist .dcc-checklist-item-wrapper {
                display: flex;
                align-items: center;
                padding: 0.75rem; /* p-3 */
                border-radius: 0.75rem; /* rounded-xl */
                cursor: pointer;
                transition: background-color 200ms ease-in-out;
            }
            .analysis-checklist .dcc-checklist-item-wrapper:hover {
                background-color: #374151; /* hover:bg-gray-700 */
            }
            .analysis-checklist .dcc-checklist-item-label {
                color: #F9FAFB; /* text-gray-100 */
                font-weight: 500; /* font-medium */
                margin-left: 0.5rem; /* ml-2 */
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

app.layout = html.Div(className="min-h-screen bg-gray-950 text-gray-200 p-4 sm:p-6 lg:p-8 flex justify-center items-stretch", children=[
    html.Div(className="w-full max-w-7xl flex flex-col lg:flex-row space-y-6 lg:space-y-0 lg:space-x-6", children=[
        html.Div(id="sidebar", className="bg-gray-800 rounded-3xl p-6 w-full lg:w-1/4 xl:w-1/5 flex flex-col space-y-6 shadow-2xl transition-all duration-300 ease-in-out", children=[
            html.Div(className="flex items-center space-x-3 pb-6 border-b border-gray-700", children=[
                html.Img(src="https://img.icons8.com/color/48/000000/youtube-play.png", className="w-9 h-9 rounded-full"),
                html.H2("Data YouTubers Dashboard", className="text-xl sm:text-2xl font-extrabold text-red-500"),
            ]),
            html.Div(id="dynamic-sidebar-content", className="flex-grow flex flex-col space-y-6", children=overview_sidebar_content(channels_df)), # Pass channels_df
        ]),
        html.Div(id="main-content-area", className="bg-gray-800 rounded-3xl p-6 w-full lg:w-3/4 xl:w-4/5 flex flex-col space-y-6 shadow-2xl transition-all duration-300 ease-in-out overflow-y-auto custom-scrollbar", children=[
            html.Div(className="flex flex-col sm:flex-row justify-between items-center pb-6 border-b border-gray-700", children=[
                html.Div(className="flex space-x-4 mb-4 sm:mb-0", children=[
                    html.Button("Overview", id="overview-tab", className="px-7 py-3 rounded-2xl font-bold text-white bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-gray-800 transition-all duration-300 shadow-lg"),
                    html.Button("Analysis", id="analysis-tab", className="px-7 py-3 rounded-2xl font-medium text-gray-400 hover:text-white hover:bg-gray-700 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-gray-800 transition-all duration-300 shadow-lg"),
                ]),
                html.P("Made by Maleek", className="text-gray-400 text-sm sm:text-base"),
            ]),
            html.Div(id="dynamic-main-content", className="flex-grow flex flex-col space-y-6", children=overview_main_content()),
        ]),
    ]),
    dcc.Store(id='selected-channel-id', data=channels_df['channel_id'].iloc[0] if not channels_df.empty else None),
    dcc.Store(id='active-main-tab', data='overview'),
    dcc.Store(id='analysis-selected-channels-store', data=channels_df['channel_name'].head(2).tolist() if not channels_df.empty else [])
])

# Register Callbacks
register_overview_callbacks(app, channels_df, videos_df)
register_analysis_callbacks(app, channels_df, age_categories)