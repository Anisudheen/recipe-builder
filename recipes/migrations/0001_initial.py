from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Recipe',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('recipe_name', models.CharField(max_length=200)),
                ('recipe_image', models.ImageField(blank=True, null=True, upload_to='recipe_images/')),
                ('category', models.CharField(choices=[
                    ('breakfast', 'Breakfast'), ('lunch', 'Lunch'), ('dinner', 'Dinner'),
                    ('dessert', 'Dessert'), ('snack', 'Snack'), ('beverage', 'Beverage'),
                    ('appetizer', 'Appetizer'), ('vegan', 'Vegan'),
                ], default='dinner', max_length=20)),
                ('description', models.TextField(blank=True, max_length=300)),
                ('ingredients', models.TextField(help_text='Enter each ingredient on a new line.')),
                ('steps', models.TextField(help_text='Enter each preparation step on a new line.')),
                ('cooking_time', models.PositiveIntegerField(help_text='Cooking time in minutes.')),
                ('difficulty', models.CharField(choices=[
                    ('easy', 'Easy'), ('medium', 'Medium'), ('hard', 'Hard'),
                ], default='easy', max_length=10)),
                ('servings', models.PositiveIntegerField(default=1)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'verbose_name': 'Recipe',
                'verbose_name_plural': 'Recipes',
                'ordering': ['-created_at'],
            },
        ),
    ]
