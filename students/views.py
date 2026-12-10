from django.shortcuts import render
from .models import Student, Course
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
import csv
from django.http import HttpResponse
from .models import Student, Course, Attendance
from datetime import date
import calendar

def dashboard(request):
    today = date.today()

    students = Student.objects.filter(is_active=True)

    records = Attendance.objects.filter(date=today)

    attendance_status = {
        record.student_id: record.status
        for record in records
    }

    attendance_students = []

    for student in students:
        status = attendance_status.get(
            student.id, 'Not Marked'
        )

        attendance_students.append({
            'student': student,
            'status': status
        })

    context = {
        'total_students': Student.objects.count(),
        'active_students': students.count(),
        'inactive_students': Student.objects.filter(is_active=False).count(),
        'total_courses': Course.objects.count(),

        'attendance_students': attendance_students,
        'present_count': list(attendance_status.values()).count('Present'),
        'absent_count': list(attendance_status.values()).count('Absent'),
        'leave_count': list(attendance_status.values()).count('Leave'),
    }

    return render(request, 'students/dashboard.html', context)
    
def add_student(request):
    courses = Course.objects.all()

    if request.method == 'POST':
        Student.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            gender=request.POST.get('gender'),
            password=request.POST.get('password'),
            profile_picture=request.FILES.get('profile_picture'),
            address=request.POST.get('address'),
            course_id=request.POST.get('course')
        )

        return redirect('view_students')

    return render(request, 'students/add_student.html', {
        'courses': courses
    })

    

    
def view_students(request):
    search = request.GET.get('search', '')
    course_id = request.GET.get('course', '')
    status = request.GET.get('status', '')

    students = Student.objects.all().order_by('-id')
    courses = Course.objects.all()

    # Search by name or email
    if search:
        from django.db.models import Q
        students = students.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(email__icontains=search)
        )

    # Filter by course
    if course_id:
        students = students.filter(course_id=course_id)

    # Filter by status
    if status == 'active':
        students = students.filter(is_active=True)
    elif status == 'inactive':
        students = students.filter(is_active=False)

    # Pagination: 10 students per page
    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'students': page_obj,
        'page_obj': page_obj,
        'search': search,
        'courses': courses,
        'selected_course': course_id,
        'selected_status': status,
    }

    return render(request, 'students/view_students.html', context)




def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    courses = Course.objects.all()

    if request.method == 'POST':
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.email = request.POST.get('email')
        student.gender = request.POST.get('gender')
        student.address = request.POST.get('address')

        course_id = request.POST.get('course')

        if course_id:
            student.course_id = course_id
        else:
            student.course = None

        if request.FILES.get('profile_picture'):
            student.profile_picture = request.FILES.get('profile_picture')
        student.is_active = request.POST.get('is_active') == 'True'

        student.save()

        return redirect('view_students')

    return render(request, 'students/edit_student.html', {
        'student': student,
        'courses': courses
    })


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('view_students')

    return redirect('view_students')
def manage_courses(request):
    if request.method == 'POST':
        course_name = request.POST.get('course_name')
        description = request.POST.get('description')

        Course.objects.create(
            course_name=course_name,
            description=description
        )

        return redirect('manage_courses')

    courses = Course.objects.all().order_by('-id')

    return render(request, 'students/manage_courses.html', {
        'courses': courses
    })


