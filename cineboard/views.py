from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView
from .models import Film
from .forms import RegisterForm, FilmForm




def register_view(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('film_list')
    return render(request, 'cineboard/register.html', {'form': form})


def login_view(request):
    form = AuthenticationForm(data=request.POST or None)
    if form.is_valid():
        login(request, form.get_user())
        return redirect('film_list')
    return render(request, 'cineboard/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('film_list')




class FilmListView(ListView):
    model = Film
    template_name = 'cineboard/film_list.html'
    context_object_name = 'films'

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        qs = Film.objects.all()
        if query:
            qs = qs.filter(title__icontains=query)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context




class FilmDetailView(DetailView):
    model = Film
    template_name = 'cineboard/film_detail.html'
    context_object_name = 'film'


# ===== CRUD =====

@login_required
def film_create(request):
    form = FilmForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        film = form.save(commit=False)
        film.author = request.user
        film.save()
        return redirect('film_detail', pk=film.pk)
    return render(request, 'cineboard/film_form.html', {
        'form': form,
        'title': 'Добавить фильм'
    })


@login_required
def film_edit(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if film.author != request.user:
        return redirect('film_list')
    form = FilmForm(request.POST or None, request.FILES or None, instance=film)
    if form.is_valid():
        form.save()
        return redirect('film_detail', pk=film.pk)
    return render(request, 'cineboard/film_form.html', {
        'form': form,
        'title': 'Редактировать фильм'
    })


@login_required
def film_delete(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if film.author != request.user:
        return redirect('film_list')
    if request.method == 'POST':
        film.delete()
        return redirect('film_list')
    return render(request, 'cineboard/film_confirm_delete.html', {'film': film})
