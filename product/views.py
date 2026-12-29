from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from .models import Category, Product, Review
from .serializers import CategorySerializers, ProductSerializers, Reviewserializers, ProductWithReviewsSerializers
from django.shortcuts import get_object_or_404


@api_view(['GET'])
def product_list_api_view(request):
    # Step 1:
    product = Product.objects.all()

    # Step 2:
    data = ProductSerializers(product, many=True).data

    # Step 3:
    return Response(
        status=status.HTTP_200_OK,
        data=data
    )


@api_view(['GET'])
def categories_list_api_view(request):
    categories = Category.objects.all()
    data = CategorySerializers(categories, many=True).data
    return Response(
        status=status.HTTP_200_OK,
        data=data
    )


@api_view(['GET'])
def reviews_list_api_view(request):
    reviews = Review.objects.all()
    data = Reviewserializers(reviews, many=True).data
    return Response(
        status=status.HTTP_200_OK,
        data=data
    )


@api_view(['GET'])
def category_detail_api_view(request, id):
    category = get_object_or_404(Category, id=id)
    data = CategorySerializers(category).data
    return Response(
        status=status.HTTP_200_OK,
        data=data
        )


@api_view(['GET'])
def product_detail_api_view(request, id):
    product = get_object_or_404(Product, id=id)
    data = ProductSerializers(product).data
    return Response(
        status=status.HTTP_200_OK,
        data=data
    )


@api_view(['GET'])
def review_detail_api_view(request, id):
    review = get_object_or_404(Review, id=id)
    data = Reviewserializers(review).data
    return Response(
        status=status.HTTP_200_OK,
        data=data
    )

@api_view(['GET'])
def product_and_reviews_aoi_view(request):
    product = Product.objects.all()
    data = ProductWithReviewsSerializers(product, many=True).data
    return Response(
        status=status.HTTP_200_OK,
        data=data
    )
