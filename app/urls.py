from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.url),
    path('places/<int:pk>', views.PlaceDetailView.as_view(), name="place_detail"),
    path('places/add', views.PlaceDetailView.as_view(), name="place_create"),
    path('places/<int:pk>/edit/', views.PlaceDetailView.as_view(), name="place_update"),
    path('places/<int:pk>/delete/', views.PlaceDetailView.as_view(), name="place_delete"),
    path('',, views.PlaceDetailView.as_view(), name="place_list")
]