from urllib.parse import quote
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import (
    Notice, Leadership, TourPhoto, FeeStructure, StaffMember,
    SchoolRoutine, AdmissionInquiry, Student, StudentFeeRecord, ExamResult, SubjectMark
)

def home(request):
    if request.method == 'POST':
        action = request.POST.get('action')

        # Public Action: Any parent can submit an admission inquiry
        if action == 'submit_inquiry':
            AdmissionInquiry.objects.create(
                student_name=request.POST.get('student_name', ''),
                parent_name=request.POST.get('parent_name', ''),
                phone=request.POST.get('phone', ''),
                applying_for_class=request.POST.get('applying_for_class', ''),
                village_or_address=request.POST.get('village_or_address', ''),
                message=request.POST.get('message', '')
            )
            messages.success(request, "Admission inquiry submitted! Our school office will call you shortly.")
            return redirect('home')

        # Staff-Only Actions
        if request.user.is_authenticated and request.user.is_staff:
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

            elif action == 'save_routine':
                routine_obj, _ = SchoolRoutine.objects.get_or_create(id=1)
                routine_obj.assembly_steps = request.POST.get('assembly_steps', routine_obj.assembly_steps)
                routine_obj.weekly_focus = request.POST.get('weekly_focus', routine_obj.weekly_focus)
                routine_obj.school_timings = request.POST.get('school_timings', routine_obj.school_timings)
                routine_obj.save()
                messages.success(request, "Morning Assembly & Routine updated!")
                return redirect('home')

            elif action == 'add_gallery':
                images = request.FILES.getlist('images')
                album_name = request.POST.get('album', '').strip() or 'Campus & Events'
                base_title = request.POST.get('title', '').strip() or album_name

                if images:
                    for idx, img in enumerate(images, start=1):
                        photo_title = f"{base_title} #{idx}" if len(images) > 1 else base_title
                        TourPhoto.objects.create(
                            album=album_name,
                            title=photo_title,
                            image=img
                        )
                    messages.success(request, f"{len(images)} photo(s) uploaded to '{album_name}'!")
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

            elif action == 'add_staff':
                order_val = request.POST.get('display_order')
                StaffMember.objects.create(
                    name=request.POST.get('name', ''),
                    designation=request.POST.get('designation', ''),
                    qualification=request.POST.get('qualification', ''),
                    subject=request.POST.get('subject', ''),
                    experience=request.POST.get('experience', ''),
                    photo=request.FILES.get('photo'),
                    display_order=int(order_val) if order_val and order_val.isdigit() else 10
                )
                messages.success(request, "Faculty member added!")
                return redirect('home')

            elif action == 'delete_staff':
                member = get_object_or_404(StaffMember, id=request.POST.get('item_id'))
                if member.photo:
                    member.photo.delete(save=False)
                member.delete()
                messages.success(request, "Faculty member removed.")
                return redirect('home')

            elif action == 'update_inquiry_status':
                inq = get_object_or_404(AdmissionInquiry, id=request.POST.get('item_id'))
                inq.status = request.POST.get('status', inq.status)
                inq.save()
                messages.success(request, f"Updated status for {inq.student_name}.")
                return redirect('home')

            elif action == 'delete_inquiry':
                inq = get_object_or_404(AdmissionInquiry, id=request.POST.get('item_id'))
                inq.delete()
                messages.success(request, "Inquiry deleted.")
                return redirect('home')

            elif action == 'add_student':
                Student.objects.create(
                    admission_no=request.POST.get('admission_no', '').strip(),
                    name=request.POST.get('name', '').strip(),
                    father_name=request.POST.get('father_name', '').strip(),
                    student_class=request.POST.get('student_class', ''),
                    roll_no=request.POST.get('roll_no', '').strip(),
                    dob=request.POST.get('dob', ''),
                    phone=request.POST.get('phone', '').strip(),
                    address=request.POST.get('address', '').strip(),
                    photo=request.FILES.get('photo')
                )
                messages.success(request, "Student registered! They can now log in via Student Login.")
                return redirect('home')

            elif action == 'add_student_fee':
                student_obj = get_object_or_404(Student, id=request.POST.get('student_id'))
                total_amt = float(request.POST.get('total_amount') or 0)
                paid_amt = float(request.POST.get('paid_amount') or 0)
                status_val = 'paid' if paid_amt >= total_amt else ('partial' if paid_amt > 0 else 'due')
                StudentFeeRecord.objects.create(
                    student=student_obj,
                    title=request.POST.get('title', ''),
                    total_amount=total_amt,
                    paid_amount=paid_amt,
                    due_date=request.POST.get('due_date') or None,
                    status=status_val,
                    reminder_note=request.POST.get('reminder_note', '')
                )
                messages.success(request, f"Fee record added for {student_obj.name}!")
                return redirect('home')

            elif action == 'add_exam_result':
                student_obj = get_object_or_404(Student, id=request.POST.get('student_id'))
                exam_res = ExamResult.objects.create(
                    student=student_obj,
                    exam_name=request.POST.get('exam_name', 'Annual Exam 2026'),
                    session=request.POST.get('session', '2026-27'),
                    discipline_grade=request.POST.get('discipline_grade', 'A'),
                    drawing_grade=request.POST.get('drawing_grade', 'A'),
                    gk_oral_grade=request.POST.get('gk_oral_grade', 'A'),
                    attendance_days=request.POST.get('attendance_days', ''),
                    teacher_remarks=request.POST.get('teacher_remarks', 'Keep up the good work!')
                )
                subjects = request.POST.getlist('subject_name[]')
                max_marks_list = request.POST.getlist('max_marks[]')
                obtained_list = request.POST.getlist('marks_obtained[]')

                for subj, m_max, m_obt in zip(subjects, max_marks_list, obtained_list):
                    if subj.strip() and m_obt.strip():
                        SubjectMark.objects.create(
                            result=exam_res,
                            subject_name=subj.strip(),
                            max_marks=int(m_max) if m_max.isdigit() else 100,
                            marks_obtained=int(m_obt)
                        )
                messages.success(request, f"Result published for {student_obj.name} ({exam_res.percentage}% - Grade {exam_res.grade})!")
                return redirect('marksheet_view', result_id=exam_res.id)

    context = {
        'updates': Notice.objects.filter(category='update').order_by('-created_at'),
        'homeworks': Notice.objects.filter(category='homework').order_by('-created_at'),
        'exams': Notice.objects.filter(category='exam').order_by('-created_at'),
        'vacations': Notice.objects.filter(category='vacation').order_by('-created_at'),
        'leadership': Leadership.objects.all(),
        'gallery': TourPhoto.objects.all().order_by('-uploaded_at'),
        'albums': TourPhoto.objects.values_list('album', flat=True).distinct(),
        'fees': FeeStructure.objects.all(),
        'staff_members': StaffMember.objects.all(),
        'routine': SchoolRoutine.objects.get_or_create(id=1)[0],
        'inquiries': AdmissionInquiry.objects.all() if (request.user.is_authenticated and request.user.is_staff) else [],
        'students': Student.objects.all().order_by('student_class', 'roll_no') if (request.user.is_authenticated and request.user.is_staff) else [],
        'recent_results': ExamResult.objects.all().order_by('-published_at')[:15] if (request.user.is_authenticated and request.user.is_staff) else [],
    }
    return render(request, 'home.html', context)


