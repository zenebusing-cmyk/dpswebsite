from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Notice, Leadership, TourPhoto

def home(request):
    if request.method == 'POST' and request.user.is_authenticated and request.user.is_staff:
        action = request.POST.get('action')

        if action == 'add_notice':
            Notice.objects.create(
                category=request.POST.get('category', 'homework'),
                title=request.POST.get('title', 'Homework Assignment'),
                subject=request.POST.get('subject', ''),
                student_class=request.POST.get('student_class', ''),
                description=request.POST.get('description', ''),
                attachment=request.FILES.get('attachment')
            )
            messages.success(request, "Published successfully!")
            return redirect('home')

        elif action == 'add_gallery':
            if request.FILES.get('image'):
                TourPhoto.objects.create(
                    title=request.POST.get('title', 'School Tour'),
                    image=request.FILES.get('image')
                )
                messages.success(request, "Tour photo uploaded!")
            return redirect('home')

        elif action == 'save_leadership':
            role = request.POST.get('role')
            leader, _ = Leadership.objects.get_or_create(role=role)
            leader.name = request.POST.get('name', leader.name)
            leader.qualification = request.POST.get('qualification', leader.qualification)
            leader.message = request.POST.get('message', leader.message)
            if request.FILES.get('photo'):
                leader.photo = request.FILES.get('photo')
            leader.save()
            messages.success(request, f"{role} profile updated!")
            return redirect('home')

    context = {
        'updates': Notice.objects.filter(category='update').order_by('-created_at'),
        'homeworks': Notice.objects.filter(category='homework').order_by('-created_at'),
        'exams': Notice.objects.filter(category='exam').order_by('-created_at'),
        'vacations': Notice.objects.filter(category='vacation').order_by('-created_at'),
        'leadership': Leadership.objects.all(),
        'gallery': TourPhoto.objects.all().order_by('-uploaded_at'),
    }
    return render(request, 'home.html', context)
