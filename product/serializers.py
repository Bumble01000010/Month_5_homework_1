from rest_framework import serializers
from .models import Category, Product, Review

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        # fields = ['id', 'title', 'rating', 'created']
        fields = '__all__'
        # exclude = ['text', 'is_hit']

class CategoryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        # fields = ['id', 'title', 'rating', 'created']
        fields = '__all__'
        # exclude = ['text', 'is_hit']



class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        # fields = ['id', 'title', 'rating', 'created']
        fields = '__all__'
        # exclude = ['text', 'is_hit']

class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        # fields = ['id', 'title', 'rating', 'created']
        fields = '__all__'
        # exclude = ['text', 'is_hit']



class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        # fields = ['id', 'title', 'rating', 'created']
        fields = '__all__'
        # exclude = ['text', 'is_hit']

class ReviewDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        # fields = ['id', 'title', 'rating', 'created']
        fields = '__all__'
        # exclude = ['text', 'is_hit']