from django.views import generic

from . import models


class CategoryListView(generic.ListView):
    model = models.Category
    template_name = 'rest/category_list.html'
    context_object_name = 'categories'