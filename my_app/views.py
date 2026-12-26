from django.views import generic
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404, redirect

from .forms import DishCreationForm, CategoryCreationForm
from . import models
from custom_auth.mixins import AdminRequiredMixin


class IndexView(generic.RedirectView):
    pattern_name = 'rest:index'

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
    success_url = reverse_lazy('rest:index')


class DishUpdateView(AdminRequiredMixin, generic.UpdateView):
    model = models.Dish
    form_class = DishCreationForm
    template_name = 'rest/dish_update.html'
    success_url = reverse_lazy('rest:index')


class DishDeleteView(AdminRequiredMixin, generic.DeleteView):
    model = models.Dish
    template_name = 'rest/dish_delete.html'
    success_url = reverse_lazy('rest:index')


class DishAvailabilityToggleView(AdminRequiredMixin, generic.View):
    def post(self, request, *args, **kwargs):
        dish = get_object_or_404(models.Dish, pk=kwargs['pk'])

        dish.is_active = not dish.is_active
        dish.save(update_fields=['is_active'])

        return redirect('rest:dish_detail', pk=dish.pk)