from rest_framework import serializers
from .models import Category, Product, Review


class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class Reviewserializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class ProductWithReviewsSerializers(serializers.ModelSerializer):
    reviews = serializers.SerializerMethodField()
    rating = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = 'title reviews rating'.split()

    def get_reviews(self, product):
        reviews = product.reviews.all()
        return Reviewserializers(reviews, many=True).data

    def get_rating(self, product):
        reviews = product.reviews.all()
        if reviews:
            return sum(review.stars for review in reviews) / len(reviews)
        return 0
    