def student_login(request):
    if request.method == 'POST':
        adm_no = request.POST.get('admission_no', '').strip()
        dob = request.POST.get('dob', '').strip()
        student = Student.objects.filter(admission_no__iexact=adm_no, dob=dob).first()
        if student:
            request.session['student_id'] = student.id
            return redirect('student_portal')
        messages.error(request, "Invalid Admission Number or Date of Birth.")
    return render(request, 'student_login.html')


def student_logout(request):
    request.session.pop('student_id', None)
    return redirect('home')


def student_portal(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('student_login')
    student = get_object_or_404(Student, id=student_id)

    fee_records = student.fee_records.all().order_by('-updated_at')
    total_due = sum(f.balance_due for f in fee_records)
    results = student.results.all().order_by('-published_at')

    all_hw = Notice.objects.filter(category='homework').order_by('-created_at')
    class_hw = [
        hw for hw in all_hw
        if not hw.student_class
        or 'all' in hw.student_class.lower()
        or student.student_class.lower() in hw.student_class.lower()
    ]

    return render(request, 'student_portal.html', {
        'student': student,
        'fee_records': fee_records,
        'total_due': total_due,
        'results': results,
        'homeworks': class_hw,
    })


def marksheet_view(request, result_id):
    result = get_object_or_404(ExamResult, id=result_id)
    is_owner = request.session.get('student_id') == result.student.id
    is_staff = request.user.is_authenticated and request.user.is_staff
    if not (is_owner or is_staff):
        return redirect('student_login')

    clean_phone = ''.join(filter(str.isdigit, result.student.phone))
    if len(clean_phone) == 10:
        clean_phone = '91' + clean_phone
    wa_text = (
        f"*Diamond Public School, Jalalpur*\n"
        f"Result Card: *{result.exam_name} ({result.session})*\n"
        f"Student: *{result.student.name}* ({result.student.student_class}, Roll: {result.student.roll_no})\n"
        f"Total Marks: *{result.total_obtained_marks} / {result.total_max_marks}*\n"
        f"Percentage: *{result.percentage}%* | Grade: *{result.grade}*\n"
        f"Activities: Discipline ({result.discipline_grade}), Drawing ({result.drawing_grade}), GK ({result.gk_oral_grade})\n"
        f"Remarks: {result.teacher_remarks}"
    )
    whatsapp_url = f"https://whatsapp.com{clean_phone}&text={quote(wa_text)}"


    return render(request, 'marksheet.html', {
        'result': result,
        'student': result.student,
        'whatsapp_url': whatsapp_url,
    })
