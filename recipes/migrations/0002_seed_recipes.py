from django.db import migrations

RECIPES = [
    ("Margherita Pizza", "Italian", 30, 4),
    ("Chicken Tikka Masala", "Indian", 45, 4),
    ("Pad Thai", "Thai", 25, 2),
    ("Beef Tacos", "Mexican", 20, 3),
    ("Miso Ramen", "Japanese", 40, 2),
    ("Greek Salad", "Greek", 15, 2),
    ("French Onion Soup", "French", 60, 4),
    ("Falafel Wrap", "Middle Eastern", 35, 3),
]


def seed_recipes(apps, schema_editor):
    Recipe = apps.get_model('recipes', 'Recipe')
    for title, cuisine, prep_time_minutes, servings in RECIPES:
        Recipe.objects.create(
            title=title, cuisine=cuisine,
            prep_time_minutes=prep_time_minutes, servings=servings,
        )


def remove_recipes(apps, schema_editor):
    Recipe = apps.get_model('recipes', 'Recipe')
    Recipe.objects.filter(title__in=[r[0] for r in RECIPES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('recipes', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_recipes, remove_recipes),
    ]
