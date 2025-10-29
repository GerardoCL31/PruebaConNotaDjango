from django.shortcuts import render
from .forms import MovieForm

def form(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'cinemaapp/form.html', {'form': MovieForm(), 'success': True})
    else:
        form = MovieForm()
    return render(request, 'cinemaapp/form.html', {'form': form})
