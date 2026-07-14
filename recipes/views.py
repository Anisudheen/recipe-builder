from django.conf import settings
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .forms import RecipeForm
from .models import Recipe


def home(request):
    """
    Home page: lists all recipes as cards with search, category filter,
    sorting and pagination.
    """
    recipes = Recipe.objects.all()

    # ---- Search ----
    query = request.GET.get('q', '').strip()
    if query:
        recipes = recipes.filter(
            Q(recipe_name__icontains=query) |
            Q(ingredients__icontains=query) |
            Q(category__icontains=query)
        )

    # ---- Category filter ----
    category = request.GET.get('category', '')
    if category:
        recipes = recipes.filter(category=category)

    # ---- Difficulty filter ----
    difficulty = request.GET.get('difficulty', '')
    if difficulty:
        recipes = recipes.filter(difficulty=difficulty)

    # ---- Sorting ----
    sort_by = request.GET.get('sort', 'latest')
    sort_map = {
        'latest': '-created_at',
        'oldest': 'created_at',
        'cooking_time': 'cooking_time',
    }
    recipes = recipes.order_by(sort_map.get(sort_by, '-created_at'))

    # ---- Pagination ----
    per_page = getattr(settings, 'RECIPES_PER_PAGE', 6)
    paginator = Paginator(recipes, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'recipes': page_obj.object_list,
        'query': query,
        'selected_category': category,
        'selected_difficulty': difficulty,
        'selected_sort': sort_by,
        'category_choices': Recipe.CATEGORY_CHOICES,
        'difficulty_choices': Recipe.DIFFICULTY_CHOICES,
        'total_count': paginator.count,
    }
    return render(request, 'recipes/home.html', context)


def recipe_detail(request, pk):
    """View the full details of a single recipe."""
    recipe = get_object_or_404(Recipe, pk=pk)
    return render(request, 'recipes/view_recipe.html', {'recipe': recipe})


def add_recipe(request):
    """Create a new recipe."""
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save()
            messages.success(request, f'"{recipe.recipe_name}" was added successfully!')
            return redirect('recipe_detail', pk=recipe.pk)
        else:
            messages.error(request, 'Please correct the errors highlighted below.')
    else:
        form = RecipeForm()

    return render(request, 'recipes/add_recipe.html', {'form': form})


def edit_recipe(request, pk):
    """Update an existing recipe."""
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            recipe = form.save()
            messages.success(request, f'"{recipe.recipe_name}" was updated successfully!')
            return redirect('recipe_detail', pk=recipe.pk)
        else:
            messages.error(request, 'Please correct the errors highlighted below.')
    else:
        form = RecipeForm(instance=recipe)

    return render(request, 'recipes/edit_recipe.html', {'form': form, 'recipe': recipe})


def delete_recipe(request, pk):
    """Delete a recipe after confirmation (POST only)."""
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        name = recipe.recipe_name
        recipe.delete()
        messages.success(request, f'"{name}" was deleted successfully.')
        return redirect('home')
    # GET request just shows the detail page; deletion is triggered via modal + POST
    return redirect('recipe_detail', pk=pk)


def about(request):
    return render(request, 'recipes/about.html')


def contact(request):
    if request.method == 'POST':
        # In production, hook this up to an email backend or a Contact model.
        messages.success(request, 'Thanks for reaching out! We will get back to you soon.')
        return redirect('contact')
    return render(request, 'recipes/contact.html')
