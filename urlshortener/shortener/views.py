from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect
from django.conf import settings
from .models import URL
from .forms import URLForm

def home(request):
    form = URLForm()
    shortened_url = None
    if request.method == 'POST':
        form = URLForm(request.POST)
        if form.is_valid():
            url_obj = form.save()
            shortened_url = request.build_absolute_uri(f"/{url_obj.short_code}")
    return render(request, 'shortener/home.html', {'form': form, 'shortened_url': shortened_url})

def redirect_url(request, short_code):
    url_obj = get_object_or_404(URL, short_code=short_code)
    url_obj.click_count += 1
    url_obj.save()
    return redirect(url_obj.long_url)

def url_list(request):
    urls = URL.objects.all().order_by('-created_at')
    return render(request, 'shortener/list.html', {'urls': urls})
