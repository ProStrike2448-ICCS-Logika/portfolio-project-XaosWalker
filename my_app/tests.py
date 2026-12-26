from django.test import TestCase

from . import models


class CategoryListTest(TestCase):
    def test_category_list_view(self):
        response = self.client.get('/rest/')
        self.assertEqual(response.status_code, 200)

    # def test_category_list_ajax_view(self):
    #     response = self.client.get('/rest/', HTTP_X_REQUESTED_WITH='XMLHttpRequest')
    #     self.assertEqual(response.status_code, 200)
    #     self.assertTemplateUsed(response, 'rest/category_list.html')


class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = models.Category.objects.create(
            name='Test',
            slug='test',
            description='This is a test category.',
        )

    def test_create_category(self):
        self.assertEqual(self.category.name, 'Test')
        self.assertEqual(self.category.slug, 'test')
        self.assertEqual(
            self.category.description,
            'This is a test category.'
        )

    def test_str(self):
        self.assertEqual(str(self.category), 'Test')