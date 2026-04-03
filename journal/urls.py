from django.urls import path
from .views import (
    FoodLogListCreateView, FoodLogDetailView,
    MoodLogListCreateView, MoodLogDetailView,
    BingeEpisodeListCreateView, BingeEpisodeDetailView,
    TodaySummaryView
)

urlpatterns = [
    # Food logs
    path('food/', FoodLogListCreateView.as_view(), name='food-log-list'),
    path('food/<int:pk>/', FoodLogDetailView.as_view(), name='food-log-detail'),

    # Mood logs
    path('mood/', MoodLogListCreateView.as_view(), name='mood-log-list'),
    path('mood/<int:pk>/', MoodLogDetailView.as_view(), name='mood-log-detail'),

    # Binge episodes
    path('binge/', BingeEpisodeListCreateView.as_view(), name='binge-list'),
    path('binge/<int:pk>/', BingeEpisodeDetailView.as_view(), name='binge-detail'),

    # Today's summary
    path('today/', TodaySummaryView.as_view(), name='today-summary'),
]