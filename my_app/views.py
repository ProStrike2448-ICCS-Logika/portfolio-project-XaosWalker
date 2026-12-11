from django.views import generic

from .forms import DishCreationForm, CategoryCreationForm
from . import models


class CategoryListView(generic.ListView):
    model = models.Category
    template_name = 'rest/category_list.html'
    context_object_name = 'categories'


class CategoryDetailView(generic.DetailView):
    model = models.Category
    template_name = 'rest/category_detail.html'
    context_object_name = 'category'


class CategoryCreateView(generic.CreateView):
    form_class = CategoryCreationForm
    template_name = 'rest/category_form.html'


class DishListView(generic.ListView):
    model = models.Dish
    template_name = 'rest/dish_list.html'
    context_object_name = 'dishes'


class DishDetailView(generic.DetailView):
    model = models.Dish
    template_name = 'rest/dish_detail.html'
    context_object_name = 'dish'


class DishCreateView(generic.CreateView):
    form_class = DishCreationForm
    template_name = 'rest/dish_form.html'