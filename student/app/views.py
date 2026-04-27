from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from .models import Student
import pandas as pd
from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q


def login_view(request):   
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)

        if user is None:
            return render(request, "login.html")
        else:
            auth_login(request, user)
            return redirect("dashboard")  

    return render(request, "login.html")


def logout_view(request):
    auth_logout(request)
    return redirect("login")

@login_required(login_url="login")
def dashboard(request):

    query = request.GET.get("q", "").strip()

    students_qs = Student.objects.all().order_by("student_id")

    if query:
        students_qs = students_qs.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query) |
            Q(mobile__icontains=query) |
            Q(student_id__icontains=query) |
            Q(present_class__icontains=query)
        )

    all_students = Student.objects.all()

    total_students = all_students.count()
    class_8th = all_students.filter(present_class__iexact='8th').count()
    class_9th = all_students.filter(present_class__iexact='9th').count()
    class_10th = all_students.filter(present_class__iexact='10th').count()
    class_11th = all_students.filter(present_class__iexact='11th').count()
    class_12th = all_students.filter(present_class__iexact='12th').count()
    class_11th_neet = all_students.filter(present_class__iexact='11th_neet').count()
    class_12th_neet = all_students.filter(present_class__iexact='12th_neet').count()


    paginator = Paginator(students_qs, 50)
    page_number = request.GET.get("page", 1)

    try:
        students = paginator.page(page_number)
    except PageNotAnInteger:
        students = paginator.page(1)
    except EmptyPage:
        students = paginator.page(paginator.num_pages)

    context = {
        "students": students,
        "query": query,  
        "total_students": total_students,
        "class_8th": class_8th,
        "class_9th": class_9th,
        "class_10th": class_10th,
        "class_11th": class_11th,
        "class_12th": class_12th,
        "class_11th_neet": class_11th_neet,
        "class_12th_neet": class_12th_neet,
    }

    return render(request, "dashboard.html", context)


@login_required(login_url="login")
def form(request):
    if request.method == 'POST':
        data = request.POST
        
        student_id = data.get('student_id')
        first_name = data.get('first_name')
        last_name = data.get('last_name')
        dob = data.get('dob')
        age = data.get('age')
        gender = data.get('gender')
        email = data.get('email')
        mobile = data.get('mobile')
        present_class = data.get('present_class')
        blood_group = data.get('blood_group')
        previous_class = data.get("previous_class")
        previous_school = data.get("previous_school")
        board = data.get("board")
        admission_date = data.get('admission_date')
        total_fees = data.get('total_fees')
        paid_fees = data.get('paid_fees')
        remaining_fees = data.get('remaining_fees')
        payment_mode = data.get("payment_mode")
        fee_status = data.get('fee_status')
        current_address = data.get('current_address')
        permanent_address = data.get('permanent_address')
        previous_marks = data.get('previous_marks')
        
        previous_marksheet = request.FILES.get('previous_marksheet') 
        profile_image = request.FILES.get('profile_image')
        signature = request.FILES.get('signature')
        aadhaar_card = request.FILES.get('aadhaar_card')
        other_documents = request.FILES.get('other_documents')
     
        Student.objects.create(
            student_id=student_id,
            first_name=first_name,
            last_name=last_name,
            dob=dob,
            age=age,
            gender=gender,
            email=email,
            mobile=mobile,
            present_class=present_class,
            blood_group=blood_group,
            previous_class=previous_class,
            previous_school=previous_school,
            board=board,
            admission_date=admission_date,
            total_fees=total_fees,
            paid_fees=paid_fees,
            remaining_fees=remaining_fees,
            payment_mode=payment_mode,
            fee_status=fee_status,
            current_address=current_address,
            permanent_address=permanent_address,
            previous_marks=previous_marks,
            previous_marksheet=previous_marksheet,
            profile_image=profile_image,
            signature=signature,
            aadhaar_card=aadhaar_card,
            other_documents=other_documents
        )
        
        return redirect('dashboard')

    return render(request, "form.html")



