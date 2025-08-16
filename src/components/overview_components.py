# src/components/overview_components.py
from dash import dcc, html

def overview_sidebar_content(channels_df):
    return html.Div(children=[
        html.H3("Select a Channel", className="text-lg font-semibold mt-4 text-gray-100"),
        html.Div(className="relative mb-4", children=[
            dcc.Input(
                id="channel-search-input",
                type="text",
                placeholder="Search channel names...",
                className="w-full p-3 pl-12 rounded-xl bg-gray-700 border border-gray-600 focus:outline-none focus:ring-2 focus:ring-blue-500 text-gray-200 placeholder-gray-400 text-base",
            ),
            html.Span("🔍", className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-400 text-xl"),
        ]),
        html.Div(id="channel-list-container", className="flex-grow overflow-y-auto space-y-3 pr-3 custom-scrollbar", children=[])
    ])

def overview_main_content():
    return html.Div(children=[
        html.Div(className="flex flex-col items-center justify-center space-y-5 pt-4 pb-6", children=[
            html.Img(id="main-channel-thumbnail", src="https://placehold.co/200x200/4CAF50/FFFFFF?text=Channel", className="rounded-full w-48 h-48 sm:w-56 sm:h-56 object-cover border-6 border-blue-600 shadow-2xl transition-transform duration-300 hover:scale-105"),
            html.H1(id="main-channel-name", className="text-3xl sm:text-5xl font-extrabold text-white mt-4 text-center tracking-wide"),
        ]),
        html.Div(className="flex space-x-4 mb-6 justify-center", children=[
            html.Button("Channel metrics", id="channel-metrics-tab", className="px-7 py-3 rounded-2xl font-bold text-white bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-gray-800 transition-all duration-300 shadow-lg"),
            html.Button("Engagement metrics", id="engagement-metrics-tab", className="px-7 py-3 rounded-2xl font-medium text-gray-400 hover:text-white hover:bg-gray-700 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-gray-800 transition-all duration-300 shadow-lg"),
        ]),
        html.Div(id="metrics-content-area", className="relative", children=[
            html.Div(id="channel-metrics-cards-container", className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6 transition-opacity duration-300", children=[
                html.Div(className="bg-gray-700 p-6 rounded-2xl shadow-xl flex flex-col items-center justify-center text-center transform hover:scale-105 transition-transform duration-200", children=[
                    html.P("Channel Age In Months", className="text-gray-400 text-base mb-3"),
                    html.P(id="channel-age-value", className="text-4xl font-extrabold text-white mb-3"),
                    html.Div(className="flex items-center justify-center text-sm", children=[
                        html.P("Dataset Avg: ", className="text-gray-400"),
                        html.P(id="channel-age-avg-text", className="ml-1 font-medium"),
                        html.Span(id="channel-age-change-icon", className="ml-2 text-lg"),
                        html.P(id="channel-age-change-value", className="ml-1 font-semibold"),
                    ]),
                ]),
                html.Div(className="bg-gray-700 p-6 rounded-2xl shadow-xl flex flex-col items-center justify-center text-center transform hover:scale-105 transition-transform duration-200", children=[
                    html.P("Number of Videos", className="text-gray-400 text-base mb-3"),
                    html.P(id="num-videos-value", className="text-4xl font-extrabold text-white mb-3"),
                    html.Div(className="flex items-center justify-center text-sm", children=[
                        html.P("Dataset Avg: ", className="text-gray-400"),
                        html.P(id="num-videos-avg-text", className="ml-1 font-medium"),
                        html.Span(id="num-videos-change-icon", className="ml-2 text-lg"),
                        html.P(id="num-videos-change-value", className="ml-1 font-semibold"),
                    ]),
                ]),
                html.Div(className="bg-gray-700 p-6 rounded-2xl shadow-xl flex flex-col items-center justify-center text-center transform hover:scale-105 transition-transform duration-200", children=[
                    html.P("Number of Subscribers", className="text-gray-400 text-base mb-3"),
                    html.P(id="num-subscribers-value", className="text-4xl font-extrabold text-white mb-3"),
                    html.Div(className="flex items-center justify-center text-sm", children=[
                        html.P("Dataset Avg: ", className="text-gray-400"),
                        html.P(id="num-subscribers-avg-text", className="ml-1 font-medium"),
                        html.Span(id="num-subscribers-change-icon", className="ml-2 text-lg"),
                        html.P(id="num-subscribers-change-value", className="ml-1 font-semibold"),
                    ]),
                ]),
            ]),
            html.Div(id="engagement-metrics-cards-container", className="hidden grid grid-cols-1 md:grid-cols-3 gap-6 mb-6 transition-opacity duration-300", children=[
                html.Div(className="bg-gray-700 p-6 rounded-2xl shadow-xl flex flex-col items-center justify-center text-center transform hover:scale-105 transition-transform duration-200", children=[
                    html.P("Subscribers per Video", className="text-gray-400 text-base mb-3"),
                    html.P(id="subs-per-video-value", className="text-4xl font-extrabold text-white mb-3"),
                    html.Div(className="flex items-center justify-center text-sm", children=[
                        html.P("Dataset Avg: ", className="text-gray-400"),
                        html.P(id="subs-per-video-avg-text", className="ml-1 font-medium"),
                        html.Span(id="subs-per-video-change-icon", className="ml-2 text-lg"),
                        html.P(id="subs-per-video-change-value", className="ml-1 font-semibold"),
                    ]),
                ]),
                html.Div(className="bg-gray-700 p-6 rounded-2xl shadow-xl flex flex-col items-center justify-center text-center transform hover:scale-105 transition-transform duration-200", children=[
                    html.P("Total Views", className="text-gray-400 text-base mb-3"),
                    html.P(id="total-views-value", className="text-4xl font-extrabold text-white mb-3"),
                    html.Div(className="flex items-center justify-center text-sm", children=[
                        html.P("Dataset Avg: ", className="text-gray-400"),
                        html.P(id="total-views-avg-text", className="ml-1 font-medium"),
                        html.Span(id="total-views-change-icon", className="ml-2 text-lg"),
                        html.P(id="total-views-change-value", className="ml-1 font-semibold"),
                    ]),
                ]),
                html.Div(className="bg-gray-700 p-6 rounded-2xl shadow-xl flex flex-col items-center justify-center text-center transform hover:scale-105 transition-transform duration-200", children=[
                    html.P("Views per Video", className="text-gray-400 text-base mb-3"),
                    html.P(id="views-per-video-value", className="text-4xl font-extrabold text-white mb-3"),
                    html.Div(className="flex items-center justify-center text-sm", children=[
                        html.P("Dataset Avg: ", className="text-gray-400"),
                        html.P(id="views-per-video-avg-text", className="ml-1 font-medium"),
                        html.Span(id="views-per-video-change-icon", className="ml-2 text-lg"),
                        html.P(id="views-per-video-change-value", className="ml-1 font-semibold"),
                    ]),
                ]),
            ])
        ]),
        html.Div(className="bg-gray-700 p-5 rounded-2xl shadow-xl overflow-x-auto", children=[
            html.H3("Recent Videos", className="text-xl font-semibold text-gray-100 mb-4"),
            html.Table(className="w-full text-left table-auto min-w-[800px] video-table", children=[
                html.Thead(className="border-b border-gray-600", children=[
                    html.Tr(children=[
                        html.Th("Thumbnail", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                        html.Th("Date", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                        html.Th("Title", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                        html.Th("Duration", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                        html.Th("Views", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                        html.Th("Comments", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                        html.Th("Likes", className="py-3 px-4 text-gray-300 text-sm uppercase tracking-wider"),
                    ])
                ]),
                html.Tbody(id="video-table-body", children=[]),
            ])
        ]),
    ])