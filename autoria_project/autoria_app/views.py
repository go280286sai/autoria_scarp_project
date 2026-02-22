from django.shortcuts import render
from django.views.generic import View
from .forms import AutoriaForm


class AutoriaView(View):
    form = AutoriaForm()

    def get(self, request):
        return render(request, 'index.html', {'form': self.form})

    def post(self, request):
        form = AutoriaForm(request.POST, request.FILES)
        print(request.FILES)
        if form.is_valid():
            file_url = form.save()
            print(file_url)
        return render(request, 'index.html', {'form': self.form})
