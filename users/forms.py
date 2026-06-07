from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CompanyRegistrationForm(UserCreationForm):
    company_name = forms.CharField(label='Название компании', max_length=300)
    inn = forms.CharField(label='ИНН', max_length=12)
    phone = forms.CharField(label='Телефон', max_length=20)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
            # Сохраняем доп. поля в профиле
            from .models import CompanyProfile
            CompanyProfile.objects.create(
                user=user,
                company_name=self.cleaned_data['company_name'],
                inn=self.cleaned_data['inn'],
                phone=self.cleaned_data['phone'],
                is_verified=False
            )
        return user