@login_required(login_url="login")
def excel_import(request):
    if request.method == "POST":
        excel_file = request.FILES.get("excel_file")
        
        if not excel_file:
            messages.error(request, "Please upload an Excel file")
            return redirect("excel_import")
        
        try:
            df = pd.read_excel(excel_file)
            
            success_count = 0
            error_count = 0
            duplicate_count = 0
            errors = []
            
            for index, row in df.iterrows():
                try:
                    email = str(row["email"]).strip()
                
                    if Student.objects.filter(email=email).exists():
                        duplicate_count += 1
                        errors.append(f"Row {index+2}: Email '{email}' already exists in database")
                        continue  
                    
                    present_class_raw = str(row["present_class"]).strip().lower()
                    
                    if present_class_raw in ["11th + neet", "11th+neet", "11th neet", "11thneet"]:
                        present_class = "11th_neet"
                    elif present_class_raw in ["12th + neet", "12th+neet", "12th neet", "12thneet"]:
                        present_class = "12th_neet"
                    else:
                        present_class = str(row["present_class"]).strip()
                    
                    Student.objects.create(
                        student_id=int(row["student_id"]),
                        first_name=str(row["first_name"]).strip(),
                        last_name=str(row["last_name"]).strip(),
                        dob=pd.to_datetime(row["dob"]).date(),
                        age=int(row["age"]),
                        gender=str(row["gender"]).strip().lower(),
                        email=email,
                        mobile=str(row["mobile"]).strip(),
                        present_class=present_class, 
                        blood_group=str(row.get("blood_group", "")).strip(),
                        admission_date=pd.to_datetime(row["admission_date"]).date(),
                        total_fees=int(row["total_fees"]),
                        paid_fees=int(row["paid_fees"]),
                        remaining_fees=int(row["remaining_fees"]),
                        payment_mode=str(row.get("payment_mode", "")).strip(),
                        fee_status=str(row.get("fee_status", "partial")).strip(),
                        current_address=str(row["current_address"]).strip(),
                        permanent_address=str(row.get("permanent_address", row["current_address"])).strip(),
                        previous_class=str(row["previous_class"]).strip(),
                        previous_marks=float(row["previous_marks"]),
                        previous_school=str(row["previous_school"]).strip(),
                        board=str(row.get("board", "")).strip(),
                    )
                    
                    success_count += 1
                    
                except KeyError as e:
                    errors.append(f"Row {index+2}: Missing column {str(e)}")
                    error_count += 1
                    
                except ValueError as e:
                    errors.append(f"Row {index+2}: Invalid data - {str(e)}")
                    error_count += 1
                    
                except Exception as e:
                    errors.append(f"Row {index+2}: {str(e)}")
                    error_count += 1
            
            if success_count > 0:
                messages.success(request, f"{success_count} students imported successfully!")
            
            if duplicate_count > 0:
                messages.warning(request, f"{duplicate_count} students skipped (already exist in database)")
            
            if error_count > 0:
                messages.warning(request, f"{error_count} students failed due to errors")
                
                for error in errors[:10]:
                    messages.error(request, error)
                
                if len(errors) > 10:
                    messages.info(request, f"... and {len(errors) - 10} more errors")
            
            return redirect("dashboard")
            
        except FileNotFoundError:
            messages.error(request, " Error: File not found")
            return redirect("excel_import")
            
        except pd.errors.EmptyDataError:
            messages.error(request, " Error: Excel file is empty")
            return redirect("excel_import")
            
        except pd.errors.ParserError:
            messages.error(request, " Error: Unable to parse Excel file. Please check file format")
            return redirect("excel_import")
            
        except Exception as e:
            messages.error(request, f" Error: {str(e)}")
            return redirect("excel_import")
    
    return render(request, "excel_import.html")




@login_required(login_url="login")
def update_student(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)
    
    if request.method == 'POST':
        try:
            data = request.POST
            student.first_name = data.get('first_name')
            student.last_name = data.get('last_name')
            student.dob = data.get('dob')
            student.age = data.get('age')
            student.gender = data.get('gender')
            student.email = data.get('email')
            student.mobile = data.get('mobile')
            student.present_class = data.get('present_class')
            student.blood_group = data.get('blood_group')
            student.previous_class = data.get('previous_class')
            student.previous_school = data.get('previous_school')
            student.previous_marks = data.get('previous_marks')
            student.board = data.get('board')           
            student.admission_date = data.get('admission_date')
            student.total_fees = data.get('total_fees')
            student.paid_fees = data.get('paid_fees')
            student.remaining_fees = data.get('remaining_fees')
            student.payment_mode = data.get('payment_mode')
            student.fee_status = data.get('fee_status')   
            student.current_address = data.get('current_address')
            student.permanent_address = data.get('permanent_address')
            
            if request.FILES.get('profile_image'):
                student.profile_image = request.FILES.get('profile_image')
            if request.FILES.get('previous_marksheet'):
                student.previous_marksheet = request.FILES.get('previous_marksheet')
            if request.FILES.get('signature'):
                student.signature = request.FILES.get('signature')
            if request.FILES.get('aadhaar_card'):
                student.aadhaar_card = request.FILES.get('aadhaar_card')
            if request.FILES.get('other_documents'):
                student.other_documents = request.FILES.get('other_documents')
            student.save()
            
            messages.success(request, f" Student {student.first_name} {student.last_name} updated successfully!")
            return redirect('dashboard')
            
        except Exception as e:
            messages.error(request, f"Error updating student: {str(e)}")
            return redirect('update_student', student_id=student_id)
    
    context = {
        'student': student
    }
    return render(request, "update.html", context)


@login_required(login_url="login")
def delete_student(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)
    student.delete()
    messages.success(request, "Student deleted successfully!")
    return redirect("dashboard")


@login_required(login_url="login")
def download_form(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)
    return render(request, "download.html", {"student": student})