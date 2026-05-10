from django.urls import path

from . import views


app_name = "polls"
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("search/", views.SearchView.as_view(), name="search"),
    path("analytics/", views.AnalyticsView.as_view(), name="analytics"),
    path("<str:pk>/", views.DetailView.as_view(), name="detail"),
    path("<str:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("<str:pk>/vote/", views.vote, name="vote"),
]
