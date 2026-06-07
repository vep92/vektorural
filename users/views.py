from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from .forms import CompanyRegistrationForm

class CompanyRegisterView(CreateView):
    form_class = CompanyRegistrationForm
    template_name = 'account/signup.html'
    success_url = reverse_lazy('account_login')
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Регистрация юрлица'
        return ctx