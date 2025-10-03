from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='reviews_home'),  # This is the path for `/reviews`
    path('add/<int:product_id>/', views.add_review, name='add_review'),  # For adding reviews
]
