from django.db import models
from django.utils.text import slugify
from django.urls import reverse


class Category(models.Model):
    name = models.CharField('Название', max_length=200)
    slug = models.SlugField('URL', unique=True, blank=True)
    parent = models.ForeignKey(
        'self', on_delete=models.CASCADE,
        null=True, blank=True,
        verbose_name='Родительская категория',
        related_name='children'
    )
    image = models.ImageField('Изображение', upload_to='categories/', blank=True, null=True)
    description = models.TextField('Описание', blank=True)
    order = models.IntegerField('Порядок', default=0)
    is_published = models.BooleanField('Опубликовано', default=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('catalog:category', kwargs={'slug': self.slug})


class Product(models.Model):
    UNIT_CHOICES = [
        ('шт', 'штука'),
        ('м2', 'м²'),
        ('м3', 'м³'),
        ('м.п.', 'метр погонный'),
        ('кг', 'килограмм'),
        ('уп', 'упаковка'),
        ('лист', 'лист'),
    ]

    name = models.CharField('Название', max_length=300)
    slug = models.SlugField('URL', unique=True, blank=True)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE,
        verbose_name='Категория',
        related_name='products'
    )
    description = models.TextField('Описание', blank=True)
    characteristics = models.JSONField('Характеристики', default=dict, blank=True)
    price = models.DecimalField('Цена', max_digits=12, decimal_places=2, null=True, blank=True)
    unit = models.CharField('Единица измерения', max_length=10, choices=UNIT_CHOICES, default='шт')
    image = models.ImageField('Главное фото', upload_to='products/', blank=True, null=True)
    is_published = models.BooleanField('Опубликовано', default=True)
    is_popular = models.BooleanField('Популярный', default=False)
    in_stock = models.BooleanField('В наличии', default=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('catalog:product', kwargs={'slug': self.slug})


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE,
        verbose_name='Товар',
        related_name='images'
    )
    image = models.ImageField('Изображение', upload_to='products/gallery/')
    order = models.IntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Изображение товара'
        verbose_name_plural = 'Изображения товаров'
        ordering = ['order']
