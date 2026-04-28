from django.urls import path
from . import views

urlpatterns = [
    path('', views.catalog, name='catalog'),
    path('catalog/', views.catalog, name='catalog_named'),
    path('submit/', views.submit_preference, name='submit'),
    path('results/', views.results, name='results'),
    path('allocate/', views.trigger_allocation, name='allocate'),
    path('export/', views.export_csv, name='export'),
    path('api/seats/', views.get_seats_ajax, name='ajax_seats'),
]
