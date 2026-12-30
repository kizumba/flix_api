from django.urls import path
from movies.views import MovieListCreateAPIView, MoveRetrieveUpdateDestroyAPIView, MovieStatsView


urlpatterns = [
    path("movies/", MovieListCreateAPIView.as_view(), name="move-create-list"),
    path("movies/<int:pk>/", MoveRetrieveUpdateDestroyAPIView.as_view(), name="move-detail-view"),
    path("movies/stats/", MovieStatsView.as_view(), name="movie-stats-view"),
]
