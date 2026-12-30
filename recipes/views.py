from django.shortcuts import render
from rest_framework import viewsets
from .serializers import RecipeSerializer
# Create your views here.
from .models import Recipe
class RecipeViewSet(viewsets.ModelViewSet):
    queryset=Recipe.objects.all()
    serializer_class=RecipeSerializer
    

    