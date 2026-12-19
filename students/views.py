from django.shortcuts import render
from .models import Notice

def home(request):
    updates = Notice.objects.filter(category='update').order_by('-created_at')
    homeworks = Notice.objects.filter(category='homework').order_by('-created_at')
    exams = Notice.objects.filter(category='exam').order_by('-created_at')
    vacations = Notice.objects.filter(category='vacation').order_by('-created_at')

    context = {
        'updates': updates,
        'homeworks': homeworks,
        'exams': exams,
        'vacations': vacations,
    }
    return render(request, 'home.html', context)
