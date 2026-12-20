from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Notice, Leadership, TourPhoto, FeeStructure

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

        elif action == 'delete_notice':
            notice = get_object_or_404(Notice, id=request.POST.get('item_id'))
            notice.delete()
            messages.success(request, "Post deleted.")
            return redirect('home')

        elif action == 'add_gallery':
            if request.FILES.get('image'):
                TourPhoto.objects.create(
                    album=request.POST.get('album', 'Campus & Events'),
                    title=request.POST.get('title', 'School Tour'),
                    image=request.FILES.get('image')
                )
                messages.success(request, "Tour photo uploaded!")
            return redirect('home')

        elif action == 'delete_gallery':
            pic = get_object_or_404(TourPhoto, id=request.POST.get('item_id'))
            pic.delete()
            messages.success(request, "Gallery photo deleted.")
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

        elif action == 'delete_leadership':
            leader = get_object_or_404(Leadership, id=request.POST.get('item_id'))
            leader.delete()
            messages.success(request, "Leadership profile removed.")
            return redirect('home')

        elif action == 'add_fee':
            is_free = request.POST.get('is_free_admission') == 'on'
            FeeStructure.objects.create(
                class_group=request.POST.get('class_group', ''),
                tuition_fee=request.POST.get('tuition_fee', ''),
                is_free_admission=is_free,
                admission_fee='FREE' if is_free else request.POST.get('admission_fee', ''),
                registration_fee=request.POST.get('registration_fee', ''),
                transport_fee=request.POST.get('transport_fee', ''),
                extra_charge_name=request.POST.get('extra_charge_name', ''),
                extra_charge_amount=request.POST.get('extra_charge_amount', ''),
                notes=request.POST.get('notes', '')
            )
            messages.success(request, "Class fee structure added!")
            return redirect('home')


        elif action == 'delete_fee':
            fee = get_object_or_404(FeeStructure, id=request.POST.get('item_id'))
            fee.delete()
            messages.success(request, "Fee tier removed.")
            return redirect('home')

    context = {
        'updates': Notice.objects.filter(category='update').order_by('-created_at'),
        'homeworks': Notice.objects.filter(category='homework').order_by('-created_at'),
        'exams': Notice.objects.filter(category='exam').order_by('-created_at'),
        'vacations': Notice.objects.filter(category='vacation').order_by('-created_at'),
        'leadership': Leadership.objects.all(),
        'gallery': TourPhoto.objects.all().order_by('-uploaded_at'),
        'fees': FeeStructure.objects.all(),
    }
    return render(request, 'home.html', context)
