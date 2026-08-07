from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy

from .forms import CadastroForm


def boas_vindas(request):
    return render(request, 'webapp/index.html')


class EntrarView(LoginView):
    template_name = 'webapp/login.html'
    redirect_authenticated_user = True


def cadastro(request):
    if request.user.is_authenticated:
        return redirect('boas_vindas')

    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('boas_vindas')
    else:
        form = CadastroForm()

    return render(request, 'webapp/cadastro.html', {'form': form})


class SairView(LogoutView):
    next_page = reverse_lazy('login')
