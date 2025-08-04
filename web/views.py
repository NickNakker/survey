from django.shortcuts import render, redirect
from django.conf import settings
from django.core.files.storage import default_storage
from .forms import APECSurveyForm, APECSurveyForm_ru
from collections import OrderedDict

def get_labeled_data(form):
    labeled_data = OrderedDict()
    for field_name, value in form.cleaned_data.items():
        field = form.fields.get(field_name)
        if field:
            label = field.label
            labeled_data[label] = value
    return labeled_data

def survey_view(request):
    if request.method == 'POST':
        form = APECSurveyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('survey')
    else:
        form = APECSurveyForm()
    return render(request, 'web/form.html', {'form': form})




def survey_view_ru(request):
    if request.method == 'POST':
        form = APECSurveyForm_ru(request.POST)
        if form.is_valid():
            form.save()
            return redirect('survey_ru')
    else:
        form = APECSurveyForm_ru()
    return render(request, 'web/form_ru.html', {'form': form})
