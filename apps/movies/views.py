from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from .models import RegistroClinico, TipoHerida
from .forms import RegistroClinicoForm, LoginForm

def log_in(request):
    form = LoginForm(request.POST or None)
    context = {'message': None, 'form': form}
    if request.POST and form.is_valid():
        user = authenticate(**form.cleaned_data)
        if user is not None:
            if user.is_active:
                login(request, user)
                return redirect('movies:home')
            else:
                context['message'] = 'El usuario ha sido desactivado'
        else:
            context['message'] = 'Usuario o contraseña incorrecta'
    return render(request, 'movies/login.html', context)

@login_required
def log_out(request):
    logout(request)
    return redirect('movies:log-in')

@login_required
def movie_list(request):
    registros = RegistroClinico.objects.all()
    return render(request, 'movies/index.html', {'registros': registros})

@login_required
def movie_detail(request, pk):
    try:
        registro = RegistroClinico.objects.get(pk=pk)
    except RegistroClinico.DoesNotExist:
        raise Http404("Este registro clínico no existe")
    return render(request, 'movies/detail.html', {'registro': registro})

@login_required
def movie_create(request, **kwargs):
    form = RegistroClinicoForm(request.POST or None, request.FILES or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('movies:home')
    return render(request, 'movies/form.html', {'form': form})

@login_required
def movie_update(request, **kwargs):
    registro = RegistroClinico.objects.get(pk=kwargs.get('pk'))
    form = RegistroClinicoForm(request.POST or None, instance=registro)
    if request.POST and form.is_valid():
        form.save()
        return redirect('movies:home')
    return render(request, 'movies/form.html', {'form': form})

@login_required
def movie_delete(request, **kwargs):
    registro = RegistroClinico.objects.get(pk=kwargs.get('pk'))
    registro.delete()
    return redirect('movies:home')

@login_required
def category_list(request):
    tipos = TipoHerida.objects.all()
    return render(request, 'movies/category/category_list.html', {'tipos': tipos})