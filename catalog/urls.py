from django.urls import path
from . import views

app_name = 'catalog'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('search/', views.SearchView.as_view(), name='search'),
    path('product/<slug:slug>/', views.ProductDetailView.as_view(), name='product'),
    path('<slug:slug>/', views.CategoryView.as_view(), name='category'),
]