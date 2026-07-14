from django import forms
from .models import Recipe


class RecipeForm(forms.ModelForm):
    """
    Used for both the "Add Recipe" and "Edit Recipe" pages.
    Bootstrap classes are applied via widget attrs so templates
    only need to do {{ form.field }}.
    """

    class Meta:
        model = Recipe
        fields = [
            'recipe_name', 'recipe_image', 'category', 'description',
            'ingredients', 'steps', 'cooking_time', 'difficulty', 'servings',
        ]
        widgets = {
            'recipe_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Creamy Garlic Butter Pasta',
            }),
            'recipe_image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'id': 'id_recipe_image',
                'accept': 'image/*',
            }),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 2,
                'placeholder': 'A short one or two line description for the recipe card',
            }),
            'ingredients': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 6,
                'placeholder': 'One ingredient per line, e.g.\n2 cups flour\n1 tsp salt',
            }),
            'steps': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 8,
                'placeholder': 'One step per line, e.g.\nPreheat oven to 180°C\nMix dry ingredients',
            }),
            'cooking_time': forms.NumberInput(attrs={
                'class': 'form-control', 'min': 1, 'placeholder': 'Minutes',
            }),
            'difficulty': forms.Select(attrs={'class': 'form-select'}),
            'servings': forms.NumberInput(attrs={
                'class': 'form-control', 'min': 1,
            }),
        }

    def clean_recipe_name(self):
        name = self.cleaned_data['recipe_name'].strip()
        if len(name) < 3:
            raise forms.ValidationError('Recipe name must be at least 3 characters long.')
        return name

    def clean_cooking_time(self):
        cooking_time = self.cleaned_data['cooking_time']
        if cooking_time <= 0:
            raise forms.ValidationError('Cooking time must be greater than 0 minutes.')
        return cooking_time

    def clean_servings(self):
        servings = self.cleaned_data['servings']
        if servings <= 0:
            raise forms.ValidationError('Servings must be at least 1.')
        return servings
