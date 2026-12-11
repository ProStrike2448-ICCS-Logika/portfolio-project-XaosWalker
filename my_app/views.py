from django.views import generic
from django.urls import reverse_lazy

from .forms import DishCreationForm, CategoryCreationForm
from . import models
from custom_auth.mixins import AdminRequiredMixin

'''Category Views'''

class CategoryListView(generic.ListView):
    model = models.Category
    template_name = 'rest/category_list.html'
    context_object_name = 'categories'


class CategoryDetailView(generic.DetailView):
    model = models.Category
    template_name = 'rest/category_detail.html'
    context_object_name = 'category'


class CategoryCreateView(AdminRequiredMixin, generic.CreateView):
    form_class = CategoryCreationForm
    template_name = 'rest/category_create.html'


class CategoryUpdateView(AdminRequiredMixin, generic.UpdateView):
    model = models.Category
    form_class = CategoryCreationForm
    template_name = 'rest/category_update.html'


class CategoryDeleteView(AdminRequiredMixin, generic.DeleteView):
    model = models.Category
    template_name = 'rest/category_delete.html'
    success_url = reverse_lazy('rest:index')

'''Dish Views'''


class DishDetailView(generic.DetailView):
    model = models.Dish
    template_name = 'rest/dish_detail.html'
    context_object_name = 'dish'


class DishCreateView(AdminRequiredMixin, generic.CreateView):
    form_class = DishCreationForm
    template_name = 'rest/dish_create.html'


class DishUpdateView(AdminRequiredMixin, generic.UpdateView):
    model = models.Dish
    form_class = DishCreationForm
    template_name = 'rest/dish_update.html'


class DishDeleteView(AdminRequiredMixin, generic.DeleteView):
    model = models.Dish
    template_name = 'rest/dish_delete.html'
    success_url = reverse_lazy('rest:index')