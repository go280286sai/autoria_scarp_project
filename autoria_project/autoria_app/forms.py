import os

from django import forms
from django.core.exceptions import ValidationError
from django.core.files.storage.filesystem import FileSystemStorage

from django.conf import settings


class AutoriaForm(forms.Form):
    file = forms.FileField(label='Select a file', widget=forms.FileInput(attrs={
        'class': 'form-control',
        'placeholder': 'Select a file'
    }))

    def clean_file(self):
        uploaded_file = self.cleaned_data['file']
        ext = os.path.splitext(uploaded_file.name)[1].lower()
        allowed_extensions = ['.csv', '.json']
        if ext not in allowed_extensions:
            raise ValidationError(f'Недопустимый формат файла: {ext}. Разрешены: {", ".join(allowed_extensions)}')
        return uploaded_file

    def save(self):
        uploaded_file = self.cleaned_data['file']
        fs = FileSystemStorage(location=os.path.join(settings.MEDIA_ROOT, 'uploads'))
        if os.path.splitext(uploaded_file.name)[1].lower() == '.csv':
            uploaded_file.name = "cars.csv"
        else:
            uploaded_file.name = "cars.json"
        filename = fs.save(uploaded_file.name, uploaded_file)
        return fs.url(filename)
