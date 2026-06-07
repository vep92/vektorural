from django.db import models
from django.contrib.auth.models import User


class CompanyProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='company_profile')
    company_name = models.CharField('Название компании', max_length=300)
    inn = models.CharField('ИНН', max_length=12)
    phone = models.CharField('Телефон', max_length=20)
    is_verified = models.BooleanField('Подтверждён', default=False)
    created_at = models.DateTimeField('Дата регистрации', auto_now_add=True)

    class Meta:
        verbose_name = 'Профиль компании'
        verbose_name_plural = 'Профили компаний'

    def __str__(self):
        return f'{self.company_name} ({self.inn})'