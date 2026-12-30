from django.db import models


class Recipe(models.Model):
    title = models.CharField(max_length=150)
    cuisine = models.CharField(max_length=50)
    prep_time_minutes = models.IntegerField()
    servings = models.IntegerField()

    def __str__(self):
        return self.title