def edit_course(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':
        course.course_name = request.POST.get('course_name')
        course.description = request.POST.get('description')
        course.save()

        return redirect('manage_courses')

    return render(request, 'students/edit_course.html', {
        'course': course
    })


def delete_course(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':
        course.delete()

    return redirect('manage_courses')

def student_details(request, id):
    student = get_object_or_404(Student, id=id)

    return render(
        request,
        'students/student_details.html',
        {'student': student}
    )

def export_students(request):
    students = Student.objects.all().order_by('-id')

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students.csv"'

    writer = csv.writer(response)

    # Excel column headings
    writer.writerow([
        'ID',
        'First Name',
        'Last Name',
        'Email',
        'Gender',
        'Course',
        'Address',
        'Status',
        'Created At'
    ])

    # Student records
    for student in students:
        writer.writerow([
            student.id,
            student.first_name,
            student.last_name,
            student.email,
            student.gender,
            student.course.course_name if student.course else 'Not Assigned',
            student.address,
            'Active' if student.is_active else 'Inactive',
            student.created_at
        ])

    return response
def attendance(request):

    students = Student.objects.filter(is_active=True)

    if request.method == 'POST':
        selected_date = request.POST.get('date')

        for student in students:
            status = request.POST.get(
                f'attendance_{student.id}'
            )

            if status:
                Attendance.objects.update_or_create(
                    student=student,
                    date=selected_date,
                    defaults={'status': status}
                )

        return redirect(f'/attendance/?date={selected_date}')

    selected_date = request.GET.get(
        'date',
        date.today().isoformat()
    )

    records = Attendance.objects.filter(date=selected_date)

    attendance_status = {
        record.student_id: record.status
        for record in records
    }

    for student in students:
        student.attendance_status = attendance_status.get(
            student.id, ''
        )

    return render(
        request,
        'students/attendance.html',
        {
            'students': students,
            'selected_date': selected_date,
        }
    )
def attendance_report(request):
    selected_date = request.GET.get(
        'date',
        date.today().isoformat()
    )

    records = Attendance.objects.filter(date=selected_date)

    total_students = Student.objects.filter(is_active=True).count()

    present_count = records.filter(status='Present').count()
    absent_count = records.filter(status='Absent').count()
    leave_count = records.filter(status='Leave').count()

    marked_count = present_count + absent_count + leave_count

    if marked_count > 0:
        attendance_percentage = round(
            (present_count / marked_count) * 100, 2
        )
    else:
        attendance_percentage = 0

    context = {
        'selected_date': selected_date,
        'total_students': total_students,
        'present_count': present_count,
        'absent_count': absent_count,
        'leave_count': leave_count,
        'attendance_percentage': attendance_percentage,
    }

    return render(
        request,
        'students/attendance_report.html',
        context
    )
def student_monthly_report(request):
    students = Student.objects.filter(is_active=True)

    student_id = request.GET.get('student')
    selected_month = request.GET.get('month', date.today().month)
    selected_year = request.GET.get('year', date.today().year)

    context = {
        'students': students,
        'selected_month': int(selected_month),
        'selected_year': int(selected_year),
    }

    if student_id:
        student = get_object_or_404(Student, id=student_id)

        days_in_month = calendar.monthrange(
            int(selected_year),
            int(selected_month)
        )[1]

        attendance_records = Attendance.objects.filter(
            student=student,
            date__year=int(selected_year),
            date__month=int(selected_month)
        )

        attendance_dict = {
            record.date.day: record.status
            for record in attendance_records
        }

        daily_report = []

        for day in range(1, days_in_month + 1):
            daily_report.append({
                'day': day,
                'status': attendance_dict.get(day, 'Not Marked')
            })

        present_count = sum(
            1 for status in attendance_dict.values()
            if status == 'Present'
        )
        absent_count = sum(
            1 for status in attendance_dict.values()
            if status == 'Absent'
        )
        leave_count = sum(
            1 for status in attendance_dict.values()
            if status == 'Leave'
        )

        marked_count = present_count + absent_count + leave_count

        percentage = round(
            (present_count / marked_count) * 100, 2
        ) if marked_count else 0

        context.update({
            'student': student,
            'daily_report': daily_report,
            'present_count': present_count,
            'absent_count': absent_count,
            'leave_count': leave_count,
            'percentage': percentage,
        })

    return render(
        request,
        'students/student_monthly_report.html',
        context
    )


    
 
