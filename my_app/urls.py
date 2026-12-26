from django.urls import path

from . import views


app_name = 'rest'

urlpatterns = [
    # Categories
    path('', views.CategoryListView.as_view(), name='index'),
    path('categories/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('categories/<str:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('categories/<str:slug>/update/', views.CategoryUpdateView.as_view(), name='category_update'),
    path('categories/<str:slug>/delete/', views.CategoryDeleteView.as_view(), name='category_delete'),

    # Dishes
    path('dishes/create/', views.DishCreateView.as_view(), name='dish_create'),
    path('dishes/<int:pk>/', views.DishDetailView.as_view(), name='dish_detail'),
    path('dishes/<int:pk>/update/', views.DishUpdateView.as_view(), name='dish_update'),
    path('dishes/<int:pk>/delete/', views.DishDeleteView.as_view(), name='dish_delete'),
    path('dishes/<int:pk>/toggle-availability/', views.DishAvailabilityToggleView.as_view(), name='dish_toggle_availability'),
]