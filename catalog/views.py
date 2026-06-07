from django.views.generic import ListView, DetailView
from .models import Category, Product


class IndexView(ListView):
    template_name = 'index.html'
    model = Category

    def get_queryset(self):
        return Category.objects.filter(parent__isnull=True, is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['popular_products'] = Product.objects.filter(
            is_popular=True, is_published=True
        )[:8]
        return ctx


class CategoryView(ListView):
    template_name = 'catalog/category.html'
    model = Product
    paginate_by = 24

    def get_queryset(self):
            self.category = Category.objects.get(slug=self.kwargs['slug'])
            # Показываем товары из этой категории и прямых подкатегорий
            sub_ids = [self.category.id]
            sub_ids += list(Category.objects.filter(
                parent=self.category, is_published=True
            ).values_list('id', flat=True))
            return Product.objects.filter(
                category_id__in=sub_ids,
                is_published=True
            )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['category'] = self.category
        ctx['subcategories'] = Category.objects.filter(
            parent=self.category, is_published=True
        )
        return ctx


class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product.html'
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['related_products'] = Product.objects.filter(
            category=self.object.category,
            is_published=True
        ).exclude(id=self.object.id)[:4]
        return ctx


class SearchView(ListView):
    template_name = 'catalog/search.html'
    model = Product
    paginate_by = 24

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        if query:
            return Product.objects.filter(
                name__icontains=query,
                is_published=True
            ) | Product.objects.filter(
                description__icontains=query,
                is_published=True
            )
        return Product.objects.none()

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['query'] = self.request.GET.get('q', '')
        return ctx