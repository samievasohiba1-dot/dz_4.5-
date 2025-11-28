from django.db import models


class Chef (models.Model):
    name = models.CharField(max_length=155)
    country = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
   
class Recipe(models.Model):
    title = models.CharField(max_length=200)
    chef = models.ForeignKey(Chef, on_delete=models.CASCADE, related_name='recipes')
    cooking_time_minutes = models.PositiveIntegerField()

    def __str__(self):
        return self.title

class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.CharField(max_length=50)
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ingredients')

    def __str__(self):
        return f"{self.quantity} of {self.name} for {self.recipe.title}"
    
    