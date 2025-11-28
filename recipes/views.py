from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from recipes.models import Chef, Recipe, Ingredient
from recipes.serializers import (
    ChefSerializer,
    RecipeSerializer,
    IngredientSerializer,
)


class ChefViewSet(viewsets.ModelViewSet):
    """CRUD для поваров (Chef)."""
    queryset = Chef.objects.all()
    serializer_class = ChefSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class RecipeViewSet(viewsets.ModelViewSet):
    """CRUD для рецептов (Recipe)."""
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class IngredientViewSet(viewsets.ModelViewSet):
    """CRUD для ингредиентов (Ingredient)."""
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
