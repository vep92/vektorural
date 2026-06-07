from .models import Category


def categories_processor(request):
    """Добавляет список категорий во все шаблоны"""
    main_categories = Category.objects.filter(
        parent__isnull=True, is_published=True
    ).prefetch_related('children')
    return {'main_categories': main_categories}