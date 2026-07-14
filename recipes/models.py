from django.db import models
from django.urls import reverse


class Recipe(models.Model):
    """
    Core model representing a single recipe.
    All CRUD operations in this app act on this model.
    """

    CATEGORY_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('dessert', 'Dessert'),
        ('snack', 'Snack'),
        ('beverage', 'Beverage'),
        ('appetizer', 'Appetizer'),
        ('vegan', 'Vegan'),
    ]

    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    recipe_name = models.CharField(max_length=200)
    recipe_image = models.ImageField(upload_to='recipe_images/', blank=True, null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='dinner')
    description = models.TextField(
        max_length=300, blank=True,
        help_text="Short description shown on the recipe card."
    )
    ingredients = models.TextField(
        help_text="Enter each ingredient on a new line."
    )
    steps = models.TextField(
        help_text="Enter each preparation step on a new line."
    )
    cooking_time = models.PositiveIntegerField(help_text="Cooking time in minutes.")
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='easy')
    servings = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Recipe'
        verbose_name_plural = 'Recipes'

    def __str__(self):
        return self.recipe_name

    def get_absolute_url(self):
        return reverse('recipe_detail', kwargs={'pk': self.pk})

    def ingredients_list(self):
        """Return ingredients as a clean Python list (one item per line)."""
        return [line.strip() for line in self.ingredients.splitlines() if line.strip()]

    def steps_list(self):
        """Return preparation steps as a clean Python list (one item per line)."""
        return [line.strip() for line in self.steps.splitlines() if line.strip()]
