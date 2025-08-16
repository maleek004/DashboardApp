# src/components/analysis_components.py
from dash import dcc, html

def analysis_sidebar_content(age_categories):
    return html.Div(children=[
        html.H3("Select Channels", className="text-lg font-semibold mt-4 text-gray-100"),
        html.Div(className="relative mb-4", children=[
            dcc.Input(
                id="analysis-channel-search-input",
                type="text",
                placeholder="Search channels...",
                className="w-full p-3 pl-12 rounded-xl bg-gray-700 border border-gray-600 focus:outline-none focus:ring-2 focus:ring-blue-500 text-gray-200 placeholder-gray-400 text-base",
            ),
            html.Span("🔍", className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-400 text-xl"),
        ]),
        html.Div(className="flex space-x-2 mb-4", children=[
            html.Button("Deselect all", id="deselect-all-channels-btn", className="px-4 py-2 text-xs rounded-lg bg-gray-600 hover:bg-gray-700 text-gray-200 focus:ring-2 focus:ring-blue-500"),
        ]),
        html.Div(id="analysis-channel-list-container", className="flex-grow overflow-y-auto custom-scrollbar analysis-checklist", children=[
            dcc.Checklist(id='analysis-channel-checklist', options=[])
        ]),
    ])

def analysis_main_content(age_categories):
    return html.Div(children=[
        html.Div(className="bg-gray-700 p-5 rounded-2xl shadow-xl overflow-x-auto mb-6", children=[
            html.H3("Channel Data Table", className="text-xl font-semibold text-gray-100 mb-4"),
            html.Div(className="overflow-y-auto custom-scrollbar", style={'maxHeight': '250px'}, children=[
                html.Table(id="analysis-table", className="w-full text-left table-auto min-w-[700px] video-table", children=[
                    html.Thead(className="border-b border-gray-600 sticky top-0 bg-gray-700 z-10", children=[
                        html.Tr(children=[
                            html.Th("Channel Name", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                            html.Th("Videos", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                            html.Th("Subscribers", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                            html.Th("Views", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                            html.Th("Latest Snapshot", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                        ])
                    ]),
                    html.Tbody(id="analysis-table-body", children=[]),
                ])
            ])
        ]),
        html.Div(className="bg-gray-700 p-5 rounded-2xl shadow-xl mb-6", children=[
            html.H3("Likes, Views and Subscribers per Channel", className="text-xl font-semibold text-gray-100 mb-4"),
            dcc.Graph(id='likes-views-subscribers-scatter', config={'displayModeBar': False}, style={'height': '400px'}),
        ]),
        html.Div(className="bg-gray-700 p-5 rounded-2xl shadow-xl", children=[
            html.Div(className="flex flex-col sm:flex-row justify-between items-center mb-4 space-y-4 sm:space-y-0", children=[
                html.Div(className="flex items-center space-x-2", children=[
                    html.H3("Top 10 Channels by", className="text-xl font-semibold text-gray-100"),
                    dcc.Dropdown(
                        id='top-channels-sort-by',
                        options=[
                            {'label': 'Subscribers', 'value': 'latest_subscribers'},
                            {'label': 'Views', 'value': 'latest_views'},
                            {'label': 'Videos', 'value': 'latest_videos'}
                        ],
                        value='latest_subscribers',
                        clearable=False,
                        className="dash-dropdown w-36 sm:w-48"
                    ),
                ]),
                html.Div(className="flex items-center space-x-2", children=[
                    html.P("Category:", className="text-gray-300 text-base"),
                    dcc.Dropdown(
                        id='age-category-filter',
                        options=[{'label': 'All', 'value': 'All'}] + [{'label': cat, 'value': cat} for cat in age_categories],
                        value='Is between 4 and 5 years old',
                        clearable=False,
                        className="dash-dropdown w-48 sm:w-64"
                    ),
                ]),
            ]),
            dcc.Graph(id='top-channels-bar-chart', config={'displayModeBar': False}, style={'height': '400px'}),
        ]),
    ])