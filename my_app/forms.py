from django import forms

from . import models


class DishCreationForm(forms.ModelForm):
    class Meta:
        model = models.Dish
        exclude = ['is_active']
        

class CategoryCreationForm(forms.ModelForm):
    class Meta:
        model = models.Category
        exclude = ['slug', 'is_active']