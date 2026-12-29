from django.urls import path
from . import views

urlpatterns = [
    path('api/v1/categories', views.categories_list_api_view),
    path('api/v1/product', views.product_list_api_view),
    path('api/v1/reviews', views.reviews_list_api_view),

    path('api/v1/categories/<int:id>', views.category_detail_api_view),
    path('api/v1/product/<int:id>', views.product_detail_api_view),
    path('api/v1/reviews/<int:id>', views.review_detail_api_view),

    path('api/v1/product/reviews', views.product_and_reviews_aoi_view),
    
]