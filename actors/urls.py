from django.urls import path

from actors.views import ActorCreateListView, ActorRetrieveUpdateDestroyAPIView


urlpatterns = [
    path("actors/", ActorCreateListView.as_view(), name="actor-create-list"),
    path("actors/<int:pk>/", ActorRetrieveUpdateDestroyAPIView.as_view(), name="actor-detail-view"),
]
