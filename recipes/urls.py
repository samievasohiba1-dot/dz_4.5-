from django.urls import path
from .views import ChefViewSet, RecipeViewSet, IngredientViewSet

chef_list = ChefViewSet.as_view({
    'get': 'list',
    'post': 'create',
})

chef_detail = ChefViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy',
})

recipe_list = RecipeViewSet.as_view({
    'get': 'list',
    'post': 'create',
})

recipe_detail = RecipeViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy',
})

ingredient_list = IngredientViewSet.as_view({
    'get': 'list',
    'post': 'create',
})

ingredient_detail = IngredientViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy',
})

urlpatterns = [
    # CHEF
    path('chef/list/', chef_list, name='chef-list'),
    path('chef/create/', chef_list, name='chef-create'),
    path('chef/read/<int:pk>/', chef_detail, name='chef-read'),
    path('chef/update/<int:pk>/', chef_detail, name='chef-update'),
    path('chef/delete/<int:pk>/', chef_detail, name='chef-delete'),

    # RECIPE
    path('recipe/list/', recipe_list, name='recipe-list'),
    path('recipe/create/', recipe_list, name='recipe-create'),
    path('recipe/read/<int:pk>/', recipe_detail, name='recipe-read'),
    path('recipe/update/<int:pk>/', recipe_detail, name='recipe-update'),
    path('recipe/delete/<int:pk>/', recipe_detail, name='recipe-delete'),

    # INGREDIENT
    path('ingredient/list/', ingredient_list, name='ingredient-list'),
    path('ingredient/create/', ingredient_list, name='ingredient-create'),
    path('ingredient/read/<int:pk>/', ingredient_detail, name='ingredient-read'),
    path('ingredient/update/<int:pk>/', ingredient_detail, name='ingredient-update'),
    path('ingredient/delete/<int:pk>/', ingredient_detail, name='ingredient-delete'),
]
