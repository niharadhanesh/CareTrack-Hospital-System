#Hospital management django

from django.shortcuts import render,redirect,get_object_or_404
from django.http import JsonResponse,HttpResponseForbidden
from django.views.decorators.csrf import csrf_exempt
import re
from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from django.contrib import messages  
from hospital.models import Role,Manager,ManagerAuditLog,ManagerSession,SuperAdmin,SuperAdminAuditLog,SuperAdminSession,Admin,AdminAuditLog,AdminSession,Accountant,Doctor,DoctorFees
from django.contrib.auth import authenticate,logout as django_logout,login as django_login,update_session_auth_hash
from django.core.paginator import Paginator
from pytz import timezone
from django.core.validators import EmailValidator, RegexValidator
from datetime import datetime
from django.contrib.auth.hashers import check_password, make_password
from django.core.paginator import Paginator
from .models import Floor,BedGroup,BedList,Bed
from django.db.models import Q
from django.shortcuts import render,redirect,get_object_or_404
from django.http import JsonResponse,HttpResponseForbidden
from django.views.decorators.csrf import csrf_exempt
import re
from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from django.contrib import messages  
from hospital.models import Role,Manager,ManagerAuditLog,ManagerSession,SuperAdmin,SuperAdminAuditLog,SuperAdminSession,Admin,AdminAuditLog,AdminSession,Accountant,Doctor,DoctorFees,HeadNurse,Nurse,Pathologist,Patient,Pharmacist,Billing,Receptionist,Radiologist
from django.contrib.auth import authenticate,logout as django_logout,login as django_login,update_session_auth_hash
from django.core.paginator import Paginator
from pytz import timezone
from django.core.validators import EmailValidator, RegexValidator
from datetime import datetime
from django.contrib.auth.hashers import check_password, make_password
from django.core.paginator import Paginator
from .models import *
import json
from django.shortcuts import render,redirect,get_object_or_404
from decimal import Decimal, ROUND_DOWN
from django.http import JsonResponse,HttpResponseForbidden
from django.views.decorators.csrf import csrf_exempt
import re
from django.contrib import messages 
from django.contrib.auth import authenticate
from .models import LeaveType,Department,Designation,Specialist
from django.db.models import Q
from django.core.paginator import Paginator
import pandas as pd
from .models import PathologyCategory  # Adjust model import
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404    
from .models import Parameter, Unit    
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Unit
from django.shortcuts import render
from .models import PathologyCategory, Unit
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import PathologyCategory
import json
from django.views.decorators.csrf import csrf_exempt
from django.core.files.storage import default_storage
from django.core.paginator import Paginator
from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import openpyxl
from.models import Vitals
from . models import IncomeHead, ExpenseHead
from django.views.decorators.csrf import csrf_protect
from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404
from reportlab.platypus import Table, TableStyle,SimpleDocTemplate
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from datetime import timedelta
from .models import PathologyCategory
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Parameter, Unit
from django.http import HttpResponse
import json
from hospital.models import Role,Manager,ManagerAuditLog,ManagerSession,SuperAdmin,SuperAdminAuditLog,SuperAdminSession,Admin,AdminAuditLog,AdminSession,Accountant,Doctor,DoctorFees,Category,Product,Finding
from django.views.decorators.csrf import csrf_protect
from django.http import HttpResponseBadRequest
from django.utils.dateparse import parse_date
from io import BytesIO
from django.http import JsonResponse
import json
from .models import AppointmentPriority,Shift,DoctorShift,Slot
from .models import RadiologyCategory,RadiologyParameterList,RadiologyTest,RadiologyTestParameters,RadiologyUnit
from .models import RadiologyParameterList,RadiologyUnit,RadiologyCategory
from .models import Charges,ChargeType,ChargeCategory  
from django.contrib.auth.decorators import login_required
from functools import wraps
from django.core.exceptions import PermissionDenied
from hospital.models import Income,Expense
from django.core.paginator import Paginator
from datetime import datetime, timedelta
from datetime import datetime,date
from django.template.loader import render_to_string
from xhtml2pdf import pisa
import io
from django.shortcuts import get_object_or_404, redirect
from decimal import Decimal
from datetime import date, timedelta
from .models import Roster, Shift
from django.views.decorators.http import require_http_methods
from django.core.cache import cache
from django.core.files.storage import FileSystemStorage
from .models import AmbulanceCall, AmbulanceCallPayment
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from openpyxl import Workbook
from io import BytesIO
from .models import Ambulance
from django.utils import timezone
from datetime import datetime
from decimal import Decimal
from django.contrib import messages
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from dateutil.relativedelta import relativedelta
from .models import IPD, PatientDetails, BedGroup, BedList, sym_type, sym_head, Specialist, DischargedPatients
from decimal import Decimal, InvalidOperation
from datetime import datetime
from django.template.loader import render_to_string
from bs4 import BeautifulSoup
from datetime import date
from dateutil.relativedelta import relativedelta
from django.shortcuts import get_object_or_404, render
from django.utils.html import strip_tags
from .models import IPD
from django.core.exceptions import ValidationError
from .models import Staff
from .models import Staff, StaffPayroll, StaffLeaves, StaffBankAccount, StaffSocialMediaLinks, StaffDocuments, StaffDetailsHistory
from django.db import IntegrityError
from .models import Staff, StaffAttendance
from django.db.models import Max
from django.utils.timezone import now
from decimal import Decimal, ROUND_DOWN
from datetime import datetime 
import uuid
from .models import AppointmentPriority,Shift,DoctorShift,Slot,DoctorShiftDetails
from .models import Shift_Roster
from .models import AssignRoster, Roster, Staff, Floor, Department
from django.db.models.functions import Lower
from django.http import JsonResponse, Http404
from .models import AssignRoster, Staff
from django.db import transaction
from .models import Shift_Roster
from django.shortcuts import get_object_or_404
import json
from django.db.models import Prefetch
from .models import PatientDetails
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from .models import PatientDetails, Ambulance, ChargeCategory, Charges, AmbulanceCall, AmbulanceCallPayment
from django.core.exceptions import ObjectDoesNotExist
from django.shortcuts import render, redirect
from django.core.files.storage import default_storage
from django.http import JsonResponse
from .models import DeathFooterContent,RadiologyFooterContent,IPDAntenatalFindingFooterContent,PathologyFooterContent,ObstetricHistoryFooterContent,BloodBankFooterContent,AmbulanceFooterContent,DischargeCardFooterContent,OPDAntenatalFindingFooterContent
from .models import Tpa,PatientDetails,Staff,RadiologyTestBill,RadiologyTestTransactions,RadiologyTestPayment
from django.db.models import Max
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.db.models import Sum
from hospital.models import PathologyTestBill, PathologyTestTransactions, PathologyFooterContent
from django.db.models import Min, Subquery, OuterRef, F
import os
import calendar
from django.db.models import OuterRef, Subquery,F
from hospital.models import IssueItem,ItemStockList,item
from .models import birthrecord
from django.shortcuts import render, get_object_or_404, redirect
import re
from django.core.exceptions import ValidationError
from .models import deathrecord
from .models import deathrecord, Opd, IPD, PatientDetails
from hospital.models import IssueItem,ItemStockList,item
from datetime import datetime, timedelta
import calendar
from django.db.models import OuterRef, Subquery,F
from datetime import datetime, timedelta
from django.db.models import Sum
from hospital.models import IssueItem,ItemStockList,item
from datetime import datetime, timedelta
import calendar
from .models import printpaymentreciept




def index(request):
    return render(request,'index.html')

def dashboard(request):
    return render(request,'dashboard.html')


def validate_password(request):
    """AJAX endpoint to validate the password."""
    if request.method == 'POST':
        password = request.POST.get('password', '')
        if is_password_valid(password):
            return JsonResponse({'valid': True})
        else:
            return JsonResponse({'valid': False, 'message': 'Password must be at least 8 characters long, contain an uppercase letter, a number, and a special character.'})


def is_password_valid(password):
    if (len(password) >= 8 and
        re.search(r'[A-Z]', password) and  
        re.search(r'\d', password) and    
        re.search(r'[!@#$%^&*(),.?":{}|<>]', password)):  
        return True
    return False

def create_roles(request):
    roles = [
        {"name": "Super Admin", "description": "Has all permissions", "permission_level": "medium"},
        {"name": "Admin", "description": "Manages administrative tasks", "permission_level": "medium"},
        {"name": "Manager", "description": "Oversees team operations", "permission_level": "high"},
        {"name": "Doctor", "description": "Handles patient care", "permission_level": "low"},
        {"name": "Accountant", "description": "Manages financial records", "permission_level": "low"},
        {"name": "Receptionist", "description": "Handles patient scheduling and front desk tasks", "permission_level": "low"},
        {"name": "Billing", "description": "Manages billing and insurance tasks", "permission_level": "low"},
        {"name": "Radiologist", "description": "Conducts medical imaging and diagnoses", "permission_level": "low"},
        {"name": "Pathologist", "description": "Analyzes laboratory samples and diagnoses diseases", "permission_level": "low"},
        {"name": "Pharmacist", "description": "Manages medications and patient prescriptions", "permission_level": "low"},
        {"name": "Nurse", "description": "Provides direct patient care and support", "permission_level": "low"},
        {"name": "Head Nurse", "description": "Oversees nursing staff and coordinates patient care", "permission_level": "low"},
        {"name": "Patient", "description": "Receives medical care and treatment", "permission_level": "low"}

    ]

    created_roles = []
    for role_data in roles:
        role, created = Role.objects.get_or_create(name=role_data["name"], defaults=role_data)
        if created:
            created_roles.append(role.name)

    return JsonResponse({"status": "success", "created_roles": created_roles})

#signup

def signup_manager(request):
    role=Role.objects.filter(name="Manager")
    return render(request,'signup_manager.html',{'role':role})



def signup_manager_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        dob = request.POST.get('dob')

        if not dob:
            dob = None
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_manager')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_manager')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_manager')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_manager')
        
        if Manager.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_manager')
        
        if Manager.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_manager')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Manager")
        except Role.DoesNotExist:
            messages.error(request, 'Role "Manager" does not exist')
            return redirect('signup_manager')

        Manager.objects.create(
            full_name=name,
            email=email,
            contact_number=phone_number,
            password=hashed_password,
            role=role,
            date_of_birth=dob,
            username=username,
        )

        return redirect('loginpage')
    
    return render(request, 'signup_manager.html')

@csrf_exempt
def ajax_validate_fields_manager(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9]+$', 
    'Username must contain letters'
)


    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Manager.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Manager.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "username should contain letters"})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})

def signup_doctor(request):
    role=Role.objects.filter(name="Doctor")

    return render(request,'signup_doctor.html',{'role':role})

def signup_doctor_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_doctor')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_doctor')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_doctor')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_doctor')
        
        if Accountant.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_doctor')
        
        if Accountant.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_doctor')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Doctor")
        except Role.DoesNotExist:
            messages.error(request, 'Role "doctor" does not exist')
            return redirect('signup_doctor')

        Doctor.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_doctor.html')

@csrf_exempt
def ajax_validate_fields_doctor(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9]+$', 
    'Username must contain letters'
)


    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Doctor.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Doctor.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "username should contain letters"})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})





def signup_accountant(request):
    role=Role.objects.filter(name="Accountant")

    return render(request,'signup_accountant.html',{'role':role})

def signup_accountant_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_accountant')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_accountant')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_accountant')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_accountant')
        
        if Accountant.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_accountant')
        
        if Accountant.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_accountant')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Accountant")
        except Role.DoesNotExist:
            messages.error(request, 'Role "Accountant" does not exist')
            return redirect('signup_accountant')

        Accountant.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_accountant.html')

@csrf_exempt
def ajax_validate_fields_accountant(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9]+$', 
    'Username must contain letters'
)


    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Accountant.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Accountant.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "username should contain letters"})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})




def signup_admin_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_admin')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_admin')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_admin')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_admin')
        
        if Admin.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_admin')
        
        if Admin.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_admin')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Admin")
        except Role.DoesNotExist:
            messages.error(request, 'Role "Admin" does not exist')
            return redirect('signup_admin')

        Admin.objects.create(
            full_name=name,
            email=email,
            contact_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            status='Pending'
        )

        return redirect('loginpage')
    
    return render(request, 'signup_admin.html')

@csrf_exempt
def ajax_validate_fields_admin(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9]+$', 
    'Username must contain letters'
)


    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Admin.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Admin.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "username should contain letters"})

        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})



def signup_admin(request):
    role=Role.objects.filter(name="Admin")

    return render(request,'signup_admin.html',{'role':role})

def signup_superadmin_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_superadmin')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_superadmin')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_superadmin')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_superadmin')
        
        if SuperAdmin.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_superadmin')
        
        if SuperAdmin.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_superadmin')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Super Admin")
        except Role.DoesNotExist:
            messages.error(request, 'Role "Super Admin" does not exist')
            return redirect('signup_superadmin')

        SuperAdmin.objects.create(
            full_name=name,
            email=email,
            contact_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            status='Pending'
        )

        return redirect('loginpage')
    
    return render(request, 'signup_superadmin.html')

@csrf_exempt
def ajax_validate_fields_superadmin(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9]+$', 
    'Username must contain letters'
)

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if SuperAdmin.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if SuperAdmin.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "username should contain letters"})

            
        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})


def signup_superadmin(request):
    role=Role.objects.filter(name="Super Admin")

    return render(request,'signup_superadmin.html',{'role':role})

@csrf_exempt
def ajax_validate_fields(request):
    pass

def loginpage(request):
    roles = Role.objects.all()
    
    roles_display = []
    for role in roles:
        display_name = role.name
        if role.name == 'Billing':
            display_name = 'Billing Executive'
        roles_display.append({'id': role.id, 'name': display_name})
    
    return render(request, 'login.html', {'roles': roles_display})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role_id = request.POST.get('role')  


        if not username or not password or not role_id:
            messages.error(request, 'All fields are required.')
            return redirect('loginpage')

        try:
            role = Role.objects.get(id=role_id)
            print(f"Role found: {role.name}")
        except Role.DoesNotExist:
            messages.error(request, 'Invalid role.')
            return redirect('loginpage')

        user = authenticate(request, username=username, password=password, role_id=role_id)

        if user is not None:
            user.backend = 'hospital.backends.CustomAuthenticationBackend'
            django_login(request, user)  

            request.session['username'] = user.username
            request.session['role'] = user.role.name
            request.session['user_id'] = user.id

            if user.role.name == 'Admin':
                if user.status == 'Approved':
                    return redirect(dashboard_admin)
                else:
                    messages.error(request, "Your account is not approved yet. Please contact the super admin.")
                    return redirect('loginpage')


            elif user.role.name == 'Manager':
                return redirect(dashboard_manager)

            elif user.role.name == 'Super Admin':
                if user.status == 'Approved':
                    return redirect(dashboard_superadmin)
                else:
                    messages.error(request, "Your account is not approved yet. Please contact the manager.")
                    return redirect('loginpage')


            elif user.role.name == 'Doctor':
                if user.status == 'Approved':
                    return redirect(dashboard_doctor)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')

            elif user.role.name == 'Accountant':
                if user.status == 'Approved':
                    return redirect(dashboard_accountant)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')
                
            elif user.role.name == 'Billing':
                if user.status == 'Approved':
                    return redirect(dashboard_billing)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')
                
            elif user.role.name == 'Patient':
                if user.status == 'Approved':
                    return redirect(dashboard_patient)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')
                
            elif user.role.name == 'Head Nurse':
                if user.status == 'Approved':
                    return redirect(dashboard_headnurse)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')

            elif user.role.name == 'Radiologist':
                if user.status == 'Approved':
                    return redirect(dashboard_radiologist)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')

            elif user.role.name == 'Pathologist':
                if user.status == 'Approved':
                    return redirect(dashboard_pathologist)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')

            elif user.role.name == 'Nurse':
                if user.status == 'Approved':
                    return redirect(dashboard_nurse)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')

            elif user.role.name == 'Receptionist':
                if user.status == 'Approved':
                    return redirect(dashboard_receptionist)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')

            elif user.role.name == 'Pharmacist':
                if user.status == 'Approved':
                    return redirect(dashboard_pharmacist)

                else:
                    messages.error(request, "Your account is not approved yet. Please contact the admin.")
                    return redirect('loginpage')




        else:
            try:
                if user and user.role.name in ['Doctor', 'Accountant', 'Super Admin', 'Admin'] and user.status == 'Pending':
                    messages.error(request, "Your account is not approved yet.")
                else:
                    messages.error(request, 'Invalid username or password.')
            except AttributeError:
                messages.error(request, 'Invalid username or password.')
            return redirect('loginpage')

    roles = Role.objects.all()
    print(f"Available roles: {roles}")
    return render(request, 'login.html', {'roles': roles})


def logout_view(request):
    django_logout(request)
    return redirect('loginpage')

def dashboard(request):
    return render(request,'dashboard.html')

def dashboard_manager(request):
    user = request.user

    superadmins = SuperAdmin.objects.filter(status="Pending").order_by('-created_at')

    notifications = [{'type': 'superadmin', 'data': superadmin} for superadmin in superadmins]
    count = len(notifications)
    
    if user.role.name != "Manager":
        messages.error(request, "You are not authorized to access this page.")
        return redirect('loginpage') 

    return render(request, 'dashboard_manager.html', {'user': user,'count':count,'notifications':notifications})


def dashboard_admin(request):
 #   try:
    user = request.user
    accountants = Accountant.objects.filter(status="Pending").order_by('-created_at')
    doctors = Doctor.objects.filter(status="Pending").order_by('-created_at')
    nurses = Nurse.objects.filter(status="Pending").order_by('-created_at')
    headnurses = HeadNurse.objects.filter(status="Pending").order_by('-created_at')
    patients = Patient.objects.filter(status="Pending").order_by('-created_at')
    pathologists = Pathologist.objects.filter(status="Pending").order_by('-created_at')
    billings = Billing.objects.filter(status="Pending").order_by('-created_at')
    radiologists = Radiologist.objects.filter(status="Pending").order_by('-created_at')
    pharmacists = Pharmacist.objects.filter(status="Pending").order_by('-created_at')
    receptionists = Receptionist.objects.filter(status="Pending").order_by('-created_at')

    notifications = (
        [{"type": "accountant", "data": accountant} for accountant in accountants] +
        [{"type": "doctor", "data": doctor} for doctor in doctors] +
        [{"type": "nurse", "data": nurse} for nurse in nurses] +
        [{"type": "headnurse", "data": headnurse} for headnurse in headnurses] +
        [{"type": "patient", "data": patient} for patient in patients] +
        [{"type": "pathologist", "data": pathologist} for pathologist in pathologists] +
        [{"type": "billing", "data": billing} for billing in billings] +
        [{"type": "radiologist", "data": radiologist} for radiologist in radiologists] +
        [{"type": "pharmacist", "data": pharmacist} for pharmacist in pharmacists] +
        [{"type": "receptionist", "data": receptionist} for receptionist in receptionists]
    )
    count = len(notifications)

    notification = cache.get("dashboard_admin", [])[::-1]

    if user.role.name != "Admin":
        messages.error(request, "You are not authorized to access this page.")
        return redirect('loginpage')  
        
        
    return render(
            request,
            'dashboard_admin.html',
            {'count': count, 'notifications': notifications, 'user': user,'notification':notification}
        )
'''
    except Exception as e:
        messages.error(request, "An error occurred while loading the dashboard.")
        return redirect('loginpage')  
'''
    
def dashboard_superadmin(request):
    user=request.user
    
    
    admins = Admin.objects.filter(status="Pending").order_by('-created_at')

    notifications = [{'type': 'admin', 'data': admin} for admin in admins]
    count = len(notifications)

    notification = cache.get("dashboard_superadmin", [])[::-1] 

    if user.role.name != "Super Admin":
        messages.error(request, "You are not authorized to access this page.")
        return redirect('loginpage') 

    return render(request,'dashboard_superadmin.html',{'user':user,'notifications':notifications,'count':count,"notification": notification})

def dashboard_doctor(request):
    user=request.user
    print(f"Authenticated User: {user.username}, Role: {user.role.name},id {user.id}")

    notification = cache.get("dashboard_doctor", [])[::-1]

    if user.role.name != "Doctor":
        messages.error(request, "You are not authorized to access this page.")
        return redirect('loginpage') 

    return render(request,'dashboard_doctor.html',{'user':user,'notification':notification})

def dashboard_accountant(request):
    user=request.user

    notification = cache.get("dashboard_accountant", [])[::-1]

    if user.role.name != "Accountant":
        messages.error(request, "You are not authorized to access this page.")
        return redirect('loginpage') 

    return render(request,'dashboard_accountant.html',{'user':user,'notification':notification})


def doctor_requests(request):
    doctors = Doctor.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(doctors, 5)  

    page = request.GET.get('page')
    doctors_page = paginator.get_page(page)

    
    start_index = doctors_page.start_index()

    return render(request, 'doctor_requests.html', {
        'doctors': doctors_page,
        'start_index': start_index,  
    })

def doctor_approve(request,id):
    doctor = Doctor.objects.get(id=id)
    doctor.status = "Approved"
    doctor.reviewed_by = request.user  
    doctor.save()
    return redirect('doctor_requests')

def doctor_reject(request,id):
    doctor = Doctor.objects.get(id=id)
    doctor.delete()
    return redirect('doctor_requests')

def doctor_reject1(request,id):
    doctor = Doctor.objects.get(id=id)
    doctor.delete()
    return redirect('doctor_all')

def doctor_all(request):
    doctors = Doctor.objects.filter(status="Approved").order_by('-created_at')
    paginator = Paginator(doctors, 5)  

    page = request.GET.get('page')
    doctors_page = paginator.get_page(page)

    
    start_index = doctors_page.start_index()

    return render(request, 'doctor_all.html', {
        'doctors': doctors_page,
        'start_index': start_index,  
    })



def accountant_requests(request):
    accountants = Accountant.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(accountants, 5)  

    page = request.GET.get('page')
    accountants_page = paginator.get_page(page)

    
    start_index = accountants_page.start_index()

    return render(request, 'accountant_requests.html', {
        'accountants': accountants_page,
        'start_index': start_index,  
    })


def accountant_approve(request, id):
    if request.user.role.name != "Admin":
        return HttpResponseForbidden("Only admins can approve accountants.")

    accountant = get_object_or_404(Accountant, id=id)
    accountant.status = "Approved"
    accountant.reviewed_by = request.user 
    accountant.save()

    return redirect('accountant_requests')




def accountant_reject(request,id):
    accountant = Accountant.objects.get(id=id)
    accountant.delete()
    return redirect('accountant_request')

def accountant_reject1(request,id):
    accountant = Accountant.objects.get(id=id)
    accountant.delete()
    return redirect('accountant_all')

def accountant_all(request):
    accountants = Accountant.objects.filter(status="Approved").order_by('-created_at')
    paginator = Paginator(accountants, 5)  

    page = request.GET.get('page')
    accountants_page = paginator.get_page(page)

    
    start_index = accountants_page.start_index()

    return render(request, 'accountant_all.html', {
        'accountants': accountants_page,
        'start_index': start_index,  
    })

def approval_requests(request):
    doctors = Doctor.objects.filter(status="Pending")
    accountants = Accountant.objects.filter(status="Pending")

    all_requests = list(doctors) + list(accountants)

    for obj in all_requests:
        obj.request_type = 'Doctor' if isinstance(obj, Doctor) else 'Accountant'

    paginator = Paginator(all_requests, 5)  
    page = request.GET.get('page')
    requests_page = paginator.get_page(page)

    start_index = requests_page.start_index()

    return render(request, 'approvels.html', {
        'requests': requests_page,
        'start_index': start_index,
    })


def approve_request(request, id, request_type):
    if request_type == 'doctor':
        obj = get_object_or_404(Doctor, id=id)
        obj.status = "Approved"
        obj.reviewed_by = request.user
    elif request_type == 'accountant':
        if request.user.role.name != "Admin":
            return HttpResponseForbidden("Only admins can approve accountants.")
        obj = get_object_or_404(Accountant, id=id)
        obj.status = "Approved"
        obj.reviewed_by = request.user
    obj.save()
    return redirect('approval_requests')

def reject_request(request, id, request_type):
    if request_type == 'doctor':
        obj = get_object_or_404(Doctor, id=id)
    elif request_type == 'accountant':
        obj = get_object_or_404(Accountant, id=id)
    obj.delete()
    return redirect('approval_requests')





def approval_requests_manager(request):
    superadmins = SuperAdmin.objects.filter(status="Pending").order_by('-created_at')
    admins = Admin.objects.filter(status="Pending").order_by('-created_at')

    all_requests = list(superadmins) + list(admins)

    for obj in all_requests:
        obj.request_type = 'Superadmin' if isinstance(obj, SuperAdmin) else 'Admin'

    paginator = Paginator(all_requests, 5)  
    page = request.GET.get('page')
    requests_page = paginator.get_page(page)

    start_index = requests_page.start_index()

    return render(request, 'approvels_manager.html', {
        'requests': requests_page,
        'start_index': start_index,
    })


def approve_request_manager(request, id, request_type):
    if request_type == 'superadmin':
        obj = get_object_or_404(SuperAdmin, id=id)
        obj.status = "Approved"
    elif request_type == 'admin':
        if request.user.role.name != "Manager":
            return HttpResponseForbidden("Only Manager can approve Admins.")
        obj = get_object_or_404(Admin, id=id)
        obj.status = "Approved"
    obj.save()
    return redirect('approval_requests_manager')

def reject_request_manager(request, id, request_type):
    if request_type == 'superadmin':
        obj = get_object_or_404(SuperAdmin, id=id)
    elif request_type == 'admin':
        obj = get_object_or_404(Admin, id=id)
    obj.delete()
    return redirect('approval_requests_manager')



def approval_admin_requests_manager(request):
    admins = Admin.objects.filter(status="Pending").order_by('-created_at')

    for obj in admins:
        obj.request_type = 'Admin'

    paginator = Paginator(admins, 5)  
    page = request.GET.get('page')
    requests_page = paginator.get_page(page)

    start_index = requests_page.start_index()

    return render(request, 'request_admin.html', {  
        'requests': requests_page,
        'start_index': start_index,
    })


def approve_admin_request_manager(request, id):
    
    obj = get_object_or_404(Admin, id=id)
    obj.status = "Approved"
    obj.save()
    return redirect('approval_admin_requests_manager')  

def reject_admin_request_manager(request, id):
    obj = get_object_or_404(Admin, id=id)
    obj.delete()
    return redirect('approval_admin_requests_manager')  

def approval_superadmin_requests_manager(request):
    superadmins = SuperAdmin.objects.filter(status="Pending").order_by('-created_at')

    for obj in superadmins:
        obj.request_type = 'Superadmin'

    paginator = Paginator(superadmins, 5)  
    page = request.GET.get('page')
    requests_page = paginator.get_page(page)

    start_index = requests_page.start_index()

    return render(request, 'request_superadmin.html', {  
        'requests': requests_page,
        'start_index': start_index,
    })

def approve_superadmin_request_manager(request, id):
    obj = get_object_or_404(SuperAdmin, id=id)
    obj.status = "Approved"
    obj.save()
    return redirect('approval_superadmin_requests_manager')  

def reject_superadmin_request_manager(request, id):
    obj = get_object_or_404(SuperAdmin, id=id)
    obj.delete()
    return redirect('approval_superadmin_requests_manager')  

def profile_admin(request):
    user = request.user
    return render(request,'profile_admin.html',{'user':user})

def profile_superadmin(request):
    user = request.user
    return render(request,'profile_superadmin.html',{'user':user})

def profile_manager(request):
    user = request.user
    return render(request,'profile_manager.html',{'user':user})

def profile_doctor(request):
    user = request.user
    return render(request,'profile_doctor.html',{'user':user})

def profile_accountant(request):
    accountant = request.user
    return render(request,'profile_accountant.html',{'accountant':accountant})

def edit_admin(request):
    user = request.user
    return render(request,'edit_admin.html',{'user':user})

def edit_admin_view(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        full_name = request.POST.get('name')  
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_admin')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_admin')
        
        if Admin.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_admin')
        
        if Admin.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_admin')


        if full_name:
            user.full_name = full_name  
        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.contact_number = contact_number

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_admin')

    return render(request, 'edit_admin.html', {
        'user': user,
    })


@csrf_exempt
def ajax_validate_edit_admin(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Admin.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Admin.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})

        elif field == "phoneNumber": 
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})

def edit_superadmin(request):
    user = request.user
    return render(request,'edit_superadmin.html',{'user':user})

def edit_superadmin_view(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        full_name = request.POST.get('name')  
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_superadmin')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_superadmin')
        
        if SuperAdmin.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_superadmin')
        
        if SuperAdmin.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_admin')


        if full_name:
            user.full_name = full_name  
        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.contact_number = contact_number

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_superadmin')

    return render(request, 'edit_superadmin.html', {
        'user': user,
    })


@csrf_exempt
def ajax_validate_edit_superadmin(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if SuperAdmin.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if SuperAdmin.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})

        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})

def edit_manager(request):
    user = request.user
    return render(request,'edit_manager.html',{'user':user})

def edit_manager_view(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        full_name = request.POST.get('name')  
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        dob = request.POST.get('dob')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_manager')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_manager')
        
        if Manager.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_manager')
        
        if Manager.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_manager')


        if full_name:
            user.full_name = full_name  
        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.contact_number = contact_number
        if dob:
            user.date_of_birth = dob

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_manager')

    return render(request, 'edit_manager.html', {
        'user': user,
    })


@csrf_exempt
def ajax_validate_edit_manager(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Manager.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Manager.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})

        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})


def edit_accountant(request):
    user = request.user
    return render(request,'edit_accountant.html',{'user':user})

def edit_accountant_view(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_accountant')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_accountant')
        
        if Accountant.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_accountant')
        
        if Accountant.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_accountant')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None
        if file:
            user.file = file


        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_accountant')

    return render(request, 'edit_accountant.html', {
        'user': user,
    })


@csrf_exempt
def ajax_validate_edit_accountant(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )


    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Accountant.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Accountant.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })


        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})

def edit_doctor(request):
    user = request.user
    return render(request,'edit_doctor.html',{'user':user})

def edit_doctor_view(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_doctor')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_doctor')
        
        if Doctor.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_doctor')
        
        if Doctor.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_doctor')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None
        if file:
            user.file = file

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_doctor')

    return render(request, 'edit_doctor.html', {
        'user': user,
    })


@csrf_exempt
def ajax_validate_edit_doctor(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )

    

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Doctor.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Doctor.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })


        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})

def password_reset_admin(request):
    return render(request,'reset_admin.html')

def password_reset_superadmin(request):
    return render(request,'reset_superadmin.html')



def is_password_valid(password):
    if (len(password) >= 8 and
        re.search(r'[A-Z]', password) and  
        re.search(r'\d', password) and    
        re.search(r'[!@#$%^&*(),.?":{}|<>]', password)):  
        return True
    return False




def resetpassword(request):
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not request.user.check_password(current_password):
            messages.error(request, 'Incorrect current password.')
            return redirect_user(request)  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect_user(request)  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect_user(request)  

        request.user.set_password(new_password)
        request.user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect_user(request)  

    messages.error(request, 'Your password update failed.')
    return redirect_user(request)  


def redirect_user(request):
    """
    Redirect users based on their role.
    """
    role_name = getattr(request.user.role, 'name', '')  
    if role_name == 'Admin':
        return redirect('password_reset_admin')
    elif role_name == 'Super Admin':
        return redirect('password_reset_superadmin')
    else:
        messages.error(request, 'Unauthorized access.')
        return redirect('home')


def is_password_valid(password):
    """
    Validates if the password meets specific criteria.
    Criteria:
    - At least 8 characters long
    - Contains at least one uppercase letter
    - Contains at least one digit
    - Contains at least one special character
    """
    import re
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    return True


@csrf_exempt
def ajax_validate_reset_password(request):
    """
    AJAX endpoint for validating password fields during form input.
    """
    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user_type = request.POST.get("user_type")
        username = request.POST.get("username")

        def get_user(user_type, username):
            if user_type == 'admin':
                return Admin.objects.filter(username=username).first()
            elif user_type == 'doctor':
                return Doctor.objects.filter(username=username).first()
            return None

        user = get_user(user_type, username)
        if not user:
            return JsonResponse({"valid": False, "message": "User not found"})

        if field == "curpassword":
            if not check_password(value, user.password):
                return JsonResponse({"valid": False, "message": "Invalid Current Password"})
            return JsonResponse({"valid": True, "message": ""})

        elif field == "npassword":
            if not is_password_valid(value):
                return JsonResponse({
                    "valid": False,
                    "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."
                })
            return JsonResponse({"valid": True, "message": ""})

        elif field == "cpassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
            return JsonResponse({"valid": True, "message": ""})

        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})






def password_reset_admin(request):
    return render(request,'reset_admin.html')


def resetpassword_admin(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('password_reset_admin')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('password_reset_admin')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('password_reset_admin')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('password_reset_admin')  

    messages.error(request, 'Your password update failed.')
    return redirect('password_reset_admin')  


def password_reset_manager(request):
    return render(request,'reset_manager.html')


def resetpassword_manager(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('password_reset_manager')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('password_reset_manager')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('password_reset_manager')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('password_reset_manager')  

    messages.error(request, 'Your password update failed.')
    return redirect('password_reset_manager')  

def password_reset_superadmin(request):
    return render(request,'reset_superadmin.html')


def resetpassword_superadmin(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('password_reset_superadmin')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('password_reset_superadmin')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('password_reset_superadmin')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('password_reset_superadmin')  

    messages.error(request, 'Your password update failed.')
    return redirect('password_reset_superadmin')  


def password_reset_doctor(request):
    return render(request,'reset_doctor.html')


def resetpassword_doctor(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()

        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('password_reset_doctor')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('password_reset_doctor')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('password_reset_doctor')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('password_reset_doctor')  

    messages.error(request, 'Your password update failed.')
    return redirect('password_reset_doctor')  

def password_reset_accountant(request):
    return render(request,'reset_accountant.html')


def resetpassword_accountant(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('password_reset_accountant')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('password_reset_accountant')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('password_reset_accountant')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('password_reset_accountant')  

    messages.error(request, 'Your password update failed.')
    return redirect('password_reset_accountant')  

def floor_list(request):

    query = request.GET.get('search', '')
    sort_order = request.GET.get('sort', None)
    sort_by = request.GET.get('sort_by', 'name')

    floors = Floor.objects.all()
    if query:
        floors = floors.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
    if sort_by == 'name':
        if sort_order == 'asc':
            floors = floors.order_by('name')
        elif sort_order == 'desc':
            floors = floors.order_by('-name')
    elif sort_by == 'description':
        if sort_order == 'asc':
            floors = floors.order_by('description')
        elif sort_order == 'desc':
            floors = floors.order_by('-description')
    else:
        floors = floors.order_by('-id')

    paginator = Paginator(floors, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")
    
    return render(request, 'bed_floor.html', {
        'floors': page_obj, 
        'page_obj': page_obj, 
        'sort_order': sort_order, 
        'sort_by': sort_by, 
        'query': query, 
        'template_name': template_name
    })

def add_floor(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()

        if not name or not description:
            messages.error(request, 'All fields are required!')
        elif Floor.objects.filter(name=name).exists():
            messages.error(request, 'A floor with this name already exists!')
        else:
            Floor.objects.create(name=name, description=description)
            messages.success(request, 'Floor added successfully!')
            return redirect('floor-list')

        return redirect('floor-list')

def edit_floor(request):
    if request.method == 'POST':
        floor_id = request.POST.get('id')
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()

        if not name or not description:
            messages.error(request, 'All fields are required!')
        elif Floor.objects.filter(Q(name=name) & ~Q(id=floor_id)).exists():
            messages.error(request, 'A floor with this name already exists!')
        else:
            floor = get_object_or_404(Floor, id=floor_id)
            floor.name = name
            floor.description = description
            floor.save()
            messages.success(request, 'Floor updated successfully!')
        return redirect('floor-list')

def delete_floor(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            floor_id = data.get('id')

            floor = get_object_or_404(Floor, id=floor_id)
            floor.delete()

            messages.success(request, 'Floor deleted successfully!')
            return JsonResponse({'success': True, 'message': 'Floor deleted successfully!'})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
def bedgroup(request):
    query = request.GET.get('search', '')
    sort_order = request.GET.get('sort', None)
    sort_by = request.GET.get('sort_by', 'name')

    floors = Floor.objects.all()
    bedgroups = BedGroup.objects.all()
    
    if query:
        bedgroups = bedgroups.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
    if sort_by == 'name':
        if sort_order == 'asc':
            bedgroups = bedgroups.order_by('name')
        elif sort_order == 'desc':
            bedgroups = bedgroups.order_by('-name')
        else:
            bedgroups = bedgroups.order_by('-id')
    elif sort_by == 'floor':
        if sort_order == 'asc':
            bedgroups = bedgroups.order_by('floor__name')
        elif sort_order == 'desc':
            bedgroups = bedgroups.order_by('-floor__name')
    elif sort_by == 'description':
        if sort_order == 'asc':
            bedgroups = bedgroups.order_by('description')
        elif sort_order == 'desc':
            bedgroups = bedgroups.order_by('-description')

    paginator = Paginator(bedgroups, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")
    
    return render(request, 'bed_group.html', {'bedgroups': page_obj, 'page_obj': page_obj, 'sort_order': sort_order, 'query': query, 'floors':floors, 'template_name':template_name})
    
def add_bedgroup(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        floor_id = request.POST.get('floor', '').strip()
        color = request.POST.get('color', '').strip()
        description = request.POST.get('description', '').strip()

        if not name or not floor_id or not color or not description:
            messages.error(request, 'All fields are required!')
        else:
            if BedGroup.objects.filter(name=name, floor_id=floor_id).exists():
                messages.error(request, 'A bed group with the same name and floor already exists!')
            else:
                floor = get_object_or_404(Floor, id=floor_id)
                BedGroup.objects.create(name=name, floor=floor, color=color, description=description)
                messages.success(request, 'Bed group added successfully!')
                return redirect('bed-group')

        return redirect('bed-group')

def edit_bedgroup(request):
    if request.method == 'POST':
        bedgroup_id = request.POST.get('id')
        name = request.POST.get('name', '').strip()
        floor_id = request.POST.get('floor', '').strip()
        color = request.POST.get('color', '').strip()
        description = request.POST.get('description', '').strip()

        if not name or not floor_id or not color or not description:
            messages.error(request, 'All fields are required!')
        else:
            if BedGroup.objects.filter(name=name, floor_id=floor_id).exclude(id=bedgroup_id).exists():
                messages.error(request, 'A bed group with the same name and floor already exists!')
            else:
                bedgroup = get_object_or_404(BedGroup, id=bedgroup_id)
                floor = get_object_or_404(Floor, id=floor_id)
                bedgroup.name = name
                bedgroup.floor = floor
                bedgroup.color = color
                bedgroup.description = description
                bedgroup.save()
                messages.success(request, 'Bed group updated successfully!')
        return redirect('bed-group')

def delete_bedgroup(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            bedgroup_id = data.get('id')

            bedgroup = get_object_or_404(BedGroup, id=bedgroup_id)
            bedgroup.delete()

            messages.success(request, 'Bed group deleted successfully!')
            return JsonResponse({'success': True, 'message': 'Bed group deleted successfully!'})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
def bedtype(request):

    query = request.GET.get('search', '')
    sort_order = request.GET.get('sort',  None) 

    bedtypes = BedList.objects.all()
    if query:
        bedtypes = bedtypes.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
    if sort_order == 'asc':
        bedtypes = BedList.objects.all().order_by('name')
    elif sort_order == 'desc':
        bedtypes = BedList.objects.all().order_by('-name')
    else:
        bedtypes = BedList.objects.all().order_by('-id')

    paginator = Paginator(bedtypes, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")
    
    return render(request, 'bed_type.html', {'bedtypes': page_obj, 'page_obj': page_obj, 'sort_order': sort_order, 'query': query, 'template_name':template_name})

def add_bedtype(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()

        if not name:
            messages.error(request, 'Bed Type name is required!')
        else:
            if BedList.objects.filter(name=name).exists():
                messages.error(request, 'A bed type with this name already exists!')
            else:
                try:
                    BedList.objects.create(name=name)
                    messages.success(request, 'Bed added successfully!')
                    return redirect('bed-type')
                except Exception as e:
                    messages.error(request, f'An error occurred: {str(e)}')

        return redirect('bed-type')
    
def edit_bedtype(request):
    if request.method == 'POST':
        bed_id = request.POST.get('id')
        name = request.POST.get('name', '').strip()

        if not name:
            messages.error(request, 'Bed type name is required!')
        else:
            try:
                bed = BedList.objects.get(id=bed_id)

                if BedList.objects.filter(name=name).exclude(id=bed_id).exists():
                    messages.error(request, 'A bed type with this name already exists!')
                else:
                    bed.name = name
                    bed.save()
                    messages.success(request, 'Bed type updated successfully!')
            except BedList.DoesNotExist:
                messages.error(request, 'Bed type not found!')

        return redirect('bed-type')

def delete_bedtype(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            bed_id = data.get('id')

            bed = BedList.objects.get(id=bed_id)
            bed.delete()

            messages.success(request, 'Bed type deleted successfully!')
            return JsonResponse({'success': True, 'message': 'Bed type deleted successfully!'})

        except BedList.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Bed type not found!'})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

def bed(request):
    query = request.GET.get('search', '')
    sort_field = request.GET.get('sort_field', None)
    sort_order = request.GET.get('sort', None) 

    beds = Bed.objects.all()
    bedgroups = BedGroup.objects.all()
    bedtypes = BedList.objects.all()

    if query:
        beds = beds.filter(Q(name__icontains=query) | Q(description__icontains=query))

    if sort_field == 'name':
        beds = beds.order_by('name' if sort_order == 'asc' else '-name')
    elif sort_field == 'bed_type':
        beds = beds.order_by('bed_type__name' if sort_order == 'asc' else '-bed_type__name')
    elif sort_field == 'bed_group':
        beds = beds.order_by('bed_group__name' if sort_order == 'asc' else '-bed_group__name')
    else:
        beds = beds.order_by('-id')

    paginator = Paginator(beds, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")
    
    return render(request, 'bed.html', {
        'beds': page_obj,
        'page_obj': page_obj,
        'sort_field': sort_field,
        'sort_order': sort_order,
        'query': query,
        'bedtypes': bedtypes,
        'bedgroups': bedgroups,
        'template_name':template_name,
    })

def add_bed(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        bed_type_id = request.POST.get('bed_type', '')
        bed_group_id = request.POST.get('bed_group', '')
        not_available = request.POST.get('not_available', 'off') == 'on'

        if not name or not bed_type_id or not bed_group_id:
            messages.error(request, 'All fields are required!')
        else:
            try:
                bed_type = BedList.objects.get(id=bed_type_id)
                bed_group = BedGroup.objects.get(id=bed_group_id)

                if Bed.objects.filter(name=name, bed_type=bed_type, bed_group=bed_group).exists():
                    messages.error(request, 'A bed with the same name, type, and group already exists!')
                else:

                    Bed.objects.create(
                        name=name,
                        bed_type=bed_type,
                        bed_group=bed_group,
                        not_available=not_available
                    )
                    messages.success(request, 'Bed added successfully!')
                    return redirect('bed')

            except BedList.DoesNotExist:
                messages.error(request, 'Invalid bed type!')

            except BedGroup.DoesNotExist:
                messages.error(request, 'Invalid bed group!')

            except Exception as e:
                messages.error(request, f'An error occurred: {str(e)}')

        return redirect('bed')

def edit_bed(request):
    if request.method == 'POST':
        bed_id = request.POST.get('id')
        name = request.POST.get('name', '').strip()
        bed_type_id = request.POST.get('bed_type')
        bed_group_id = request.POST.get('bed_group')
        not_available = request.POST.get('not_available', 'off') == 'on'

        if not name or not bed_type_id or not bed_group_id:
            messages.error(request, 'All fields are required!')
        else:
            try:
                bed = Bed.objects.get(id=bed_id)
                bed_type = BedList.objects.get(id=bed_type_id)
                bed_group = BedGroup.objects.get(id=bed_group_id)

                if Bed.objects.filter(name=name, bed_type=bed_type, bed_group=bed_group).exclude(id=bed_id).exists():
                    messages.error(request, 'A bed with the same name, type, and group already exists!')
                else:

                    bed.name = name
                    bed.bed_type = bed_type
                    bed.bed_group = bed_group
                    bed.not_available = not_available
                    bed.save()

                    messages.success(request, 'Bed updated successfully!')
            except Bed.DoesNotExist:
                messages.error(request, 'Bed not found!')
            except BedList.DoesNotExist:
                messages.error(request, 'Invalid bed type!')
            except BedGroup.DoesNotExist:
                messages.error(request, 'Invalid bed group!')

        return redirect('bed')

def delete_bed(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            bed_id = data.get('id')

            bed = Bed.objects.get(id=bed_id)
            bed.delete()

            messages.success(request, 'Bed deleted successfully!')
            return JsonResponse({'success': True, 'message': 'Bed deleted successfully!'})

        except Bed.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Bed not found!'})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

def bedstatus(request):
    query = request.GET.get('search', '')
    sort_field = request.GET.get('sort_field', 'id')
    sort_order = request.GET.get('sort', 'desc')

    beds = Bed.objects.select_related('bed_type', 'bed_group__floor')

    if query:
        beds = beds.filter(Q(name__icontains=query) | Q(bed_type__name__icontains=query) |
                           Q(bed_group__name__icontains=query) | Q(bed_group__floor__name__icontains=query))

    if sort_field:
        if sort_order == 'asc':
            beds = beds.order_by(sort_field)
        elif sort_order == 'desc':
            beds = beds.order_by(f'-{sort_field}')
        else:
            beds = beds.order_by('-id')

    paginator = Paginator(beds, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")

    return render(request, 'bed_status.html', {
        'beds': page_obj,
        'page_obj': page_obj,
        'sort_order': sort_order,
        'sort_field': sort_field,
        'query': query,
        'template_name': template_name,
    })
    

#2nd round
def signup_headnurse(request):
    role=Role.objects.filter(name="Head Nurse")
    return render(request,'signup_headnurse.html',{'role':role})

def signup_nurse(request):
    role = Role.objects.filter(name="Nurse")
    return render(request,'signup_nurse.html',{'role':role})

def signup_receptionist(request):
    role = Role.objects.filter(name="Receptionist")
    return render(request,'signup_receptionist.html',{'role':role})

def signup_pathologist(request):
    role = Role.objects.filter(name="Pathologist")   
    return render(request,'signup_pathologist.html',{'role':role})

def signup_radiologist(request):
    role = Role.objects.filter(name="Radiologist") 
    return render(request,'signup_radiologist.html',{'role':role})

def signup_pharmacist(request):
    role = Role.objects.filter(name="Pharmacist") 
    return render(request,'signup_pharmacist.html',{'role':role})

def signup_billing(request):
    role = Role.objects.filter(name="Billing") 
    return render(request,'signup_billing.html',{'role':role})

def signup_patient(request):
    role = Role.objects.filter(name="Patient") 
    return render(request,'signup_patient.html',{'role':role})

def signup_headnurse_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_headnurse')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_headnurse')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_headnurse')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_headnurse')
        
        if HeadNurse.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_headnurse')
        
        if HeadNurse.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_headnurse')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Head Nurse")
        except Role.DoesNotExist:
            messages.error(request, 'Role "headnurse" does not exist')
            return redirect('signup_headnurse')

        HeadNurse.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_headnurse.html')

@csrf_exempt
def ajax_validate_fields_headnurse(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
)

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if HeadNurse.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if HeadNurse.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters."})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})


def signup_nurse_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_nurse')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_nurse')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_nurse')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_nurse')
        
        if Nurse.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_nurse')
        
        if Nurse.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_nurse')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Nurse")
        except Role.DoesNotExist:
            messages.error(request, 'Role "nurse" does not exist')
            return redirect('signup_nurse')

        Nurse.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_nurse.html')

@csrf_exempt
def ajax_validate_fields_nurse(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
)

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Nurse.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Nurse.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters."})


        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})


def signup_receptionist_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_receptionist')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_receptionist')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_receptionist')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_receptionist')
        
        if Receptionist.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_receptionist')
        
        if Receptionist.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_receptionist')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Receptionist")
        except Role.DoesNotExist:
            messages.error(request, 'Role "receptionist" does not exist')
            return redirect('signup_receptionist')

        Receptionist.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_receptionist.html')

@csrf_exempt
def ajax_validate_fields_receptionist(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
)

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Receptionist.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Receptionist.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters."})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})


def signup_pharmacist_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_pharmacist')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_pharmacist')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_pharmacist')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_pharmacist')
        
        if Pharmacist.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_pharmacist')
        
        if Pharmacist.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_pharmacist')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Pharmacist")
        except Role.DoesNotExist:
            messages.error(request, 'Role "pharmacist" does not exist')
            return redirect('signup_pharmacist')

        Pharmacist.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_pharmacist.html')

@csrf_exempt
def ajax_validate_fields_pharmacist(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
)

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Pharmacist.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Pharmacist.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters."})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})


def signup_billing_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_billing')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_billing')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_billing')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_billing')
        
        if Billing.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_billing')
        
        if Billing.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_billing')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Billing")
        except Role.DoesNotExist:
            messages.error(request, 'Role "billing" does not exist')
            return redirect('signup_billing')

        Billing.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_billing.html')

@csrf_exempt
def ajax_validate_fields_billing(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
)

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Billing.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Billing.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters."})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})


def signup_pathologist_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_pathologist')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_pathologist')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_pathologist')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_pathologist')
        
        if Pathologist.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_pathologist')
        
        if Pathologist.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_pathologist')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Pathologist")
        except Role.DoesNotExist:
            messages.error(request, 'Role "pathologist" does not exist')
            return redirect('signup_pathologist')

        Pathologist.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_pathologist.html')

@csrf_exempt
def ajax_validate_fields_pathologist(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
)

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Pathologist.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Pathologist.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters."})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})


def signup_radiologist_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_radiologist')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_radiologist')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_radiologist')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_radiologist')
        
        if Radiologist.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_radiologist')
        
        if Radiologist.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_radiologist')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Radiologist")
        except Role.DoesNotExist:
            messages.error(request, 'Role "radiologist" does not exist')
            return redirect('signup_radiologist')

        Radiologist.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_radiologist.html')

@csrf_exempt
def ajax_validate_fields_radiologist(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
)

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Radiologist.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Radiologist.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters."})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})


def signup_patient_view(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('signup_patient')

        if not is_password_valid(password):
            messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character.")
            return redirect('signup_patient')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup_patient')
        
        try:
            phone_number_validator(phone_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('signup_patient')
        
        if Patient.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup_patient')
        
        if Patient.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup_patient')
        
        hashed_password = make_password(password)
        
        try:
            role = Role.objects.get(name="Patient")
        except Role.DoesNotExist:
            messages.error(request, 'Role "patient" does not exist')
            return redirect('signup_patient')

        Patient.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            role=role,
            username=username,
            file=file,
            status="Pending"
        )

        return redirect('loginpage')
    
    return render(request, 'signup_patient.html')

@csrf_exempt
def ajax_validate_fields_patient(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
)

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        
        if field == "email":
            try:
                email_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Patient.objects.filter(email=value).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})
        
        elif field == "username":
            if Patient.objects.filter(username=value).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters."})

        
        elif field == "phoneNumber":
            try:
                phone_number_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits"})
        
        elif field == "password":
            if not is_password_valid(value):
                return JsonResponse({"valid": False, "message": "Password must be at least 8 characters long, contain an uppercase letter, a digit, and a special character."})
        
        elif field == "confirmPassword":
            password = request.POST.get("password")
            if password and value != password:
                return JsonResponse({"valid": False, "message": "Passwords do not match"})
        
        return JsonResponse({"valid": True, "messages": ""})
    
    return JsonResponse({"valid": False, "message": "Invalid request."})


def headnurse_requests(request):
    headnurses = HeadNurse.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(headnurses, 5)  

    page = request.GET.get('page')
    headnurses_page = paginator.get_page(page)

    
    start_index = headnurses_page.start_index()

    return render(request, 'approve_headnurse.html', {
        'headnurses': headnurses_page,
        'start_index': start_index,  
    })


def headnurse_approve(request, id):
    if request.user.role.name != "Admin":
        return HttpResponseForbidden("Only admins can approve headnurses.")

    headnurse = get_object_or_404(HeadNurse, id=id)
    headnurse.status = "Approved"
    headnurse.reviewed_by = request.user 
    headnurse.save()

    return redirect('headnurse_requests')


def headnurse_reject(request,id):
    headnurse = HeadNurse.objects.get(id=id)
    headnurse.delete()
    return redirect('headnurse_requests')


def nurse_requests(request):
    nurses = Nurse.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(nurses, 5)  

    page = request.GET.get('page')
    nurses_page = paginator.get_page(page)

    
    start_index = nurses_page.start_index()

    return render(request, 'approve_nurse.html', {
        'nurses': nurses_page,
        'start_index': start_index,  
    })


def nurse_approve(request, id):
    if request.user.role.name != "Admin":
        return HttpResponseForbidden("Only admins can approve nurses.")

    nurse = get_object_or_404(Nurse, id=id)
    nurse.status = "Approved"
    nurse.reviewed_by = request.user 
    nurse.save()

    return redirect('nurse_requests')


def nurse_reject(request,id):
    nurse = Nurse.objects.get(id=id)
    nurse.delete()
    return redirect('nurse_requests')


def pathologist_requests(request):
    pathologists = Pathologist.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(pathologists, 5)  

    page = request.GET.get('page')
    pathologists_page = paginator.get_page(page)

    
    start_index = pathologists_page.start_index()

    return render(request, 'approve_pathologist.html', {
        'pathologists': pathologists_page,
        'start_index': start_index,  
    })


def pathologist_approve(request, id):
    if request.user.role.name != "Admin":
        return HttpResponseForbidden("Only admins can approve pathologists.")

    pathologist = get_object_or_404(Pathologist, id=id)
    pathologist.status = "Approved"
    pathologist.reviewed_by = request.user 
    pathologist.save()

    return redirect('pathologist_requests')


def pathologist_reject(request,id):
    pathologist = Pathologist.objects.get(id=id)
    pathologist.delete()
    return redirect('pathologist_requests')


def radiologist_requests(request):
    radiologists = Radiologist.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(radiologists, 5)  

    page = request.GET.get('page')
    radiologists_page = paginator.get_page(page)

    
    start_index = radiologists_page.start_index()

    return render(request, 'approve_radiologist.html', {
        'radiologists': radiologists_page,
        'start_index': start_index,  
    })


def radiologist_approve(request, id):
    if request.user.role.name != "Admin":
        return HttpResponseForbidden("Only admins can approve radiologists.")

    radiologist = get_object_or_404(Radiologist, id=id)
    radiologist.status = "Approved"
    radiologist.reviewed_by = request.user 
    radiologist.save()

    return redirect('radiologist_requests')

def radiologist_reject(request,id):
    radiologist = Radiologist.objects.get(id=id)
    radiologist.delete()
    return redirect('radiologist_requests')


def pharmacist_requests(request):
    pharmacists = Pharmacist.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(pharmacists, 5)  

    page = request.GET.get('page')
    pharmacists_page = paginator.get_page(page)

    
    start_index = pharmacists_page.start_index()

    return render(request, 'approve_pharmacist.html', {
        'pharmacists': pharmacists_page,
        'start_index': start_index,  
    })


def pharmacist_approve(request, id):
    if request.user.role.name != "Admin":
        return HttpResponseForbidden("Only admins can approve pharmacists.")

    pharmacist = get_object_or_404(Pharmacist, id=id)
    pharmacist.status = "Approved"
    pharmacist.reviewed_by = request.user 
    pharmacist.save()

    return redirect('pharmacist_requests')


def pharmacist_reject(request,id):
    pharmacist = Pharmacist.objects.get(id=id)
    pharmacist.delete()
    return redirect('pharmacist_requests')


def receptionist_requests(request):
    receptionists = Receptionist.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(receptionists, 5)  

    page = request.GET.get('page')
    receptionists_page = paginator.get_page(page)

    
    start_index = receptionists_page.start_index()

    return render(request, 'approve_receptionist.html', {
        'receptionists': receptionists_page,
        'start_index': start_index,  
    })


def receptionist_approve(request, id):
    if request.user.role.name != "Admin":
        return HttpResponseForbidden("Only admins can approve receptionists.")

    receptionist = get_object_or_404(Receptionist, id=id)
    receptionist.status = "Approved"
    receptionist.reviewed_by = request.user 
    receptionist.save()

    return redirect('receptionist_requests')


def receptionist_reject(request,id):
    receptionist = Receptionist.objects.get(id=id)
    receptionist.delete()
    return redirect('receptionist_requests')


def billing_requests(request):
    billings = Billing.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(billings, 5)  

    page = request.GET.get('page')
    billings_page = paginator.get_page(page)

    
    start_index = billings_page.start_index()

    return render(request, 'approve_billing.html', {
        'billings': billings_page,
        'start_index': start_index,  
    })


def billing_approve(request, id):
    if request.user.role.name != "Admin":
        return HttpResponseForbidden("Only admins can approve billings.")

    billing = get_object_or_404(Billing, id=id)
    billing.status = "Approved"
    billing.reviewed_by = request.user 
    billing.save()

    return redirect('billing_requests')

def billing_reject(request,id):
    billing = Billing.objects.get(id=id)
    billing.delete()
    return redirect('billing_requests')

def patient_requests(request):
    patients = Patient.objects.filter(status="Pending").order_by('-created_at')
    paginator = Paginator(patients, 5)  

    page = request.GET.get('page')
    patients_page = paginator.get_page(page)

    
    start_index = patients_page.start_index()

    return render(request, 'approve_patient.html', {
        'patients': patients_page,
        'start_index': start_index,  
    })


def patient_approve(request, id):
    if request.user.role.name != "Admin":
        return HttpResponseForbidden("Only admins can approve patients.")

    patient = get_object_or_404(Patient, id=id)
    patient.status = "Approved"
    patient.reviewed_by = request.user 
    patient.save()

    return redirect('patient_requests')


def patient_reject(request,id):
    patient = Patient.objects.get(id=id)
    patient.delete()
    return redirect('patient_requests')


def all_billing(request):
    billings = Billing.objects.filter(status='Approved').order_by('created_at')
    paginator = Paginator(billings,5)
    page = request.GET.get('page')
    billings_pages = paginator.get_page(page)
    start_index =billings_pages.start_index()
    return render(request,'all_billing.html',{
        'billings':billings_pages,
        'start_index': start_index
    })
    
def all_headnurse(request):
    headnurses = HeadNurse.objects.filter(status='Approved').order_by('created_at')
    paginator = Paginator(headnurses,5)
    page = request.GET.get('page')
    headnurses_pages = paginator.get_page(page)
    start_index = headnurses_pages.start_index()
    return render(request,'all_headnurse.html',{
        'headnurses':headnurses_pages,
        'start_index': start_index
    })

def all_nurse(request):
    nurses = Nurse.objects.filter(status='Approved').order_by('created_at')  
    paginator = Paginator(nurses, 5)  
    page = request.GET.get('page')  
    nurses_pages = paginator.get_page(page) 
    start_index = nurses_pages.start_index()
 

    return render(request, 'all_nurse.html', {
        'nurses': nurses_pages, 
        'start_index': start_index 
    })    
    
    
def all_pathologist(request):
    pathologists = Pathologist.objects.filter(status='Approved').order_by('created_at')
    paginator = Paginator(pathologists,5)
    page = request.GET.get('page')
    pathologists_pages = paginator.get_page(page)
    start_index = pathologists_pages.start_index()
    return render(request,'all_pathologist.html',{
        'pathologists':pathologists_pages,
        'start_index': start_index
    })
    
def all_radiologist(request):
    radiologists = Radiologist.objects.filter(status='Approved').order_by('created_at')
    paginator = Paginator(radiologists,5)
    page = request.GET.get('page')
    radiologists_pages = paginator.get_page(page)
    start_index = radiologists_pages.start_index()
    return render(request,'all_radiologist.html',{
        'radiologists':radiologists_pages,
        'start_index': start_index
    })
    
def all_pharmacist(request):
    pharmacists = Pharmacist.objects.filter(status='Approved').order_by('created_at')
    paginator = Paginator(pharmacists,5)
    page = request.GET.get('page')
    pharmacists_pages = paginator.get_page(page)
    start_index = pharmacists_pages.start_index()
    return render(request,'all_pharmacist.html',{
        'pharmacists':pharmacists_pages,
        'start_index': start_index
    })
    
def all_patient(request):
    patients = Patient.objects.filter(status='Approved').order_by('created_at')
    paginator = Paginator(patients,5)
    page = request.GET.get('page')
    patients_pages = paginator.get_page(page)
    start_index = patients_pages.start_index()
    return render(request,'all_patient.html',{
        'patients':patients_pages,
        'start_index': start_index
    })
    
def all_receptionist(request):
    receptionists = Receptionist.objects.filter(status='Approved').order_by('created_at')
    paginator = Paginator(receptionists,5)
    page = request.GET.get('page')
    receptionists_pages = paginator.get_page(page)
    start_index = receptionists_pages.start_index()
    return render(request,'all_receptionist.html',{
        'receptionists':receptionists_pages,
        'start_index': start_index
    })
    
def headnurse_reject1(request,id):
    headnurse = HeadNurse.objects.get(id=id)
    headnurse.delete()
    return redirect('all_headnurse')

def nurse_reject1(request,id):
    nurse = Nurse.objects.get(id=id)
    nurse.delete()
    return redirect('all_nurse')

def billing_reject1(request,id):
    billing = Billing.objects.get(id=id)
    billing.delete()
    return redirect('all_billing')

def pathologist_reject1(request,id):
    pathologist = Pathologist.objects.get(id=id)
    pathologist.delete()
    return redirect('all_pathologist')

def patient_reject1(request,id):
    patient = Patient.objects.get(id=id)
    patient.delete()
    return redirect('all_patient')

def pharmacist_reject1(request,id):
    pharmacist = Pharmacist.objects.get(id=id)
    pharmacist.delete()
    return redirect('all_pharmacist')

def radiologist_reject1(request,id):
    radiologist = Radiologist.objects.get(id=id)
    radiologist.delete()
    return redirect('all_radiologist')

def receptionist_reject1(request,id):
    receptionist = Receptionist.objects.get(id=id)
    receptionist.delete()
    return redirect('all_receptionist')

def dashboard_billing(request):
    return render(request,'dashboard_billing.html')

def dashboard_headnurse(request):
    return render(request,'dashboard_headnurse.html')

def dashboard_nurse(request):

    notification = cache.get("dashboard_nurse", [])[::-1]

    return render(request,'dashboard_nurse.html',{'notification':notification})

def dashboard_pathologist(request):
    user=request.user

    notification = cache.get("dashboard_pathologist", [])[::-1]

    if user.role.name != "Pathologist":
        messages.error(request, "You are not authorized to access this page.")
        return redirect('loginpage') 

    return render(request,'dashboard_pathologist.html',{'user':user,'notification':notification})


def dashboard_pharmacist(request):

    notification = cache.get("dashboard_pharmacist", [])[::-1]

    return render(request,'dashboard_pharmacist.html',{'notification':notification})

def dashboard_radiologist(request):
    user=request.user

    notification = cache.get("dashboard_radiologist", [])[::-1]

    if user.role.name != "Radiologist":
        messages.error(request, "You are not authorized to access this page.")
        return redirect('loginpage') 

    return render(request,'dashboard_radiologist.html',{'user':user,'notification':notification})

def dashboard_patient(request):
    return render(request,'dashboard_patient.html')

def dashboard_receptionist(request):

    notification = cache.get("dashboard_receptionist", [])[::-1]

    return render(request,'dashboard_receptionist.html',{'notification':notification})

def profile_billing(request):
    return render(request,'profile_billing.html')

def profile_headnurse(request):
    return render(request,'profile_headnurse.html')

def profile_nurse(request):
    return render(request,'profile_nurse.html')

def profile_pathologist(request):
    return render(request,'profile_pathologist.html')

def profile_pharmacist(request):
    return render(request,'profile_pharmacist.html')

def profile_radiologist(request):
    return render(request,'profile_radiologist.html')

def profile_patient(request):
    return render(request,'profile_patient.html')

def profile_receptionist(request):
    return render(request,'profile_receptionist.html')

def edit_billing(request):
    return render(request,'edit_billing.html')

def edit_headnurse(request):
    return render(request,'edit_headnurse.html')

def edit_nurse(request):
    return render(request,'edit_nurse.html')

def edit_pathologist(request):
    return render(request,'edit_pathologist.html')

def edit_pharmacist(request):
    return render(request,'edit_pharmacist.html')

def edit_radiologist(request):
    return render(request,'edit_radiologist.html')

def edit_patient(request, patient_id):
    patient = get_object_or_404(PatientDetails, id=patient_id)  # Fetch patient by ID
    tpa_list = Tpa.objects.all()
    symptom_types = sym_type.objects.all()
    symtitle = sym_head.objects.all()
    charge_categories = ChargeCategory.objects.filter(charge_type__opd=1)
    charges = Charges.objects.all()
    opd = Opd.objects.filter(patient=patient).first()

    if request.method == "POST":
        patient.name = request.POST.get("patientName")
        patient.guardian_name = request.POST.get("guardianName")
        patient.gender = request.POST.get("gender")
        patient.date_of_birth = request.POST.get("dob")
        patient.age=request.POST.get("age")
        patient.blood_group = request.POST.get("bloodGroup")
        patient.marital_status = request.POST.get("maritalStatus")
        patient.phone_number = request.POST.get("phone")
        patient.email = request.POST.get("email")
        patient.address = request.POST.get("address")
        patient.remarks = request.POST.get("remarks")
        patient.allergies = request.POST.get("allergies")
        patient.national_id = request.POST.get("nationalID")
        patient.alternative_number = request.POST.get("alternateNumber")
        
        # Handle TPA selection
        tpa_name = request.POST.get("tpa")
        tpa_id = request.POST.get("tpaID")
        patient.tpa = tpa_name
        patient.tpa_id = tpa_id
        patient.tpa_validity = request.POST.get("TPAValidity")

        # Handle patient picture
        if request.FILES.get("patientPic"):
            patient.photo = request.FILES.get("patientPic")

        patient.save()
        messages.success(request, "Patient details updated successfully!")
        return redirect("opd_patient_edit", opd.id)  # Redirect to patient list or any other relevant page

    context = {
        "opd": {"patient": patient},  # Keeping variable structure same as in template
        "tpa_list": tpa_list,
        'symptom_types': symptom_types,
        'sym': symtitle,
        'charge_categories': charge_categories,
        'charges': charges,
    }
    return render(request, "opd_patient_edit.html",context)

def edit_receptionist(request):
    return render(request,'edit_receptionist.html')

def edit_view_billing(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_billing')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_billing')
        
        if Billing.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_billing')
        
        if Billing.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_billing')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None
        if file:
            user.file = file

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_billing')

    return render(request, 'edit_billing.html', {
        'user': user,
    })


def edit_view_headnurse(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_headnurse')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_headnurse')
        
        if HeadNurse.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_headnurse')
        
        if HeadNurse.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_headnurse')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
            
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None

        if file:
            user.file = file

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_headnurse')

    return render(request, 'edit_headnurse.html', {
        'user': user,
    })


def edit_view_nurse(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_nurse')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_nurse')
        
        if Nurse.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_nurse')
        
        if Nurse.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_nurse')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None
        if file:
            user.file = file
        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_nurse')

    return render(request, 'edit_nurse.html', {
        'user': user,
    })


def edit_view_pathologist(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_pathologist')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_pathologist')
        
        if Pathologist.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_pathologist')
        
        if Pathologist.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_pathologist')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
            
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None

        if file:
            user.file = file

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_pathologist')

    return render(request, 'edit_pathologist.html', {
        'user': user,
    })


def edit_view_pharmacist(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_pharmacist')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_pharmacist')
        
        if Pharmacist.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_pharmacist')
        
        if Pharmacist.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_pharmacist')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None

        if file:
            user.file = file

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_pharmacist')

    return render(request, 'edit_pharmacist.html', {
        'user': user,
    })


def edit_view_radiologist(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_radiologist')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_radiologist')
        
        if Radiologist.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_radiologist')
        
        if Radiologist.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_radiologist')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None

        if file:
            user.file = file

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_radiologist')

    return render(request, 'edit_radiologist.html', {
        'user': user,
    })


def edit_view_patient(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_patient')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_patient')
        
        if Patient.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_patient')
        
        if Patient.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_patient')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None

        if file:
            user.file = file

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_patient')

    return render(request, 'edit_patient.html', {
        'user': user,
    })


def edit_view_receptionist(request):
    user = request.user  
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()


    if request.method == 'POST':
        first_name = request.POST.get('first_name')  
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        contact_number = request.POST.get('phone_number', '').strip()
        file = request.FILES.get('file')
        
        try:
            email_validator(email)
        except:
            messages.error(request, "Invalid email format")
            return redirect('edit_receptionist')

        try:
            phone_number_validator(contact_number)
        except:
            messages.error(request, 'Phone number must be exactly 10 digits')
            return redirect('edit_receptionist')
        
        if Receptionist.objects.filter(username=username).exclude(id=user.id).exists():
            messages.error(request, 'Username already exists')
            return redirect('edit_receptionist')
        
        if Receptionist.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, 'Email already exists')
            return redirect('edit_receptionist')


        if first_name:
            user.first_name = first_name  
        if last_name:
            user.last_name = last_name  

        if email:
            user.email = email
        if username:
            user.username = username
        if contact_number:
            user.phone_number = contact_number
        if request.POST.get('delete_file') == 'true':
            if user.file:
                default_storage.delete(user.file.path)
                user.file = None

        if file:
            user.file = file

        user.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('profile_receptionist')

    return render(request, 'edit_receptionist.html', {
        'user': user,
    })


@csrf_exempt
def ajax_validate_edit_receptionist(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )



    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Receptionist.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Receptionist.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })



        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})

@csrf_exempt
def ajax_validate_edit_billing(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )


    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Billing.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Billing.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })



        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})


@csrf_exempt
def ajax_validate_edit_headnurse(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )
    

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if HeadNurse.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if HeadNurse.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })



        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})


@csrf_exempt
def ajax_validate_edit_nurse(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Nurse.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Nurse.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })



        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})


@csrf_exempt
def ajax_validate_edit_pathologist(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Pathologist.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Pathologist.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })



        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})


@csrf_exempt
def ajax_validate_edit_pharmacist(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Pharmacist.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Pharmacist.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })



        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})


@csrf_exempt
def ajax_validate_edit_radiologist(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Radiologist.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Radiologist.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })



        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})


@csrf_exempt
def ajax_validate_edit_patient(request):
    phone_number_validator = RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')
    email_validator = EmailValidator()
    username_validator = RegexValidator(
    r'^(?=.*[A-Za-z])[A-Za-z0-9@_]{8,}$', 
    'Username must be at least 8 characters long and contain letters.'
    )

    if request.method == 'POST':
        field = request.POST.get("field")
        value = request.POST.get("value")
        user = request.user

        if not field or not value:
            return JsonResponse({"valid": False, "message": "Invalid input. Field or value is missing."})

        if field == "email":
            try:
                email_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Invalid email format."})
            if Patient.objects.filter(email=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Email already exists."})

        elif field == "username":
            if Patient.objects.filter(username=value).exclude(id=user.id).exists():
                return JsonResponse({"valid": False, "message": "Username already exists."})
            try:
                username_validator(value)
            except:
                return JsonResponse({"valid": False, "message": "Username must be at least 8 characters long and contain letters." })

        elif field == "phoneNumber":  
            try:
                phone_number_validator(value)
            except Exception as e:
                return JsonResponse({"valid": False, "message": "Phone number must be exactly 10 digits."})

        else:
            return JsonResponse({"valid": False, "message": "Unknown field."})

        
        return JsonResponse({"valid": True, "message": ""})

    return JsonResponse({"valid": False, "message": "Invalid request."})


def reset_billing(request):
    return render(request,'reset_billing.html')

def reset_headnurse(request):
    return render(request,'reset_headnurse.html')

def reset_nurse(request):
    return render(request,'reset_nurse.html')

def reset_pathologist(request):
    return render(request,'reset_pathologist.html')

def reset_pharmacist(request):
    return render(request,'reset_pharmacist.html')

def reset_radiologist(request):
    return render(request,'reset_radiologist.html')

def reset_patient(request):
    return render(request,'reset_patient.html')

def reset_receptionist(request):
    return render(request,'reset_receptionist.html')

def resetpassword_billing(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('reset_accountant')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('reset_accountant')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('reset_accountant')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('reset_accountant')  

    messages.error(request, 'Your password update failed.')
    return redirect('reset_accountant')  

def resetpassword_headnurse(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('reset_accountant')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('reset_accountant')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('reset_accountant')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('reset_accountant')  

    messages.error(request, 'Your password update failed.')
    return redirect('reset_accountant')  

def resetpassword_nurse(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('reset_nurse')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('reset_nurse')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('reset_nurse')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('reset_nurse')  

    messages.error(request, 'Your password update failed.')
    return redirect('reset_nurse')  

def resetpassword_pathologist(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('_accountant')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('_accountant')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('reset_accountant')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('reset_accountant')  

    messages.error(request, 'Your password update failed.')
    return redirect('reset_accountant')  

def resetpassword_pharmacist(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('reset_accountant')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('reset_accountant')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('reset_accountant')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('reset_accountant')  

    messages.error(request, 'Your password update failed.')
    return redirect('reset_accountant')  

def resetpassword_radiologist(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('reset_accountant')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('reset_accountant')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('reset_accountant')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('reset_accountant')  

    messages.error(request, 'Your password update failed.')
    return redirect('reset_accountant')  

def resetpassword_patient(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('reset_patient')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('reset_patient')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('reset_patient')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('reset_patient')  

    messages.error(request, 'Your password update failed.')
    return redirect('reset_patient')  

def resetpassword_receptionist(request):
    user= request.user
    if request.method == 'POST':
        current_password = request.POST.get('curpassword', '').strip()
        new_password = request.POST.get('npassword', '').strip()
        confirm_password = request.POST.get('cpassword', '').strip()


        if not check_password(current_password, user.password):
            messages.error(request, 'Incorrect current password.')
            return redirect('reset_receptionist')  

        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('reset_receptionist')  

        if not is_password_valid(new_password):
            messages.error(
                request,
                "Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character."
            )
            return redirect('reset_receptionist')  

        user.password = make_password(new_password)
        user.save()

        messages.success(request, 'Your password has been updated successfully.')
        return redirect('reset_receptionist')  

    messages.error(request, 'Your password update failed.')
    return redirect('reset_receptionist')  


def front_office(request):

    purposes = list(Purpose.objects.all())  
    purposes.reverse()  

    complaint_types = list(ComplaintType.objects.all())
    complaint_types.reverse()  

    sources = list(Source.objects.all())
    sources.reverse()  

    user_role = request.session.get('role', '')
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    else:
        base_template = 'index.html'  

    return render(request, 'front_office.html', {
        'purposes': purposes,
        'complaint_types': complaint_types,
        'sources': sources or [],
        'base_template': base_template, 
    })

def add_purpose(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            purposes = data.get('purposes', [])

            if not purposes:
                return JsonResponse({'message': 'At least one purpose must be provided'}, status=400)

            for purpose_data in purposes:
                name = purpose_data.get('name')
                description = purpose_data.get('description', '')  # Default to empty string if not provided

                if name:  # Only check if name is provided
                    Purpose.objects.create(name=name, description=description)
                else:
                    return JsonResponse({'message': 'Name is required for purpose'}, status=400)

            return JsonResponse({'message': 'Purposes added successfully'})
        except json.JSONDecodeError:
            return JsonResponse({'message': 'Invalid JSON format'}, status=400)

def add_complaint_type(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            complaint_types = data.get('complaint_types', [])

            if not complaint_types:
                return JsonResponse({'message': 'At least one complaint type must be provided'}, status=400)

            for complaint_type_data in complaint_types:
                name = complaint_type_data.get('name')
                description = complaint_type_data.get('description', '')  # Default to empty string

                if name:  # Only check if name is provided
                    ComplaintType.objects.create(name=name, description=description)
                else:
                    return JsonResponse({'message': 'Name is required for complaint type'}, status=400)

            return JsonResponse({'message': 'Complaint types added successfully'})
        except json.JSONDecodeError:
            return JsonResponse({'message': 'Invalid JSON format'}, status=400) 

def add_source(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            sources = data.get('sources', [])

            if not sources:
                return JsonResponse({'message': 'At least one source must be provided'}, status=400)

            for source_data in sources:
                name = source_data.get('name')
                description = source_data.get('description', '')  # Default to empty string

                if name:  # Only check if name is provided
                    Source.objects.create(name=name, description=description)
                else:
                    return JsonResponse({'message': 'Name is required for source'}, status=400)

            return JsonResponse({'message': 'Sources added successfully'})
        except json.JSONDecodeError:
            return JsonResponse({'message': 'Invalid JSON format'}, status=400) 
        
def delete_purpose(request, id):
    if request.method == 'POST':
        try:
            purpose = Purpose.objects.get(id=id)
            purpose.delete()
            return JsonResponse({"success": True})
        except Purpose.DoesNotExist:
            return JsonResponse({"success": False, "message": "Purpose not found"})
    

def delete_complaint_type(request, id):
    if request.method == 'POST':  
        try:
            complaint_type = get_object_or_404(ComplaintType, id=id)
            complaint_type.delete()
            return JsonResponse({'success': True, 'message': 'Complaint Type deleted successfully'})
        except ComplaintType.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Complaint Type not found'}, status=404)
    else:
        return JsonResponse({'success': False, 'message': 'Invalid request method. Use POST.'}, status=405)


# Delete Source
def delete_source(request, id):
    if request.method == 'POST':
        try:
            source = Source.objects.get(id=id)
            source.delete()
            return JsonResponse({"success": True})
        except Source.DoesNotExist:
            return JsonResponse({"success": False, "message": "Source not found"})

@csrf_exempt
def update_purpose(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        purpose_id = data.get('id')
        purpose_name = data.get('name')
        purpose_description = data.get('description')

        try:
            purpose = Purpose.objects.get(id=purpose_id)
            purpose.name = purpose_name
            purpose.description = purpose_description
            purpose.save()
            return JsonResponse({'status': 'success', 'message': 'Purpose updated successfully!'})
        except Purpose.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Purpose not found!'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request method.'})


@csrf_exempt
def update_complaint_type(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        complaint_id = data.get('id')
        complaint_name = data.get('name')
        complaint_description = data.get('description')

        try:
            complaint = ComplaintType.objects.get(id=complaint_id)
            complaint.name = complaint_name
            complaint.description = complaint_description
            complaint.save()
            return JsonResponse({'status': 'success', 'message': 'Complaint Type updated successfully!'})
        except ComplaintType.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Complaint Type not found!'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request method.'})


@csrf_exempt
def update_source(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        source_id = data.get('id')
        source_name = data.get('name')
        source_description = data.get('description')

        try:
            source = Source.objects.get(id=source_id)
            source.name = source_name
            source.description = source_description
            source.save()
            return JsonResponse({'status': 'success', 'message': 'Source updated successfully!'})
        except Source.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Source not found!'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request method.'})


def leavetype(request):

    query = request.GET.get('search', '')
    sort_order = request.GET.get('sort',  None) 

    leavetypes = LeaveType.objects.all()
    if query:
        leavetypes = leavetypes.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
    if sort_order == 'asc':
        leavetypes = LeaveType.objects.all().order_by('leave_type')
    elif sort_order == 'desc':
        leavetypes = LeaveType.objects.all().order_by('-leave_type')
    else:
        leavetypes = LeaveType.objects.all().order_by('-id')

    paginator = Paginator(leavetypes, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")
    
    return render(request, 'leave_type.html', {'leavetypes': page_obj, 'page_obj': page_obj, 'sort_order': sort_order, 'query': query, 'template_name':template_name})

def add_leavetype(request):
    if request.method == 'POST':
        leave_type = request.POST.get('leave_type', '').strip()

        if not leave_type:
            messages.error(request, 'Leave Type name is required!')
        else:
            if LeaveType.objects.filter(leave_type=leave_type).exists():
                messages.error(request, 'A leave type with this name already exists!')
            else:
                try:
                    LeaveType.objects.create(leave_type=leave_type)
                    messages.success(request, 'Leave Type added successfully!')
                    return redirect('leave-type')
                except Exception as e:
                    messages.error(request, f'An error occurred: {str(e)}')

        return redirect('leave-type')
    
def edit_leavetype(request):
    if request.method == 'POST':
        leave_id = request.POST.get('id')
        leave_type = request.POST.get('leave_type', '').strip()

        if not leave_type:
            messages.error(request, 'Leave Type name is required!')
        else:
            try:
                leave = LeaveType.objects.get(id=leave_id)

                if LeaveType.objects.filter(leave_type=leave_type).exclude(id=leave_id).exists():
                    messages.error(request, 'A leave type with this name already exists!')
                else:
                    leave.leave_type = leave_type
                    leave.save()
                    messages.success(request, 'Leave Type updated successfully!')
            except LeaveType.DoesNotExist:
                messages.error(request, 'Leave Type not found!')

        return redirect('leave-type')

def delete_leavetype(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            leave_id = data.get('id')

            leave = LeaveType.objects.get(id=leave_id)
            leave.delete()

            messages.success(request, 'Leave Type deleted successfully!')
            return JsonResponse({'success': True, 'message': 'Leave Type deleted successfully!'})

        except LeaveType.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Leave Type not found!'})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
def department(request):

    query = request.GET.get('search', '')
    sort_order = request.GET.get('sort',  None) 

    departments = Department.objects.all()
    if query:
        departments = departments.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
    if sort_order == 'asc':
        departments = Department.objects.all().order_by('department')
    elif sort_order == 'desc':
        departments = Department.objects.all().order_by('-department')
    else:
        departments = Department.objects.all().order_by('-id')

    paginator = Paginator(departments, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")
    
    return render(request, 'department.html', {'departments': page_obj, 'page_obj': page_obj, 'sort_order': sort_order, 'query': query, 'template_name':template_name})

def add_department(request):
    if request.method == 'POST':
        department_name = request.POST.get('department', '').strip()

        if not department_name:
            messages.error(request, 'Department name is required!')
        else:
            if Department.objects.filter(department=department_name).exists():
                messages.error(request, 'A department with this name already exists!')
            else:
                try:
                    Department.objects.create(department=department_name)
                    messages.success(request, 'Department added successfully!')
                    return redirect('department')
                except Exception as e:
                    messages.error(request, f'An error occurred: {str(e)}')

        return redirect('department')

def edit_department(request):
    if request.method == 'POST':
        department_id = request.POST.get('id')
        department_name = request.POST.get('department', '').strip()

        if not department_name:
            messages.error(request, 'Department name is required!')
        else:
            try:
                department = Department.objects.get(id=department_id)

                if Department.objects.filter(department=department_name).exclude(id=department_id).exists():
                    messages.error(request, 'A department with this name already exists!')
                else:
                    department.department = department_name
                    department.save()
                    messages.success(request, 'Department updated successfully!')
            except Department.DoesNotExist:
                messages.error(request, 'Department not found!')

        return redirect('department')

def delete_department(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            department_id = data.get('id')
            
            department = Department.objects.get(id=department_id)
            department.delete()

            messages.success(request, 'Department deleted successfully!')
            return JsonResponse({'success': True, 'message': 'Department deleted successfully!'})

        except Department.DoesNotExist:
            messages.error(request, 'Department not found!')
            return JsonResponse({'success': False, 'error': 'Department not found!'})

        except Exception as e:
            messages.error(request, f'Error deleting department: {str(e)}')
            return JsonResponse({'success': False, 'error': str(e)})
    
def designation(request):

    query = request.GET.get('search', '')
    sort_order = request.GET.get('sort',  None) 

    designations = Designation.objects.all()
    if query:
        designations = designations.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
    if sort_order == 'asc':
        designations = Designation.objects.all().order_by('name')
    elif sort_order == 'desc':
        designations = Designation.objects.all().order_by('-name')
    else:
        designations = Designation.objects.all().order_by('-id')

    paginator = Paginator(designations, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")
    
    return render(request, 'designation.html', {'designations': page_obj, 'page_obj': page_obj, 'sort_order': sort_order, 'query': query, 'template_name':template_name})

def add_designation(request):
    if request.method == 'POST':
        designation_name = request.POST.get('designation', '').strip()

        if not designation_name:
            messages.error(request, 'Designation name is required!')
        else:
            if Designation.objects.filter(name=designation_name).exists():
                messages.error(request, 'A designation with this name already exists!')
            else:
                try:
                    Designation.objects.create(name=designation_name)
                    messages.success(request, 'Designation added successfully!')
                    return redirect('designation')
                except Exception as e:
                    messages.error(request, f'An error occurred: {str(e)}')

        return redirect('designation')

def edit_designation(request):
    if request.method == 'POST':
        designation_id = request.POST.get('id')
        designation_name = request.POST.get('designation', '').strip()

        if not designation_name:
            messages.error(request, 'Designation name is required!')
        else:
            try:
                designation = Designation.objects.get(id=designation_id)

                if Designation.objects.filter(name=designation_name).exclude(id=designation_id).exists():
                    messages.error(request, 'A designation with this name already exists!')
                else:
                    designation.name = designation_name
                    designation.save()
                    messages.success(request, 'Designation updated successfully!')
            except Designation.DoesNotExist:
                messages.error(request, 'Designation not found!')

        return redirect('designation')

def delete_designation(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            designation_id = data.get('id')
            
            designation = Designation.objects.get(id=designation_id)
            designation.delete()
            
            messages.success(request, 'Designation deleted successfully!')

            return JsonResponse({'success': True})
        
        except Designation.DoesNotExist:
            messages.error(request, 'Designation not found!')
            return JsonResponse({'success': False, 'error': 'Designation not found!'})
        
        except Exception as e:
            messages.error(request, f'Error deleting designation: {str(e)}')
            return JsonResponse({'success': False, 'error': str(e)})
    
def specialist(request):

    query = request.GET.get('search', '')
    sort_order = request.GET.get('sort',  None) 

    specialists = Specialist.objects.all()
    if query:
        specialists = specialists.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
    if sort_order == 'asc':
        specialists = Specialist.objects.all().order_by('name')
    elif sort_order == 'desc':
        specialists = Specialist.objects.all().order_by('-name')
    else:
        specialists = Specialist.objects.all().order_by('-id')

    paginator = Paginator(specialists, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")
    
    return render(request, 'specialist.html', {'specialists': page_obj, 'page_obj': page_obj, 'sort_order': sort_order, 'query': query, 'template_name':template_name})

def add_specialist(request):
    if request.method == 'POST':
        specialist_name = request.POST.get('name', '').strip()

        if not specialist_name:
            messages.error(request, 'Specialist name is required!')
        else:
            if Specialist.objects.filter(name=specialist_name).exists():
                messages.error(request, 'A specialist with this name already exists!')
            else:
                try:
                    Specialist.objects.create(name=specialist_name)
                    messages.success(request, 'Specialist added successfully!')
                    return redirect('specialist')
                except Exception as e:
                    messages.error(request, f'An error occurred: {str(e)}')

        return redirect('specialist')


def edit_specialist(request):
    if request.method == 'POST':
        specialist_id = request.POST.get('id')
        specialist_name = request.POST.get('name', '').strip()

        if not specialist_name:
            messages.error(request, 'Specialist name is required!')
        else:
            try:
                specialist = Specialist.objects.get(id=specialist_id)

                if Specialist.objects.filter(name=specialist_name).exclude(id=specialist_id).exists():
                    messages.error(request, 'A specialist with this name already exists!')
                else:
                    specialist.name = specialist_name
                    specialist.save()
                    messages.success(request, 'Specialist updated successfully!')
            except Specialist.DoesNotExist:
                messages.error(request, 'Specialist not found!')

        return redirect('specialist')


def delete_specialist(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            specialist_id = data.get('id')
            
            specialist = Specialist.objects.get(id=specialist_id)
            specialist.delete()
            
            messages.success(request, 'Specialist deleted successfully!')
            return JsonResponse({'success': True})
        
        except Specialist.DoesNotExist:
            messages.error(request, 'Specialist not found!')
            return JsonResponse({'success': False, 'error': 'Specialist not found!'})
        
        except Exception as e:
            messages.error(request, f'Error deleting specialist: {str(e)}')
            return JsonResponse({'success': False, 'error': str(e)})


def unit_type(request):
    user_role = request.session.get('role', '')
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    elif user_role == 'Receptionis':
        base_template = 'dashboard_receptionist.html'
    elif user_role == 'Accountant':
        base_template = 'dashboard_accountant.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Radiologist':
        base_template = 'dashboard_radiologist.html'
    elif user_role == 'Pathologist':
        base_template = 'dashboard_pathologist.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Nurse':
        base_template = 'dashboard_nurse.html'
    elif user_role == 'Head Nurse':
        base_template = 'dashboard_headnurse.html'
    elif user_role == "Receptionist":
        base_template = 'dashboard_receptionist.html'
    else:
        return redirect('loginpage')
    
    if request.method == "POST":
        unit_type = request.POST.get('unit_type')
        ut = UnitType(unit_type=unit_type)
        ut.save()

    unit = UnitType.objects.all().order_by("-id")

    paginator = Paginator(unit, 10)

    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request,"UnitType.html",{'unit':page_obj, "base_template":base_template})

def edit_unit(request, u):
    ut = UnitType.objects.get(id=u)
    if request.method == "POST":
        ut.unit_type  = request.POST.get('unit_type')
        ut.save()
        return redirect('unit_type')
    
def delete_unit(request, u):
    ut = UnitType.objects.get(id=u)
    ut.delete()
    return redirect('unit_type')

def tax_category(request):
    user_role = request.session.get('role', '')
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    elif user_role == 'Accountant':
        base_template = 'dashboard_accountant.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Radiologist':
        base_template = 'dashboard_radiologist.html'
    elif user_role == 'Pathologist':
        base_template = 'dashboard_pathologist.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Nurse':
        base_template = 'dashboard_nurse.html'
    elif user_role == 'Head Nurse':
        base_template = 'dashboard_headnurse.html'
    elif user_role == "Receptionist":
        base_template = 'dashboard_receptionist.html'
    else:
        return redirect('loginpage')

    if request.method == "POST":
        name = request.POST.get('name')
        per = request.POST.get('per')

        ut = TaxCategory(name=name, percentage=per)
        ut.save()

    Tax = TaxCategory.objects.all().order_by("-id")

    paginator = Paginator(Tax, 10)

    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request,"TaxCategory.html",{'tax':page_obj, "base_template": base_template})

def edit_tax(request, t):
    tax = TaxCategory.objects.get(id=t)
    if request.method == "POST":
        tax.name = request.POST.get('name')
        tax.percentage = request.POST.get('per')
        tax.save()
    return redirect('tax_category')

def delete_tax(request, t):
    tax = TaxCategory.objects.get(id=t)
    tax.delete()
    return redirect('tax_category')

def charge_type(request):
    user_role = request.session.get('role', '')
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    elif user_role == 'Accountant':
        base_template = 'dashboard_accountant.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Radiologist':
        base_template = 'dashboard_radiologist.html'
    elif user_role == 'Pathologist':
        base_template = 'dashboard_pathologist.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Nurse':
        base_template = 'dashboard_nurse.html'
    elif user_role == 'Head Nurse':
        base_template = 'dashboard_headnurse.html'
    elif user_role == "Receptionist":
        base_template = 'dashboard_receptionist.html'
    else:
        return redirect('loginpage')
    if request.method == "POST":
        charge_type = request.POST.get('charge_type')
        app = True if request.POST.get('appointment') else False
        opd = True if request.POST.get('opd') else False
        ipd = True if request.POST.get('ipd') else False
        pathology = True if request.POST.get('pathology') else False
        radiology = True if request.POST.get('radiology') else False
        blood_bank = True if request.POST.get('blood') else False
        ambulance = True if request.POST.get('ambulance') else False

        # Saving the data to the ChargeType model
        ut = ChargeType(charge_type=charge_type, appointment=app, opd=opd, ipd=ipd, pathology=pathology, 
                        radiology=radiology, blood=blood_bank, ambulance=ambulance)
        ut.save()


    charge =ChargeType.objects.all().order_by("-id")

    paginator = Paginator(charge, 10)

    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request,"ChargeType.html",{'charge':page_obj, "base_template": base_template})

def edit_chargetype(request, c):
    charge = ChargeType.objects.get(id=c)
    if request.method == "POST":
        charge.charge_type = request.POST.get('charge_type')
        charge.appointment = True if request.POST.get('appointment') else False
        charge.opd = True if request.POST.get('opd') else False
        charge.ipd = True if request.POST.get('ipd') else False
        charge.pathology = True if request.POST.get('pathology') else False
        charge.radiology = True if request.POST.get('radiology') else False
        charge.blood = True if request.POST.get('blood') else False
        charge.ambulance = True if request.POST.get('ambulance') else False
        charge.save()

    return redirect('charge_type')

def delete_chargetype(request, c):
    charge = ChargeType.objects.get(id=c)
    charge.delete()
    return redirect('charge_type')

def charge_category(request):
    user_role = request.session.get('role', '')
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    elif user_role == 'Accountant':
        base_template = 'dashboard_accountant.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Radiologist':
        base_template = 'dashboard_radiologist.html'
    elif user_role == 'Pathologist':
        base_template = 'dashboard_pathologist.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Nurse':
        base_template = 'dashboard_nurse.html'
    elif user_role == 'Head Nurse':
        base_template = 'dashboard_headnurse.html'
    elif user_role == "Receptionist":
        base_template = 'dashboard_receptionist.html'
    else:
        return redirect('loginpage')

    if request.method == "POST":

        ch = request.POST.get('charge_type')
        charge_type = ChargeType.objects.get(id=ch)
        name = request.POST.get('name')
        discreption = request.POST.get('desc')

        # Saving the data to the ChargeType model
        ut = ChargeCategory(charge_type=charge_type,name=name, description=discreption)
        ut.save()

    all_charge_type = ChargeType.objects.all().order_by("-id")
    charge = ChargeCategory.objects.all().order_by("-id")

    paginator = Paginator(charge, 10)

    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request,"ChargeCategory.html",{'charge':page_obj, "charge_type": all_charge_type, "base_template": base_template})


def edit_charge_category(request, c):
    charge = ChargeCategory.objects.get(id=c)
    if request.method == "POST":
        ch = request.POST.get('charge_type')
        charge.charge_type = ChargeType.objects.get(id=ch)
        charge.name = request.POST.get('name')
        charge.description = request.POST.get('desc')
        charge.save()

    return redirect('charge_category')

def delete_charge_category(request, c):
    charge = ChargeCategory.objects.get(id=c)
    charge.delete()
    return redirect('charge_category')

def hospital_charges(request):
    unit_type = UnitType.objects.all().order_by("-id")
    tax_category = TaxCategory.objects.all().order_by("-id")
    charge_type = ChargeType.objects.all().order_by("id")
    charge_category = ChargeCategory.objects.all().order_by("id")

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    elif user_role == 'Accountant':
        base_template = 'dashboard_accountant.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Radiologist':
        base_template = 'dashboard_radiologist.html'
    elif user_role == 'Pathologist':
        base_template = 'dashboard_pathologist.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Nurse':
        base_template = 'dashboard_nurse.html'
    elif user_role == 'Head Nurse':
        base_template = 'dashboard_headnurse.html'
    elif user_role == "Receptionist":
        base_template = 'dashboard_receptionist.html'
    else:
        return redirect('loginpage')

    if request.method  == "POST":
        ch_type = request.POST.get("chargeType")
        uty_type = request.POST.get("unitType")
        tx_category = request.POST.get("taxCategory")
        ch_category = request.POST.get("chargeCategory")
        ch_name = request.POST.get("chargeName")
        st_charge = request.POST.get("standardCharge")
        tax = request.POST.get("tax")
        desc = request.POST.get("desc")
        h_ins = request.POST.get("h_insurance", None)
        s_ins = request.POST.get("s_insurance", None)
        fed = request.POST.get("fed", None)
        cghs = request.POST.get("cghs",  None)


        ch_type_tbl = ChargeType.objects.get(id=ch_type)
        uty_type_tbl = UnitType.objects.get(id=uty_type)
        tx_category_tbl = TaxCategory.objects.get(id=tx_category)
        ch_category_tbl = ChargeCategory.objects.get(id=ch_category)


        ch = Charges(charge_type=ch_type_tbl, charge_category=ch_category_tbl, unit_type=uty_type_tbl.unit_type,charge_name=ch_name,tax_category=tx_category_tbl, tax_percentage=tx_category_tbl.percentage, standard_charge=st_charge,description=desc, health_insurance=h_ins, star_insurance=s_ins, idhs_federal=fed,cghs=cghs)
        
        ch.save()
        redirect('hospital_charges')

    charges = Charges.objects.all().order_by("-id")
    paginator = Paginator(charges, 10)

    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request,"HospitalCharges.html",{"unit_type": unit_type, "tax_category": tax_category, "charge_type": charge_type, "charge_category": charge_category, "charges":page_obj, "base_template":base_template})


def edit_charges(request, c):
    charge = Charges.objects.get(id=c)
    if request.method == "POST":
        ch_type = request.POST.get("chargeType")
        uty_type = request.POST.get("unitType")
        tx_category = request.POST.get("taxCategory")
        ch_category = request.POST.get("chargeCategory")
        charge.charge_name = request.POST.get("chargeName")
        charge.standard_charge = request.POST.get("standardCharge")
        charge.tax_percentage = request.POST.get("tax")
        charge.description = request.POST.get("desc")
        h_ins = request.POST.get("h_insurance")
        if h_ins:
            charge.health_insurance=h_ins
        s_ins = request.POST.get("s_insurance")
        if s_ins:
            charge.star_insurance = s_ins
        fed = request.POST.get("fed")
        if fed:
            charge.idhs_federal = fed
        cghs = request.POST.get("cghs")
        if cghs:
            charge.cghs = cghs
        charge.charge_type = ChargeType.objects.get(id=ch_type)
        ut = UnitType.objects.get(id=uty_type)
        charge.unit_type = ut.unit_type
        charge.tax_category = TaxCategory.objects.get(id=tx_category)
        charge.charge_category = ChargeCategory.objects.get(id=ch_category)
        charge.save()

    return redirect('hospital_charges')

def delete_charges(request, c):
    charge = Charges.objects.get(id=c)
    charge.delete()
    return redirect('hospital_charges')


def pathology(request):
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'new')  # Default to "new" (newest first)
    sort_field = request.GET.get('sort_field', 'name')  # Default to sorting by name

    # Validate sort_field to ensure it is a valid field
    valid_sort_fields = ['name', 'id']
    if sort_field not in valid_sort_fields:
        sort_field = 'name'

    categories = PathologyCategory.objects.all()
    if search_term:
        categories = categories.filter(name__icontains=search_term)

    # Apply sorting based on the sort order and sort field
    if sort_order == 'asc':
        categories = categories.order_by(sort_field)  # Sort by the specified field ascending
    elif sort_order == 'desc':
        categories = categories.order_by(f'-{sort_field}')  # Sort by the specified field descending
    elif sort_order == 'new':
        categories = categories.order_by('-id')  # Newest first by ID

    # Paginate the categories (4 categories per page)
    paginator = Paginator(categories, 4)
    page_number = request.GET.get('page', 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    units = Unit.objects.all()

    return render(request, 'pathology.html', {
        'page_obj': page_obj,
        'units': units,
        'search_term': search_term,
        'sort_order': sort_order,
        'sort_field': sort_field,
        'pagination_data': pagination_data,
    })

@csrf_exempt
def add_category(request):
    if request.method == "POST":
        category_name = None
        try:
            if request.content_type == "application/json":
                # Parse JSON payload
                data = json.loads(request.body)
                category_name = data.get('name', '').strip()
            else:
                # Parse form data
                category_name = request.POST.get('category_name', '').strip()
        except Exception as e:
            messages.error(request, f"Error parsing request: {str(e)}")
            return redirect("pathology")  # Redirect to the page where the message will be shown

        if not category_name:
            messages.error(request, "Category name is required.")
            return redirect("pathology")

        # Check for duplicate category
        if PathologyCategory.objects.filter(name__iexact=category_name).exists():
            messages.error(request, "Category with this name already exists.")
            return redirect("pathology")

        try:
            # Save the category
            category = PathologyCategory(name=category_name)
            category.save()
          #  messages.success(request, "Category added successfully!")

            # After saving, redirect to the pathology view
            return redirect("pathology")  # Redirect to the pathology page after creating the category
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return redirect("pathology")

    # If the request method is not POST, redirect to pathology
    return redirect("pathology")

def add_unit(request):
    if request.method == 'POST':
        unit_name = request.POST.get('name')
        
        
        if Unit.objects.filter(name__iexact=unit_name).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')
        if unit_name:  # Validate input
            Unit.objects.create(name=unit_name)
          #  messages.success(request, "Unit added successfully!")
            return redirect('units')  # Redirect to the unit list page after creation

        messages.error(request, "Unit name is required.")  # Error message if the unit name is missing

        if Unit.objects.filter(name__iexact=unit_name).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')
    # Fetch all units, ordered by id in ascending order (oldest first)
    units = Unit.objects.all().order_by('id')  # Ascending order (oldest units first)

    return render(request, 'units.html', {'units': units})  # Pass units to the template

def units(request):
    # Get the search term and sort order from the query parameters
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'asc')  # Default to 'asc' if no sort order is provided
    sort_field = request.GET.get('sort_field', 'id')  # Default to sorting by 'id'

    # Fetch and filter units based on the search term
    units = Unit.objects.all()
    if search_term:
        units = units.filter(name__icontains=search_term)

       # Sort the units based on the sort order and field
    if sort_field == 'name':
        units = units.order_by('name' if sort_order == 'asc' else '-name')
    else:  # Default to sorting by ID (newest first)
        units = units.order_by('-id')


    # Paginate the units (4 units per page)
    paginator = Paginator(units, 4)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # Check if the request is AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        # Return only the updated units list if it's an AJAX request
        return render(request, 'units.html', {
            'page_obj': page_obj,
        })

    # Return the full page with the necessary data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    return render(request, 'units.html', {
        'page_obj': page_obj,         # Paginated units
        'search_term': search_term,   # Current search term
        'sort_order': sort_order,     # Current sort order
        'sort_field': sort_field,     # Current sort field
        'pagination_data': pagination_data,  # Additional pagination details
    })
    

def add_parameter_view(request):
    if request.method == "POST":
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
        
        if Parameter.objects.filter(name__iexact=parameter_name).exists():
            messages.error(request, "A parameter with this name already exists.")
            return redirect("add_parameter_view")

        try:
            unit = Unit.objects.get(id=unit_id)
            Parameter.objects.create(
                name=parameter_name,
                reference_range_from=reference_range_from,
                reference_range_to=reference_range_to,
                unit=unit,
                des=des,
            )
            #messages.success(request, "Parameter added successfully!")
            # Redirect and append query parameters manually
            return redirect(f"{request.path}?sort=new")
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all units for the dropdown
    units = Unit.objects.all()

    # Handle sorting and filtering for parameters
    sort_order = request.GET.get("sort", "new")  # Default to "new" (newest first)
    search_term = request.GET.get("query", "").strip()

    # Query all parameters and filter based on search
    parameters = Parameter.objects.all()
    if search_term:
        parameters = parameters.filter(
            Q(name__icontains=search_term) |
            Q(des__icontains=search_term)
        )

    # Adjust sorting based on the query parameter
    if sort_order == "asc":
        parameters = parameters.order_by("name")
    elif sort_order == "desc":
        parameters = parameters.order_by("-name")
    elif sort_order == "new":
        parameters = parameters.order_by("-id")  # Newest first by ID

    # Paginate parameters (4 entries per page)
    paginator = Paginator(parameters, 4)  # 4 items per page
    page_number = request.GET.get("page", 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data for the frontend
    pagination_data = {
        "has_previous": page_obj.has_previous(),
        "previous_page_number": page_obj.previous_page_number() if page_obj.has_previous() else None,
        "current_page": page_obj.number,
        "has_next": page_obj.has_next(),
        "next_page_number": page_obj.next_page_number() if page_obj.has_next() else None,
    }

    # Render the template
    return render(request, "parameter.html", {
        "units": units,               # Pass all units for the dropdown
        "parameters": page_obj,       # Paginated and sorted parameters
        "sort_order": sort_order,     # Current sort order
        "search_term": search_term,   # Current search query
        "pagination_data": pagination_data,  # Data for pagination controls
    })

def edit_parameter_view(request, parameter_id):
    # Fetch the parameter to edit
    parameter = get_object_or_404(Parameter, id=parameter_id)

    if request.method == "POST":
        # Get form data from the POST request
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
       
        #if Parameter.objects.filter(name__iexact=parameter_name).exists():
          #  messages.error(request, "A parameter with this name already exists.")
          #  return redirect("add_parameter_view")

        # Check if all required fields are filled
        #if not parameter_name or not reference_range_from or not reference_range_to or not unit_id or not description:
         #   messages.error(request, "All fields are required.")
          #  return redirect("edit_parameter_view", parameter_id=parameter.id)

        try:
            # Fetch unit and update parameter details
            unit = Unit.objects.get(id=unit_id)

            parameter.name = parameter_name
            parameter.reference_range_from = reference_range_from
            parameter.reference_range_to = reference_range_to
            parameter.des = des

            parameter.unit = unit
            parameter.save()
            print(parameter.des)

            # Show success message and redirect
            #messages.success(request, "Parameter updated successfully!")
            return redirect("add_parameter_view")  # Adjust the redirect target as necessary
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all available units for the dropdown
    units = Unit.objects.all()

    return render(request, "parameter.html", {
        "parameter": parameter,  # Pass the existing parameter to pre-fill the form
        "units": units,   
                 "is_edit": True,  # Indicates the form is for editing
   # Pass the list of units for the dropdown
    })

def delete_parameter_view(request, parameter_id):
    if request.method == "POST":
        try:
            parameter = get_object_or_404(Parameter, id=parameter_id)
            parameter.delete()
            return JsonResponse({"status": "success", "message": "Parameter deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

def update_unit(request):
    if request.method == 'POST':
        # Get the unit ID and new name from the POST request
        unit_id = request.POST.get('id')
        new_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=new_name).exclude(id=unit_id).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')

        # Check if both values are provided
        if unit_id and new_name:
            # Fetch the Unit object and update it
            unit = get_object_or_404(Unit, id=unit_id)
            unit.name = new_name
            unit.save()  # Save the updated unit

            # Add a success message
            #messages.success(request, "Unit updated successfully!")

            return redirect('units')  # Redirect to the unit list page

        # Add an error message if ID or name is missing
        messages.error(request, "Both unit ID and new name are required.")

    return HttpResponse("Invalid request", status=400)



def edit_category1(request, id):
    category = get_object_or_404(PathologyCategory, id=id)

    if request.method == 'POST':
        name = request.POST.get('category_name', '').strip()

        if not name:
           # messages.error(request, 'Category name is required!')
            return render(request, 'pathology.html', {'category': category})

        if PathologyCategory.objects.filter(name=name).exclude(id=id).exists():
           # messages.error(request, 'A category with this name already exists!')
            return render(request, 'pathology.html', {'category': category})

        try:
            category.name = name
            category.save()
           # messages.success(request, 'Category updated successfully!')
            return redirect('pathology')
        except Exception as e:
            messages.error(request, f'Error updating category: {e}')

    return render(request, 'pathology.html', {'category': category})

@csrf_exempt  # You may want to remove this for security
def delete_category1(request, id):
    if request.method == "POST":
        try:
            category = get_object_or_404(PathologyCategory, id=id)
            category.delete()
            return JsonResponse({"status": "success", "message": "Category deleted successfully."})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

def export_categories_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="pathology_categories.pdf"'

    # Create the PDF object
    p = canvas.Canvas(response)
    p.setFont("Helvetica", 12)

    # Fetch categories
    categories = PathologyCategory.objects.all()

    # Write content to the PDF
    y_position = 800
    p.drawString(100, y_position, "Pathology Categories")
    y_position -= 20
    p.drawString(100, y_position, "-" * 50)
    y_position -= 20

    for category in categories:
        p.drawString(100, y_position, f"ID: {category.id}, Name: {category.name}")
        y_position -= 20
        if y_position < 50:  # Ensure no content goes off the page
            p.showPage()
            p.setFont("Helvetica", 12)
            y_position = 800

    p.save()
    return response

def export_categories_excel(request):
    # Fetch data
    categories = PathologyCategory.objects.values('id', 'name')
    df = pd.DataFrame(categories)

    # Create Excel response
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="pathology_categories.xlsx"'

    # Write DataFrame to response
    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name="Categories")

    return response


def SymptomsHead(request):
    symtype = sym_type.objects.all()
    Data = sym_head.objects.all().order_by('-id')
    role_name = request.session.get('role', '')
    
    if request.method == "POST":
        heading = request.POST.get('SymptomHead')
        select = request.POST.get("select")
        Sym_type = sym_type.objects.get(id=select)
        description = request.POST.get('Description')
        Data = sym_head(
            sym_head=heading,
            symtype=Sym_type,
            description=description
        )
        Data.save()
        return redirect('SymptomsHead')
    
    search_query = request.GET.get('search', '')
    if search_query:
        Data = sym_head.objects.filter(symtype__symtype__icontains=search_query)
    
    if role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Head Nurse':
        template_name = 'dashboard_headnurse.html'
    elif role_name == 'Nurse':
        template_name = 'dashboard_nurse.html'
    else:
        template_name = 'dashboard_receptionist.html'

    return render(request, "Syn_head.html", {'symptomtype': symtype, 'Data': Data, 'template_name': template_name})

def check_symptom_head_existence(request):
    symptom_head = request.GET.get('symptomHead', '').strip()
    symptom_type = request.GET.get('symptomType', '')
    
    # Check if the symptom head exists for the selected symptom type
    exists = sym_head.objects.filter(sym_head__iexact=symptom_head, symtype_id=symptom_type).exists()
    
    # Return the result as JSON
    return JsonResponse({'exists': exists})
    
def edit_symptom_head(request):
    if request.method == 'POST':
        symptom_id = request.POST.get('symptom_id')
        symptom_head = get_object_or_404(sym_head, id=symptom_id)
        
        symptom_head.sym_head = request.POST.get('SymptomHead')
        symptom_head.symtype_id = request.POST.get('select')
        symptom_head.description = request.POST.get('Description')
        
        symptom_head.save()
        return redirect('SymptomsHead')
    else:
        return redirect('SymptomsHead')

def check_symptom_head_uniqueness(request):
    symptom_head = request.GET.get('symptomHead', '').strip()
    symptom_type = request.GET.get('symptomType', '')
    
    # Check if the symptom head exists for the selected symptom type (excluding the current symptom)
    exists = sym_head.objects.filter(sym_head__iexact=symptom_head, symtype_id=symptom_type).exists()
    
    # Return the result as JSON
    return JsonResponse({'exists': exists})
    
def remove_symptom_head(request,id):
    Data=sym_head.objects.get(id=id)
    Data.delete()
    return redirect('SymptomsHead')

def export_symptom_head(request):
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet.title = 'Symptoms Head'

    headers = ['Symptoms Head', 'Symptoms Type', 'Symptoms Description']
    sheet.append(headers)
    sheet.column_dimensions['A'].width = 40 
    sheet.column_dimensions['B'].width = 30  
    sheet.column_dimensions['C'].width = 50 

    data = sym_head.objects.all()
    for item in data:
        row = [
            item.sym_head,
            item.symtype.symtype if item.symtype else '',
            item.description
        ]
        sheet.append(row)
    response = HttpResponse(content_type='application/vnd.openpyxl.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=Symptoms Head List.xlsx'
    wb.save(response)
    return response
    
def pdf_symptom_head(request):
    symptoms_data = sym_head.objects.all()
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Symptoms Head List.pdf"'
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter
    p.setFont("Helvetica-Bold", 16)
    heading = "Symptoms Head List"
    heading_width = p.stringWidth(heading, "Helvetica-Bold", 16)
    p.drawString((width - heading_width) / 2, height - 50, heading)
    table_data = [["Symptoms Head", "Symptoms Type", "Symptoms Description"]]
    style = ParagraphStyle('normal', fontName='Helvetica', fontSize=9, leading=12)
    for symptom in symptoms_data:
        sym_head_text = symptom.sym_head
        sym_type_text = symptom.symtype.symtype if symptom.symtype else ''
        description_text = symptom.description if symptom.description else ''
        
        # Create Paragraph objects for wrapping text
        sym_head_paragraph = Paragraph(sym_head_text, style)
        sym_type_paragraph = Paragraph(sym_type_text, style)
        description_paragraph = Paragraph(description_text, style)
        
        table_data.append([sym_head_paragraph, sym_type_paragraph, description_paragraph])
    col_widths = [150, 150, 250]
    table = Table(table_data, colWidths=col_widths)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
    ]))
    y_position = height - 100
    table.wrapOn(p, width, height)
    table_height = table.wrap(width, y_position)[1]
    if table_height < y_position:
        table.drawOn(p, 50, y_position - table_height)
    else:
        table_split = table.split(width, y_position - 50)
        for split_table in table_split:
            split_table.wrapOn(p, width, height)
            split_table.drawOn(p, 50, y_position - table_height)
            p.showPage()
            y_position = height - 100

    p.save()
    return response

def SymptomsType(request):
    Data = sym_type.objects.all().order_by('-id')
    role_name = request.session.get('role', '')
    if request.method == 'POST':
        symptoms = request.POST.getlist('symptoms[]')
        existing_symptoms = sym_type.objects.values_list('symtype', flat=True)  # Fetch all existing symptoms
        
        # To store error messages
        error_messages = []
        
        for symptom in symptoms:
            symptom = symptom.strip()
            if symptom:
                if symptom in existing_symptoms:  # Check if symptom already exists
                    error_messages.append(f"{symptom} already exists.")
                else:
                    sym_type.objects.create(symtype=symptom)
        
        if error_messages:
            return JsonResponse({'status': 'error', 'errors': error_messages})
        
        return redirect('SymptomsType')

    query = request.GET.get('q', '')
    if query:
        Data = sym_type.objects.filter(symtype__icontains=query)

    if role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Head Nurse':
        template_name = 'dashboard_headnurse.html'
    elif role_name == 'Nurse':
        template_name = 'dashboard_nurse.html'
    else:
        template_name = 'dashboard_receptionist.html'

    return render(request, "Syn_type.html", {'Data': Data, 'template_name': template_name})

def check_symptom_exists(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        symptom = data.get('symptom', '').strip()

        # Check if the symptom already exists in the database
        exists = sym_type.objects.filter(symtype=symptom).exists()
        return JsonResponse({'exists': exists})

    return JsonResponse({'exists': False}, status=400)
    
def editSymptomsType(request):
    if request.method == 'POST':
        symptom_id = request.POST.get('id')
        new_symptom = request.POST.get('symptoms')
        # Retrieve the symptom by ID and update
        symptom = sym_type.objects.get(id=symptom_id)
        symptom.symtype = new_symptom
        symptom.save()
        return redirect('SymptomsType')

def check_symptom_existence(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        symptom_name = data.get('symptom')
        symptom_id = data.get('symptom_id')  # Get the symptom ID if it's an edit request
        
        # Exclude the current symptom being edited from the check
        if symptom_id:
            exists = sym_type.objects.exclude(id=symptom_id).filter(symtype=symptom_name).exists()
        else:
            exists = sym_type.objects.filter(symtype=symptom_name).exists()
        
        return JsonResponse({'exists': exists})
        
def removeSymptomsType(request,id):
    Data=sym_type.objects.get(id=id)
    Data.delete()
    return redirect('SymptomsType')

def export_symptoms_to_excel(request):
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet.title = "Symptoms Types"
    sheet.append(["Symptoms Type"])

    symptoms_data = sym_type.objects.all()

    for symptom in symptoms_data:
        sheet.append([symptom.symtype])
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=Symptoms Type List.xlsx'
    wb.save(response)
    return response

def export_symptoms_to_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Symptoms Type List.pdf"'
    c = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    # Set Heading
    c.setFont("Helvetica-Bold", 16)
    heading = "Symptoms Types List"
    heading_width = c.stringWidth(heading, "Helvetica-Bold", 10)
    c.drawString((width - heading_width) / 2, height - 50, heading)

    # Set up table data
    table_data = [["Symptoms Type"]]
    style = ParagraphStyle('normal', fontName='Helvetica', fontSize=9, leading=12)

    # Fetch symptoms data
    symptoms_data = sym_type.objects.all()
    for symptom in symptoms_data:
        sym_type_text = symptom.symtype if symptom.symtype else ''
        
        # Create a Paragraph for wrapping the text
        sym_type_paragraph = Paragraph(sym_type_text, style)
        
        table_data.append([sym_type_paragraph])

    # Set table styles
    col_widths = [500]
    table = Table(table_data, colWidths=col_widths)

    # Set table styling to match pdf_symptom_head
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),  # Set the background color for the header
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),  # Set the text color for the header
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),  # Align text to the left
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),  # Set header font to Helvetica-Bold
        ('FONTSIZE', (0, 0), (-1, 0), 14),  # Set header font size to 14
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),  # Add padding below header
        ('GRID', (0, 0), (-1, -1), 1, colors.black),  # Add a grid with black lines
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),  # Set content font to Helvetica
        ('FONTSIZE', (0, 1), (-1, -1), 9),  # Set content font size to 9
    ]))

    # Draw table on the canvas
    y_position = height - 100
    table.wrapOn(c, width, height)
    table_height = table.wrap(width, y_position)[1]

    # Handle table splitting across pages
    if table_height < y_position:
        table.drawOn(c, 50, y_position - table_height)
    else:
        table_split = table.split(width, y_position - 50)
        for split_table in table_split:
            split_table.wrapOn(c, width, height)
            split_table.drawOn(c, 50, y_position - table_height)
            c.showPage()
            y_position = height - 100

    c.showPage()
    c.save()
    return response

def vitals(request):
    query = request.GET.get('query', '')
    sort_field = request.GET.get('sort_field', '-id')
    sort_order = request.GET.get('sort', 'asc')

    vitals = Vitals.objects.all()

    # Filter vitals by name or reference range
    if query:
        vitals = vitals.filter(
            Q(vital_name__icontains=query) | Q(reference_range__icontains=query)
        )

    # Sort vitals based on the selected field and order
    if sort_field:
        vitals = vitals.order_by(f"{'-' if sort_order == 'desc' else ''}{sort_field}")

    # Paginate the results
    paginator = Paginator(vitals, 5)  # Show 5 items per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)


    role_name = request.session.get('role', '')

    if role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Pathologist':
        template_name = 'dashboard_pathologist.html'
    elif role_name == 'Radiologist':
        template_name = 'dashboard_radiologist.html'
    elif role_name == 'Receptionist':
        template_name = 'dashboard_receptionist.html'
    elif role_name == 'Nurse':
        template_name = 'dashboard_nurse.html'
    elif role_name == 'Head Nurse':
        template_name = 'dashboard_headnurse.html'
    elif role_name == 'Patient':
        template_name = 'dashboard_patient.html'
    else:
        template_name = 'index.html'


    return render(
        request,
        'vitals.html',
        {
            'vitals': page_obj,  
            'page_obj': page_obj,
            'query': query,
            'sort_order': sort_order,
            'sort_field': sort_field,
            'template_name': template_name
        },
    )


def finance_income_head(request):
    query = request.GET.get('search', '')
    sort_field = request.GET.get('sort_field', '-id')
    sort_order = request.GET.get('sort', 'asc')

    # Fetch all income entries
    incomes = IncomeHead.objects.all()

    # Filter incomes based on the query (search by income head, name, or invoice number)
    if query:
        incomes = incomes.filter(
            Q(income_head__icontains=query) |
            Q(name__icontains=query) |
            Q(invoice_number__icontains=query)
        )

    # Sort incomes based on the selected field and order
    if sort_field:
        incomes = incomes.order_by(f"{'-' if sort_order == 'desc' else ''}{sort_field}")

    # Paginate the results (5 items per page)
    paginator = Paginator(incomes, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    else:
        template_name = 'index.html'


    return render(
        request,
        'finance_income_head.html',
        {
            'incomes': page_obj,  
            'page_obj': page_obj,
            'query': query,
            'sort_order': sort_order,
            'sort_field': sort_field,
            'template_name': template_name
        },
    )


def finance_expense_head(request):
    query = request.GET.get('search', '')
    sort_field = request.GET.get('sort_field', '-id')
    sort_order = request.GET.get('sort', 'asc')

    # Fetch all expense entries
    expenses = ExpenseHead.objects.all()

    # Filter expenses based on the query (search by expense head)
    if query:
        expenses = expenses.filter(
            Q(expense_head__icontains=query) |
            Q(description__icontains=query)
        )

    # Sort expenses based on the selected field and order
    if sort_field:
        expenses = expenses.order_by(f"{'-' if sort_order == 'desc' else ''}{sort_field}")

    # Paginate the results (5 items per page)
    paginator = Paginator(expenses, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    else:
        template_name = 'index.html'


    return render(
        request,
        'finance_expense_head.html',
        {
            'expenses': page_obj,
            'page_obj': page_obj,
            'query': query,
            'sort_order': sort_order,
            'sort_field': sort_field,
            'template_name': template_name
        },
    )


@csrf_protect
def save_vital(request):
    if request.method == 'POST':
        vital_name = request.POST.get('vital_name').strip()
        from_value = request.POST.get('from_value')
        to_value = request.POST.get('to_value')
        unit = request.POST.get('unit')

        # Validate required fields
        if not vital_name or not from_value:
            return JsonResponse({"success": False, "message": "Vital Name and From Value are required."}, status=400)

        # Check if the vital name already exists
        if Vitals.objects.filter(vital_name__iexact=vital_name).exists():
            return JsonResponse({"success": False, "message": f"Vital Name '{vital_name}' already exists."}, status=400)

        # Save the new vital
        Vitals.objects.create(
            vital_name=vital_name,
            from_value=from_value,
            to_value=to_value or None,
            unit=unit or None,
            reference_range=f"{from_value} - {to_value}" if to_value else f"{from_value}",
        )

        return JsonResponse({"success": True})


@csrf_protect
def edit_vital(request):
    if request.method == 'POST':
        vital_id = request.POST.get('vital_id')
        vital_name = request.POST.get('vital_name')
        from_value = request.POST.get('from_value')
        to_value = request.POST.get('to_value')
        unit = request.POST.get('unit')

        # Fetch the vital by ID
        try:
            vital = Vitals.objects.get(id=vital_id)
        except Vitals.DoesNotExist:
            messages.error(request, "Vital not found.")
            return redirect('vitals')

        # Update the vital fields
        vital.vital_name = vital_name
        vital.from_value = from_value
        vital.to_value = to_value or None
        vital.unit = unit or None
        vital.reference_range = f"{from_value} - {to_value}" if to_value else f"{from_value}"
        vital.save()

        return redirect('vitals')

    return redirect('vitals')


@csrf_protect
def delete_vital(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)  # Parse JSON body
            vital_id = data.get('vital_id')  # Get vital_id from request body
            vital = Vitals.objects.get(id=vital_id)  # Find the vital
            vital.delete()  # Delete the vital
            return JsonResponse({"message": "Vital deleted successfully."}, status=200)
        except Vitals.DoesNotExist:
            return JsonResponse({"error": "Vital not found."}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"error": "Invalid request method."}, status=400)

@csrf_protect
def add_income_head(request):
    if request.method == 'POST':
        # Collect multiple income heads and descriptions
        income_heads = request.POST.getlist('income_head[]')
        descriptions = request.POST.getlist('description[]')

        errors = []  # To store duplicate income heads

        for income_head, description in zip(income_heads, descriptions):
            income_head = income_head.strip()  # Trim whitespace
            description = description.strip()

            if income_head:  # Ensure the income head is not empty
                # Check if the income head already exists
                if IncomeHead.objects.filter(income_head__iexact=income_head).exists():
                    errors.append(income_head)  # Add duplicate income head to errors
                else:
                    IncomeHead.objects.create(
                        income_head=income_head,
                        description=description
                    )

        # If there are errors (duplicate income heads), return a JSON response
        if errors:
            return JsonResponse({
                "success": False,
                "message": f"The following Income Heads already exist: {', '.join(errors)}"
            }, status=400)

        # Success response
        return JsonResponse({"success": True})

    return JsonResponse({
        "success": False,
        "message": "Invalid request method."
    }, status=405)


@csrf_protect
def delete_income_head(request):
    if request.method == 'POST':
        try:
            # Parse JSON body
            data = json.loads(request.body)
            income_head_id = data.get('income_head_id')

            # Find the IncomeHead instance and delete it
            income_head = get_object_or_404(IncomeHead, id=income_head_id)
            income_head.delete()

            return JsonResponse({"message": "Income head deleted successfully."}, status=200)
        except IncomeHead.DoesNotExist:
            return JsonResponse({"error": "Income head not found."}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"error": "Invalid request method."}, status=400)


@csrf_protect
def edit_income_head(request, income_head_id):
    try:
        income_head = IncomeHead.objects.get(id=income_head_id)
    except IncomeHead.DoesNotExist:
        messages.error(request, "Income Head not found.")
        return redirect('finance_income_head')

    if request.method == 'POST':
        income_head_name = request.POST.get('income_head', '').strip()
        description = request.POST.get('description', '').strip()

        if not income_head_name:
            messages.error(request, "Income Head name is required.")
            return redirect('finance_income_head')

        # Update the income head
        income_head.income_head = income_head_name
        income_head.description = description
        income_head.save()

        return redirect('finance_income_head')

    return redirect('finance_income_head')

@csrf_protect
def add_expense_head(request):
    if request.method == 'POST':
        # Collect multiple expense heads and descriptions
        expense_heads = request.POST.getlist('expense_head[]')
        descriptions = request.POST.getlist('description[]')

        errors = []  # To store duplicate expense heads

        for expense_head, description in zip(expense_heads, descriptions):
            expense_head = expense_head.strip()  # Trim whitespace
            description = description.strip()

            if expense_head:  # Ensure the expense head is not empty
                # Check if the expense head already exists
                if ExpenseHead.objects.filter(expense_head__iexact=expense_head).exists():
                    errors.append(expense_head)  # Add duplicate expense head to errors
                else:
                    ExpenseHead.objects.create(
                        expense_head=expense_head,
                        description=description
                    )

        # If there are errors (duplicate expense heads), return a JSON response
        if errors:
            return JsonResponse({
                "success": False,
                "message": f"The following Expense Heads already exist: {', '.join(errors)}"
            }, status=400)

        # Success response
        return JsonResponse({"success": True})

    return JsonResponse({
        "success": False,
        "message": "Invalid request method."
    }, status=405)


@csrf_protect
def delete_expense_head(request):
    if request.method == 'POST':
        try:
            # Parse JSON body
            data = json.loads(request.body)
            expense_head_id = data.get('expense_head_id')

            # Find the ExpenseHead instance and delete it
            expense_head = get_object_or_404(ExpenseHead, id=expense_head_id)
            expense_head.delete()

            return JsonResponse({"message": "Expense head deleted successfully."}, status=200)
        except ExpenseHead.DoesNotExist:
            return JsonResponse({"error": "Expense head not found."}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"error": "Invalid request method."}, status=400)


@csrf_protect
def edit_expense_head(request, expense_head_id):
    try:
        expense_head = ExpenseHead.objects.get(id=expense_head_id)
    except ExpenseHead.DoesNotExist:
        messages.error(request, "Expense Head not found.")
        return redirect('finance_expense_head')

    if request.method == 'POST':
        expense_head_name = request.POST.get('expense_head', '').strip()
        description = request.POST.get('description', '').strip()

        if not expense_head_name:
            messages.error(request, "Expense Head name is required.")
            return redirect('finance_expense_head')

        # Update the expense head
        expense_head.expense_head = expense_head_name
        expense_head.description = description
        expense_head.save()

        return redirect('finance_expense_head')

    return redirect('finance_expense_head')


def delete_unit_view(request):
    if request.method == 'POST':
        try:
            # Ensure you're reading the raw JSON body
            data = json.loads(request.body)
            unit_id = data.get('id')

            if not unit_id:
                return JsonResponse({"status": "error", "message": "Unit ID missing."})

            unit = get_object_or_404(Unit, id=unit_id)
            unit_name = unit.name  # Save name for response

            # Deleting the unit
            unit.delete()
            
            # Success response
            return JsonResponse({"status": "success", "message": f"Unit '{unit_name}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"An unexpected error occurred: {str(e)}"})

    return JsonResponse({"status": "error", "message": "Invalid request method."})


def get_charge_categories(request):
    charge_type_id = request.GET.get('charge_type_id')  # Get charge_type ID from AJAX request
    categories = ChargeCategory.objects.filter(charge_type_id=charge_type_id).values('id', 'name')
    return JsonResponse(list(categories), safe=False)


#-------Pharmacy---------------
# ------Medicine Category------

    
def edit_pharmacy_category(request):
    if request.method=='POST':
        cat_id=request.POST.get('category_id')
        cat_name=request.POST.get('category_name')

        if cat_id and cat_name:
            cate = MedicineCategory.objects.filter(id=cat_id).first()
            if cate:
                    cate.medicine_category = cat_name.strip()
                    cate.save()
        return redirect('pharmacy_category')

def delete_pharmacy_category(request,d):
    del_cat=MedicineCategory.objects.get(id=d)
    del_cat.delete()
    return redirect('pharmacy_category')


# ------Pharmacy supplier------
def pharmacy_supplier(request):

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    else:
        return redirect('loginpage')

    errors = {}
    if request.method == 'POST':
        name = request.POST['supplier_name'].strip()
        contact = request.POST['supplier_contact'].strip()
        p_nam=request.POST['person_name'].strip()
        p_phone = request.POST['person_phone'].strip()
        licence = request.POST['licence'].strip()
        address = request.POST['address'].strip()

        licence_pattern = r'^\d{2}-[A-Za-z0-9]{6}$'

        # Validation
        if not contact.isdigit() or len(contact) != 10:
            errors['supplier_contact_error'] = 'Supplier Contact must be exactly 10 digits.'
        elif MedicineSupplier.objects.filter(supplier_contact=contact).exists():
            errors['supplier_contact_error'] = 'Supplier Contact already exists.'

        if not p_phone.isdigit() or len(p_phone) != 10:
            errors['person_phone_error'] = 'Contact Person Phone must be exactly 10 digits.'
        elif MedicineSupplier.objects.filter(contat_person_contact=p_phone).exists():
            errors['person_phone_error'] = 'Contact Person Phone already exists.'

        if not re.match(licence_pattern, licence):
            errors['licence_error'] = 'Invalid Drug License Number format. Example: 27-ABCDE1'
        elif MedicineSupplier.objects.filter(drug_license_number=licence).exists():
            errors['licence_error'] = 'Drug License Number already exists.'

        if not errors:
            MedicineSupplier.objects.create(
                supplier_name=name, supplier_contact=contact, contact_person_name=p_nam,
                contat_person_contact=p_phone, drug_license_number=licence, address=address
            )
            return redirect('pharmacy_supplier')

    
    srch=request.GET.get('search','').strip()
    if srch:
        supl=MedicineSupplier.objects.filter(
            Q(supplier_name__icontains=srch) |
            Q(supplier_contact__icontains=srch) | 
            Q(contact_person_name=srch) |
            Q(contat_person_contact__icontains=srch) |
            Q(drug_license_number__icontains=srch) |
            Q(address__icontains=srch) 
        )
    else:                                 
        supl=MedicineSupplier.objects.all().order_by('-id')

    sort_column=request.GET.get('sort','')
    sort_order=request.GET.get('order','')

    if sort_column=='supplier_name':
        if sort_order=='desc':
            supl=supl.order_by('-supplier_name')
        else:
            supl=supl.order_by('supplier_name')

    elif sort_column =='supplier_contact':
        if sort_order=='desc':
            supl=supl.order_by('-supplier_contact')
        else:
            supl=supl.order_by('supplier_contact')

    elif sort_column =='contact_person_name':
        if sort_order=='desc':
            supl=supl.order_by('-contact_person_name')
        else:
            supl=supl.order_by('contact_person_name')

    elif sort_column =='contat_person_contact':
        if sort_order=='desc':
            supl=supl.order_by('-contat_person_contact')
        else:
            supl=supl.order_by('contat_person_contact')

    elif sort_column =='drug_license_number':
        if sort_order=='desc':
            supl=supl.order_by('-drug_license_number')
        else:
            supl=supl.order_by('drug_license_number')

    elif sort_column =='address':
        if sort_order=='desc':
            supl=supl.order_by('-address')
        else:
            supl=supl.order_by('address')

    paginator = Paginator(supl, 6)  
    page_number = request.GET.get('page') 
    page_obj = paginator.get_page(page_number)

    return render(request,'pharmacy_supplier.html',{'supl':supl ,'base_template': base_template, 'page_obj': page_obj, 'records': paginator.count,'srch':srch, 'sort_column':sort_column,'sort_order':sort_order}) 

def edit_pharmacy_supplier(request):
    if request.method=='POST':
        supl_id=request.POST.get('supplier_id')
        name=request.POST.get('supplier_name')
        contact=request.POST.get('supplier_contact')
        persorn=request.POST.get('person_nam')
        phone=request.POST.get('person_phone')
        licence=request.POST.get('licence')
        address=request.POST.get('address')

        if supl_id and name and contact and persorn and phone and licence and address:
            supl = MedicineSupplier.objects.filter(id=supl_id).first()

            if supl:
                    supl.supplier_name = name
                    supl.supplier_contact= contact
                    supl.contact_person_name= persorn
                    supl.contat_person_contact = phone
                    supl.drug_license_number = licence
                    supl.address = address
                    supl.save()
        return redirect('pharmacy_supplier')

def delete_pharmacy_supplier(request,d):
    del_supl=MedicineSupplier.objects.get(id=d)
    del_supl.delete()
    return redirect('pharmacy_supplier')


# ------Pharmacy Unit------
def pharmacy_unit(request):

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    else:
        return redirect('loginpage')


    if request.method=='POST':
        unit_names=request.POST.getlist('unit_name[]')

        for name in unit_names:
            if name.strip():
                UnitName.objects.create(unit_name=name.strip())
        return redirect('pharmacy_unit')
    
    srch=request.GET.get('search','')
    if srch:
        unt=UnitName.objects.filter(unit_name__icontains=srch)
    else:
        unt=UnitName.objects.all()

    sort_column=request.GET.get('sort','')
    sort_order=request.GET.get('order','')

    if sort_column == 'sl_no':
        if sort_order == 'desc':
            unt = unt.order_by('-id')
        else:
            unt = unt.order_by('id')
    elif sort_column == 'unit_name':
        if sort_order == 'desc':
            unt = unt.order_by('-unit_name')
        else:
            unt = unt.order_by('unit_name')

    # Pagination
    paginator = Paginator(unt, 6)  
    page_number = request.GET.get('page') 
    page_obj = paginator.get_page(page_number)

    total_records = paginator.count  # Total number of records in database
    start_index = (page_obj.number - 1) * paginator.per_page

    ordered_list = list(page_obj.object_list)  # Convert to list for manipulation

    if sort_column == 'sl_no' and sort_order == 'desc':
        sl_no_start = total_records - start_index  # Start from last record
        for obj in ordered_list:
            obj.sl_no = sl_no_start
            sl_no_start -= 1  # Decrement to maintain descending order
    else:
        for index, obj in enumerate(ordered_list, start=start_index + 1):
            obj.sl_no = index  # Assign serial numbers sequentially

    return render(request,'pharmacy_unit.html',{'unt':unt ,'base_template': base_template, 'page_obj': page_obj, 'records': paginator.count ,'srch':srch,'sort_column':sort_column,'sort_order':sort_order }) 

def edit_pharmacy_unit(request):
    if request.method=='POST':
        unit_id=request.POST.get('unit_id')
        unit_name=request.POST.get('unit_name')

        if unit_id and unit_name:
            unt = UnitName.objects.filter(id=unit_id).first()
            if unt:
                    unt.unit_name = unit_name.strip()
                    unt.save()
        return redirect('pharmacy_unit')

def delete_pharmacy_unit(request,d):
    del_unit=UnitName.objects.get(id=d)
    del_unit.delete()
    return redirect('pharmacy_unit')


# ------Medicine Dosage------
def pharmacy_dosage(request):

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    else:
        return redirect('loginpage')
    
    categ=MedicineCategory.objects.all()
    unt=UnitName.objects.all()
    if request.method=='POST':
        category_id=request.POST.get('category')
        dosages=request.POST.getlist('dosage[]')
        units=request.POST.getlist('unit[]')
        
        if category_id :
            category=MedicineCategory.objects.get(id=category_id)
            for dosage, unit_id in zip(dosages,units):
                if dosage and unit_id:                
                    unit=UnitName.objects.get(id=unit_id)
                    MedicineDosage.objects.create(medicine_category=category,dose=dosage.strip(),unit=unit) 
            return redirect('pharmacy_dosage')
    
    srch=request.GET.get('search','').strip()
    if srch:
        dos=MedicineDosage.objects.filter(
            Q(medicine_category__medicine_category__icontains=srch) |
            Q(dose__icontains=srch) | 
            Q(unit__unit_name__icontains=srch) 
        )
    else:                                 
        dos=MedicineDosage.objects.select_related('medicine_category','unit').all().order_by('-id')

    sort_column=request.GET.get('sort','')
    sort_order=request.GET.get('order','')

    if sort_column=='medicine_category':
        if sort_order=='desc':
            dos=dos.order_by('-medicine_category')
        else:
            dos=dos.order_by('medicine_category')

    elif sort_column =='dose':
        if sort_order=='desc':
            dos=dos.order_by('-dose')
        else:
            dos=dos.order_by('dose')

    elif sort_column =='unit':
        if sort_order=='desc':
            dos=dos.order_by('-unit')
        else:
            dos=dos.order_by('unit')

    paginator = Paginator(dos, 6)  
    page_number = request.GET.get('page') 
    page_obj = paginator.get_page(page_number)

    return render(request,'pharmacy_dosage.html',{'dos':dos ,'base_template': base_template, 'page_obj': page_obj, 'records': paginator.count, 'categ':categ, 'unt':unt ,'srch':srch})

def edit_pharmacy_dosage(request):
    if request.method=='POST':
        dos_id=request.POST.get('dosage_id')
        category_id=request.POST.get('category')
        dosage=request.POST.get('dosage')
        unit_id=request.POST.get('unit')

        if dos_id and category_id and dosage and unit_id:
            dosge = MedicineDosage.objects.filter(id=dos_id).first()
            category=MedicineCategory.objects.get(id=category_id)
            unit=UnitName.objects.get(id=unit_id)

            if dosge:
                    dosge.medicine_category = category
                    dosge.dose=dosage.strip()
                    dosge.unit=unit
                    dosge.save()
        return redirect('pharmacy_dosage')

def delete_pharmacy_dosage(request,d):
    del_dos=MedicineDosage.objects.get(id=d)
    del_dos.delete()
    return redirect('pharmacy_dosage')


# ------Does Interval------
def pharmacy_interval(request):

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    else:
        return redirect('loginpage')

    if request.method=='POST':
        dose_interval=request.POST.getlist('interval[]')

        for interval in dose_interval:
            if interval.strip() :
                DosageInterval.objects.create(interval=interval.strip())

        return redirect('pharmacy_interval')
    
    srch=request.GET.get('search','')
    if srch:
        inter=DosageInterval.objects.filter(interval__icontains=srch)
    else:    
        inter=DosageInterval.objects.all().order_by('-id')

    sort_column=request.GET.get('sort','')
    sort_order=request.GET.get('order','')

    if sort_column=='interval':
        if sort_order=='desc':
            inter=inter.order_by('-interval')
        else:
            inter=inter.order_by('interval')

    paginator = Paginator(inter, 6)  
    page_number = request.GET.get('page') 
    page_obj = paginator.get_page(page_number)

    return render(request,'pharmacy_interval.html',{'inter':inter ,'base_template': base_template, 'page_obj': page_obj, 'records': paginator.count , 'srch':srch ,'sort_column':sort_column,'sort_order':sort_order}) 

def edit_pharmacy_interval(request):
    if request.method=='POST':
        inter_id=request.POST.get('interval_id')
        intrval=request.POST.get('interval')

        if inter_id and intrval:
            inter = DosageInterval.objects.filter(id=inter_id).first()
            if inter:
                    inter.interval = intrval.strip()
                    inter.save()
        return redirect('pharmacy_interval')

def delete_pharmacy_interval(request,d):
    del_inter=DosageInterval.objects.get(id=d)
    del_inter.delete()
    return redirect('pharmacy_interval')


# ------Does Duration------
def pharmacy_duration(request):

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    else:
        return redirect('loginpage')
    
    
    if request.method=='POST':
        duration=request.POST.getlist('duration[]') 
        
        for durtion in duration:
            if durtion.strip():
                DosageDuration.objects.create(duration=durtion) 

       
        return redirect('pharmacy_duration')
    
    srch=request.GET.get('search','')
    if srch:
        durt=DosageDuration.objects.filter(duration__icontains=srch )
    else:    
        durt=DosageDuration.objects.all().order_by('-id')

    sort_column=request.GET.get('sort','')
    sort_order=request.GET.get('order','')

    if sort_column=='duration':
        if sort_order=='desc':
            durt=durt.order_by('-duration')
        else:
            durt=durt.order_by('duration')

    paginator = Paginator(durt, 6)  
    page_number = request.GET.get('page') 
    page_obj = paginator.get_page(page_number)

    return render(request,'pharmacy_duration.html',{'durt':durt ,'base_template': base_template, 'page_obj': page_obj, 'records': paginator.count, 'srch':srch ,'sort_column':sort_column,'sort_order':sort_order }) 

def edit_pharmacy_duration(request):
    if request.method=='POST':
        durt_id=request.POST.get('duration_id')
        durtion=request.POST.get('duration')

        if durt_id and durtion:
            does_duration =DosageDuration.objects.filter(id=durt_id).first()
            if does_duration:
                    does_duration.duration = durtion.strip()
                    does_duration.save()
        return redirect('pharmacy_duration')

def delete_pharmacy_duration(request,d):
    del_durt=DosageDuration.objects.get(id=d)
    del_durt.delete()
    return redirect('pharmacy_duration')


# ------Pharmacy Company------
def pharmacy_company(request):

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    else:
        return redirect('loginpage')


    if request.method=='POST':
        company_names=[name.strip() for name in request.POST.getlist('company_name[]') if name.strip() ]
        existing_company= set(CompanyName.objects.values_list('company_name',flat=True ))
     
        for name in company_names:
            if name.strip():
               CompanyName.objects.create(company_name=name) 
        return redirect('pharmacy_company')
    
    srch=request.GET.get('search','')
    if srch:
        comp=CompanyName.objects.filter(company_name__icontains=srch)
    else:    
        comp=CompanyName.objects.all()

    sort_column=request.GET.get('sort','')
    sort_order=request.GET.get('order','')

    if sort_column=='sl_no':
        if sort_order=='desc':
            comp=comp.order_by('-id')
        else:
            comp=comp.order_by('id')
    elif sort_column =='company_name':
        if sort_order=='desc':
            comp=comp.order_by('-company_name')
        else:
            comp=comp.order_by('company_name')

    paginator = Paginator(comp, 6)  
    page_number = request.GET.get('page') 
    page_obj = paginator.get_page(page_number)

    total_records = paginator.count  # Total number of records in database
    start_index = (page_obj.number - 1) * paginator.per_page

    ordered_list = list(page_obj.object_list)  # Convert to list for manipulation

    if sort_column == 'sl_no' and sort_order == 'desc':
        sl_no_start = total_records - start_index  # Start from last record
        for obj in ordered_list:
            obj.sl_no = sl_no_start
            sl_no_start -= 1  # Decrement to maintain descending order
    else:
        for index, obj in enumerate(ordered_list, start=start_index + 1):
            obj.sl_no = index  # Assign serial numbers sequentially

    return render(request,'pharmacy_company.html',{'comp':comp ,'base_template': base_template,'page_obj': page_obj, 'records': paginator.count,'srch':srch, 'sort_column':sort_column,'sort_order':sort_order  }) 

def edit_pharmacy_company(request):
    if request.method=='POST':
        comp_id=request.POST.get('company_id')
        comp_name=request.POST.get('company_name')

        if comp_id and comp_name:
            company = CompanyName.objects.filter(id=comp_id).first()
            if company:
                    company.company_name = comp_name.strip()
                    company.save()
        return redirect('pharmacy_company')

def delete_pharmacy_company(request,d):
    del_comp=CompanyName.objects.get(id=d)
    del_comp.delete()
    return redirect('pharmacy_company')


# -------Pharmcy Medicine Group----------
def pharmacy_group(request):

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    else:
        return redirect('loginpage')


    if request.method=='POST':
        group_names=request.POST.getlist('group_name[]') 
                     
        for name in group_names:
            if name.strip():
                MedicineGroup.objects.create(medicine_group=name)
        return redirect('pharmacy_group')

    srch=request.GET.get('search','')
    if srch:
        grp=MedicineGroup.objects.filter(medicine_group__icontains=srch)
    else:
        grp=MedicineGroup.objects.all()
    
    sort_column=request.GET.get('sort','')
    sort_order=request.GET.get('order','')

    if sort_column=='sl_no':
        if sort_order=='desc':
            grp=grp.order_by('-id')
        else:
            grp=grp.order_by('id')
    elif sort_column =='medicine_group':
        if sort_order=='desc':
            grp=grp.order_by('-medicine_group')
        else:
            grp=grp.order_by('medicine_group')

    paginator = Paginator(grp, 6)  
    page_number = request.GET.get('page') 
    page_obj = paginator.get_page(page_number)

    total_records = paginator.count  # Total number of records in database
    start_index = (page_obj.number - 1) * paginator.per_page

    ordered_list = list(page_obj.object_list)  # Convert to list for manipulation

    if sort_column == 'sl_no' and sort_order == 'desc':
        sl_no_start = total_records - start_index  # Start from last record
        for obj in ordered_list:
            obj.sl_no = sl_no_start
            sl_no_start -= 1  # Decrement to maintain descending order
    else:
        for index, obj in enumerate(ordered_list, start=start_index + 1):
            obj.sl_no = index  # Assign serial numbers sequentially

    return render(request,'pharmacy_group.html',{'grp':grp ,'base_template': base_template, 'page_obj': page_obj, 'records': paginator.count,'srch':srch ,'sort_column':sort_column,'sort_order':sort_order,}) 

def edit_pharmacy_group(request):
    if request.method=='POST':
        grp_id=request.POST.get('group_id')
        grp_name=request.POST.get('group_name')

        if grp_id and grp_name:
            group = MedicineGroup.objects.filter(id=grp_id).first()
            if group:
                    group.medicine_group = grp_name.strip()
                    group.save()
        return redirect('pharmacy_group')

def delete_pharmacy_group(request,d):
    del_grp=MedicineGroup.objects.get(id=d)
    del_grp.delete()
    return redirect('pharmacy_group')

def check_unitname_exists(request):
    if request.method=="GET":
        unit_name=request.GET.get("unit_name","").strip()
        exists=UnitName.objects.filter(unit_name__iexact=unit_name).exists()
        return JsonResponse({"exists":exists})
#End

def FrontOffice(request):
    # Determine the base template based on the user's role
    role_name = request.session.get('role', 'Guest')  # Default to 'Guest' if role is not set
    base_templates = {
        'Admin': 'dashboard_admin.html',
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Billing': 'dashboard_billing.html',
        'Receptionist': 'dashboard_receptionist.html',
    }
    base_templates = base_templates.get(role_name, 'index.html')  # Fallback to default if role not mapped

    # Fetch the required data
    visitors = Visitors.objects.all().all().order_by('-id')
   
    purposes = Purpose.objects.all()
    call_logs = PhoneCallLog.objects.all().all().order_by('-id')
    postal_receives = PostalReceive.objects.all().order_by('-id')
    postal_dispatches = PostalDispatch.objects.all().order_by('-id')
    complaints = Complaint.objects.all().order_by('-id')
    complaint_types = ComplaintType.objects.all()
    sources = Source.objects.all()
    

    # Render the FrontOffice page with the determined base template
    return render(request, 'FrontOffice.html', {
        'visitors': visitors,
        'purposes': purposes,
        'call_logs': call_logs,
        'postal_receives': postal_receives,
        'postal_dispatches': postal_dispatches,
        'complaints': complaints,
        'complaint_types': complaint_types,
        'sources': sources,
        'base_templates': base_templates,
    })

    
def add_visitor(request):
    if request.method == 'POST':
        try:
            purpose_name = request.POST.get('purpose')
            purpose = Purpose.objects.filter(name=purpose_name).first()
            if not purpose:
                return JsonResponse({'success': False, 'error': 'Invalid purpose'})

            name = request.POST.get('name')
            phone = request.POST.get('phone')
            id_card = request.POST.get('id_card')
            visit_to = request.POST.get('visit_to')
            staff = request.POST.get('staff')
            related_to = request.POST.get('related_to')
            number_of_people = request.POST.get('number_of_people')
            date = request.POST.get('date')
            in_time = request.POST.get('in_time')
            out_time = request.POST.get('out_time')
            note = request.POST.get('note', '')

            # Validate phone number
            if not phone or len(phone) != 10 or not phone.isdigit():
                return JsonResponse({'success': False, 'error': 'Invalid phone number'})

            # Save the visitor record
            visitor = Visitors.objects.create(
                purpose=purpose.name,
                name=name,
                phone=phone,
                id_card=id_card,
                visit_to=visit_to,
                staff=staff,
                related_to=related_to,
                number_of_people=int(number_of_people),
                date=date,
                in_time=in_time,
                out_time=out_time,
                note=note,
            )

            # Save documents separately in the `VisitorDocument` model
            for file in request.FILES.getlist('documents'):
                VisitorDocument.objects.create(visitor=visitor, document=file)

            return JsonResponse({'success': True})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def show_visitor(request, visitor_id):
    visitor = get_object_or_404(Visitors, id=visitor_id)
    
    # Fetch all documents associated with the visitor, and include the document id
    documents = visitor.documents.all()  # Using the related_name 'documents'
    document_info = [{'id': doc.id, 'url': doc.document.url} for doc in documents if doc.document]
    
    data = {
        'purpose': visitor.purpose,
        'name': visitor.name,
        'phone': visitor.phone,
        'id_card': visitor.id_card,
        'visit_to': visitor.visit_to,
        'staff': visitor.staff,
        'related_to': visitor.related_to,
        'number_of_people': visitor.number_of_people,
        'date': visitor.date.strftime('%Y-%m-%d'),
        'in_time': visitor.in_time.strftime('%H:%M'),
        'out_time': visitor.out_time.strftime('%H:%M'),
        'note': visitor.note,
        'documents': document_info,  # Now returning a list with document ID and URL
    }
    return JsonResponse(data)


# View to delete a visitor
def delete_visitor(request, visitor_id):
    visitor = get_object_or_404(Visitors, id=visitor_id)
    visitor.delete()
    return JsonResponse({'success': True})

@csrf_exempt
def update_visitor(request, visitor_id):
    if request.method == 'POST':
        visitor = get_object_or_404(Visitors, id=visitor_id)
        try:
            # Update visitor details
            visitor.purpose = request.POST.get('purpose')
            visitor.name = request.POST.get('name')
            visitor.phone = request.POST.get('phone')
            visitor.id_card = request.POST.get('id_card')
            visitor.visit_to = request.POST.get('visit_to')
            visitor.staff = request.POST.get('staff')
            visitor.related_to = request.POST.get('related_to')
            visitor.number_of_people = request.POST.get('number_of_people')
            visitor.date = request.POST.get('date')
            visitor.in_time = request.POST.get('in_time')
            visitor.out_time = request.POST.get('out_time')
            visitor.note = request.POST.get('note')
            
            # Save updates to the visitor record
            removed_documents = request.POST.getlist('removed_documents[]')
            for document_id in removed_documents:
                document = VisitorDocument.objects.filter(id=document_id).first()
                if document:
                    document.delete()  # Delete the document
                else:
                    print(f"Document with ID {document_id} not found")

            # Handle document uploads
            if request.FILES.getlist('new_documents'):
                for document in request.FILES.getlist('new_documents'):
                    VisitorDocument.objects.create(visitor=visitor, document=document)

            # Save updated visitor record
            visitor.save()

            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def save_call_log(request):
    if request.method == 'POST':
        call_log_id = request.POST.get('id')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        date = request.POST.get('date')
        description = request.POST.get('description')
        follow_up_date = request.POST.get('followUpDate')
        call_duration = request.POST.get('callDuration')
        note = request.POST.get('note')
        call_type = request.POST.get('callType')

        if call_log_id:
            # Update existing call log
            call_log = PhoneCallLog.objects.get(id=call_log_id)
            call_log.name = name
            call_log.phone = phone
            call_log.date = date
            call_log.description = description
            call_log.next_followup_date = follow_up_date
            call_log.call_duration = call_duration
            call_log.note = note
            call_log.call_type = call_type
            call_log.save()
        else:
            # Create a new call log
            PhoneCallLog.objects.create(
                name=name,
                phone=phone,
                date=date,
                description=description,
                next_followup_date=follow_up_date,
                call_duration=call_duration,
                note=note,
                call_type=call_type,
            )

        return JsonResponse({'success': True})

    return JsonResponse({'success': False})

def delete_call_log(request, call_log_id):
    if request.method == "POST":
        call_log = get_object_or_404(PhoneCallLog, id=call_log_id)
        call_log.delete()
        return JsonResponse({"success": True, "message": "Call log deleted successfully."})
    return JsonResponse({"success": False, "message": "Invalid request method."}, status=400)


def get_call_log(request, id):
    try:
        call_log = PhoneCallLog.objects.get(id=id)
        return JsonResponse({
            'success': True,
            'call_log': {
                'id': call_log.id,
                'name': call_log.name,
                'phone': call_log.phone,
                'date': call_log.date,
                'next_followup_date': call_log.next_followup_date,
                'call_type': call_log.call_type,
                'call_duration': call_log.call_duration,
                'description': call_log.description,
                'note': call_log.note,
            }
        })
    except PhoneCallLog.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Call log not found'})

def pathology_radiologist(request):
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'new')  # Default to "new" (newest first)
    sort_field = request.GET.get('sort_field', 'name')  # Default to sorting by name

    # Validate sort_field to ensure it is a valid field
    valid_sort_fields = ['name', 'id']
    if sort_field not in valid_sort_fields:
        sort_field = 'name'

    categories = PathologyCategory.objects.all()
    if search_term:
        categories = categories.filter(name__icontains=search_term)

    # Apply sorting based on the sort order and sort field
    if sort_order == 'asc':
        categories = categories.order_by(sort_field)  # Sort by the specified field ascending
    elif sort_order == 'desc':
        categories = categories.order_by(f'-{sort_field}')  # Sort by the specified field descending
    elif sort_order == 'new':
        categories = categories.order_by('-id')  # Newest first by ID

    # Paginate the categories (4 categories per page)
    paginator = Paginator(categories, 4)
    page_number = request.GET.get('page', 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    units = Unit.objects.all()

    return render(request, 'pathology_radiologist.html', {
        'page_obj': page_obj,
        'units': units,
        'search_term': search_term,
        'sort_order': sort_order,
        'sort_field': sort_field,
        'pagination_data': pagination_data,
    })

def pathology_pathologist(request):
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'new')  # Default to "new" (newest first)
    sort_field = request.GET.get('sort_field', 'name')  # Default to sorting by name

    # Validate sort_field to ensure it is a valid field
    valid_sort_fields = ['name', 'id']
    if sort_field not in valid_sort_fields:
        sort_field = 'name'

    categories = PathologyCategory.objects.all()
    if search_term:
        categories = categories.filter(name__icontains=search_term)

    # Apply sorting based on the sort order and sort field
    if sort_order == 'asc':
        categories = categories.order_by(sort_field)  # Sort by the specified field ascending
    elif sort_order == 'desc':
        categories = categories.order_by(f'-{sort_field}')  # Sort by the specified field descending
    elif sort_order == 'new':
        categories = categories.order_by('-id')  # Newest first by ID

    # Paginate the categories (4 categories per page)
    paginator = Paginator(categories, 4)
    page_number = request.GET.get('page', 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    units = Unit.objects.all()

    return render(request, 'pathology_pathologist.html', {
        'page_obj': page_obj,
        'units': units,
        'search_term': search_term,
        'sort_order': sort_order,
        'sort_field': sort_field,
        'pagination_data': pagination_data,
    })

def pathology_superadmin(request):
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'new')  # Default to "new" (newest first)
    sort_field = request.GET.get('sort_field', 'name')  # Default to sorting by name

    # Validate sort_field to ensure it is a valid field
    valid_sort_fields = ['name', 'id']
    if sort_field not in valid_sort_fields:
        sort_field = 'name'

    categories = PathologyCategory.objects.all()
    if search_term:
        categories = categories.filter(name__icontains=search_term)

    # Apply sorting based on the sort order and sort field
    if sort_order == 'asc':
        categories = categories.order_by(sort_field)  # Sort by the specified field ascending
    elif sort_order == 'desc':
        categories = categories.order_by(f'-{sort_field}')  # Sort by the specified field descending
    elif sort_order == 'new':
        categories = categories.order_by('-id')  # Newest first by ID

    # Paginate the categories (4 categories per page)
    paginator = Paginator(categories, 4)
    page_number = request.GET.get('page', 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    units = Unit.objects.all()

    return render(request, 'pathology_superadmin.html', {
        'page_obj': page_obj,
        'units': units,
        'search_term': search_term,
        'sort_order': sort_order,
        'sort_field': sort_field,
        'pagination_data': pagination_data,
    })

def pathology_manager(request):
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'new')  # Default to "new" (newest first)
    sort_field = request.GET.get('sort_field', 'name')  # Default to sorting by name

    # Validate sort_field to ensure it is a valid field
    valid_sort_fields = ['name', 'id']
    if sort_field not in valid_sort_fields:
        sort_field = 'name'

    categories = PathologyCategory.objects.all()
    if search_term:
        categories = categories.filter(name__icontains=search_term)

    # Apply sorting based on the sort order and sort field
    if sort_order == 'asc':
        categories = categories.order_by(sort_field)  # Sort by the specified field ascending
    elif sort_order == 'desc':
        categories = categories.order_by(f'-{sort_field}')  # Sort by the specified field descending
    elif sort_order == 'new':
        categories = categories.order_by('-id')  # Newest first by ID

    # Paginate the categories (4 categories per page)
    paginator = Paginator(categories, 4)
    page_number = request.GET.get('page', 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    units = Unit.objects.all()

    return render(request, 'pathology_manager.html', {
        'page_obj': page_obj,
        'units': units,
        'search_term': search_term,
        'sort_order': sort_order,
        'sort_field': sort_field,
        'pagination_data': pagination_data,
    })

def pathology_doctor(request):
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'new')  # Default to "new" (newest first)
    sort_field = request.GET.get('sort_field', 'name')  # Default to sorting by name

    # Validate sort_field to ensure it is a valid field
    valid_sort_fields = ['name', 'id']
    if sort_field not in valid_sort_fields:
        sort_field = 'name'

    categories = PathologyCategory.objects.all()
    if search_term:
        categories = categories.filter(name__icontains=search_term)

    # Apply sorting based on the sort order and sort field
    if sort_order == 'asc':
        categories = categories.order_by(sort_field)  # Sort by the specified field ascending
    elif sort_order == 'desc':
        categories = categories.order_by(f'-{sort_field}')  # Sort by the specified field descending
    elif sort_order == 'new':
        categories = categories.order_by('-id')  # Newest first by ID

    # Paginate the categories (4 categories per page)
    paginator = Paginator(categories, 4)
    page_number = request.GET.get('page', 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    units = Unit.objects.all()

    return render(request, 'pathology_doctor.html', {
        'page_obj': page_obj,
        'units': units,
        'search_term': search_term,
        'sort_order': sort_order,
        'sort_field': sort_field,
        'pagination_data': pagination_data,
    })

@csrf_exempt
def add_category_radiologist(request):
    if request.method == "POST":
        category_name = None
        try:
            if request.content_type == "application/json":
                # Parse JSON payload
                data = json.loads(request.body)
                category_name = data.get('name', '').strip()
            else:
                # Parse form data
                category_name = request.POST.get('category_name', '').strip()
        except Exception as e:
            messages.error(request, f"Error parsing request: {str(e)}")
            return redirect("pathology_radiologist")  # Redirect to the page where the message will be shown

        if not category_name:
           # messages.error(request, "Category name is required.")
            return redirect("pathology_radiologist")

        # Check for duplicate category
        #if PathologyCategory.objects.filter(name__iexact=category_name).exists():
            #messages.error(request, "Category with this name already exists.")
           # return redirect("pathology_radiologist")

        try:
            # Save the category
            category = PathologyCategory(name=category_name)
            category.save()
          #  messages.success(request, "Category added successfully!")

            # After saving, redirect to the pathology view
            return redirect("pathology_radiologist")  # Redirect to the pathology page after creating the category
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return redirect("pathology_radiologist")

    # If the request method is not POST, redirect to pathology
    return redirect("pathology_radiologist")

@csrf_exempt
def add_category_pathologist(request):
    if request.method == "POST":
        category_name = None
        try:
            if request.content_type == "application/json":
                # Parse JSON payload
                data = json.loads(request.body)
                category_name = data.get('name', '').strip()
            else:
                # Parse form data
                category_name = request.POST.get('category_name', '').strip()
        except Exception as e:
            messages.error(request, f"Error parsing request: {str(e)}")
            return redirect("pathology_pathologist")  # Redirect to the page where the message will be shown

        if not category_name:
            messages.error(request, "Category name is required.")
            return redirect("pathology_pathologist")

        # Check for duplicate category
        if PathologyCategory.objects.filter(name__iexact=category_name).exists():
            messages.error(request, "Category with this name already exists.")
            return redirect("pathology_pathologist")

        try:
            # Save the category
            category = PathologyCategory(name=category_name)
            category.save()
         #   messages.success(request, "Category added successfully!")

            # After saving, redirect to the pathology view
            return redirect("pathology_pathologist")  # Redirect to the pathology page after creating the category
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return redirect("pathology_pathologist")

    # If the request method is not POST, redirect to pathology
    return redirect("pathology_pathologist")

@csrf_exempt
def add_category_doctor(request):
    if request.method == "POST":
        category_name = None
        try:
            if request.content_type == "application/json":
                # Parse JSON payload
                data = json.loads(request.body)
                category_name = data.get('name', '').strip()
            else:
                # Parse form data
                category_name = request.POST.get('category_name', '').strip()
        except Exception as e:
            messages.error(request, f"Error parsing request: {str(e)}")
            return redirect("pathology_doctor")  # Redirect to the page where the message will be shown

        if not category_name:
            messages.error(request, "Category name is required.")
            return redirect("pathology_doctor")

        # Check for duplicate category
        if PathologyCategory.objects.filter(name__iexact=category_name).exists():
            messages.error(request, "Category with this name already exists.")
            return redirect("pathology_doctor")

        try:
            # Save the category
            category = PathologyCategory(name=category_name)
            category.save()
          #  messages.success(request, "Category added successfully!")

            # After saving, redirect to the pathology view
            return redirect("pathology_doctor")  # Redirect to the pathology page after creating the category
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return redirect("pathology_doctor")

    # If the request method is not POST, redirect to pathology
    return redirect("pathology_doctor")

@csrf_exempt
def add_category_superadmin(request):
    if request.method == "POST":
        category_name = None
        try:
            if request.content_type == "application/json":
                # Parse JSON payload
                data = json.loads(request.body)
                category_name = data.get('name', '').strip()
            else:
                # Parse form data
                category_name = request.POST.get('category_name', '').strip()
        except Exception as e:
            #messages.error(request, f"Error parsing request: {str(e)}")
            return redirect("pathology_superadmin")  # Redirect to the page where the message will be shown

        if not category_name:
            #messages.error(request, "Category name is required.")
            return redirect("pathology_superadmin")

        # Check for duplicate category
       # if PathologyCategory.objects.filter(name__iexact=category_name).exists():
          #  messages.error(request, "Category with this name already exists.")
          #  return redirect("pathology_superadmin")

        try:
            # Save the category
            category = PathologyCategory(name=category_name)
            category.save()
           # messages.success(request, "Category added successfully!")

            # After saving, redirect to the pathology view
            return redirect("pathology_superadmin")  # Redirect to the pathology page after creating the category
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return redirect("pathology_superadmin")

    # If the request method is not POST, redirect to pathology
    return redirect("pathology_superadmin")

@csrf_exempt
def add_category_manager(request):
    if request.method == "POST":
        category_name = None
        try:
            if request.content_type == "application/json":
                # Parse JSON payload
                data = json.loads(request.body)
                category_name = data.get('name', '').strip()
            else:
                # Parse form data
                category_name = request.POST.get('category_name', '').strip()
        except Exception as e:
            messages.error(request, f"Error parsing request: {str(e)}")
            return redirect("pathology_manager")  # Redirect to the page where the message will be shown

        if not category_name:
            messages.error(request, "Category name is required.")
            return redirect("pathology_manager")

        # Check for duplicate category
        if PathologyCategory.objects.filter(name__iexact=category_name).exists():
            messages.error(request, "Category with this name already exists.")
            return redirect("pathology_manager")

        try:
            # Save the category
            category = PathologyCategory(name=category_name)
            category.save()
           # messages.success(request, "Category added successfully!")

            # After saving, redirect to the pathology view
            return redirect("pathology_manager")  # Redirect to the pathology page after creating the category
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return redirect("pathology_manager")

    # If the request method is not POST, redirect to pathology
    return redirect("pathology_manager")

def add_unit_radiologist(request):
    if request.method == 'POST':
        unit_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=unit_name).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')
        if unit_name:  # Validate input
            Unit.objects.create(name=unit_name)
           # messages.success(request, "Unit added successfully!")
            return redirect('units_radiologist')  # Redirect to the unit list page after creation

        messages.error(request, "Unit name is required.")  # Error message if the unit name is missing

    # Fetch all units, ordered by id in ascending order (oldest first)
    units = Unit.objects.all().order_by('id')  # Ascending order (oldest units first)

    return render(request, 'units_radiologist.html', {'units': units})  # Pass units to the template

def add_unit_pathologist(request):
    if request.method == 'POST':
        unit_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=unit_name).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')
        if unit_name:  # Validate input
            Unit.objects.create(name=unit_name)
         #   messages.success(request, "Unit added successfully!")
            return redirect('units_pathologist')  # Redirect to the unit list page after creation

        messages.error(request, "Unit name is required.")  # Error message if the unit name is missing

    # Fetch all units, ordered by id in ascending order (oldest first)
    units = Unit.objects.all().order_by('id')  # Ascending order (oldest units first)

    return render(request, 'units_pathologist.html', {'units': units})  # Pass units to the template

def add_unit_superadmin(request):
    if request.method == 'POST':
        unit_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=unit_name).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')
        if unit_name:  # Validate input
            Unit.objects.create(name=unit_name)
          #  messages.success(request, "Unit added successfully!")
            return redirect('units_superadmin')  # Redirect to the unit list page after creation

        messages.error(request, "Unit name is required.")  # Error message if the unit name is missing

    # Fetch all units, ordered by id in ascending order (oldest first)
    units = Unit.objects.all().order_by('id')  # Ascending order (oldest units first)

    return render(request, 'units_superadmin.html', {'units': units})  # Pass units to the template

def add_unit_manager(request):
    if request.method == 'POST':
        unit_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=unit_name).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')
        if unit_name:  # Validate input
            Unit.objects.create(name=unit_name)
           # messages.success(request, "Unit added successfully!")
            return redirect('units_manager')  # Redirect to the unit list page after creation

        messages.error(request, "Unit name is required.")  # Error message if the unit name is missing

    # Fetch all units, ordered by id in ascending order (oldest first)
    units = Unit.objects.all().order_by('id')  # Ascending order (oldest units first)

    return render(request, 'units_manager.html', {'units': units})  # Pass units to the template

def add_unit_doctor(request):
    if request.method == 'POST':
        unit_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=unit_name).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')
        if unit_name:  # Validate input
            Unit.objects.create(name=unit_name)
            #messages.success(request, "Unit added successfully!")
            return redirect('units_doctor')  # Redirect to the unit list page after creation

        messages.error(request, "Unit name is required.")  # Error message if the unit name is missing

    # Fetch all units, ordered by id in ascending order (oldest first)
    units = Unit.objects.all().order_by('id')  # Ascending order (oldest units first)

    return render(request, 'units_doctor.html', {'units': units})  # Pass units to the template

def units_radiologist(request):
    # Get the search term and sort order from the query parameters
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'asc')  # Default to 'asc' if no sort order is provided
    sort_field = request.GET.get('sort_field', 'id')  # Default to sorting by 'id'

    # Fetch and filter units based on the search term
    units = Unit.objects.all()
    if search_term:
        units = units.filter(name__icontains=search_term)

        # Sort the units based on the sort order and field
    if sort_field == 'name':
        units = units.order_by('name' if sort_order == 'asc' else '-name')
    else:  # Default to sorting by ID (newest first)
        units = units.order_by('-id')


    # Paginate the units (4 units per page)
    paginator = Paginator(units, 4)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # Check if the request is AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        # Return only the updated units list if it's an AJAX request
        return render(request, 'units_radiologist.html', {
            'page_obj': page_obj,
        })

    # Return the full page with the necessary data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    return render(request, 'units_radiologist.html', {
        'page_obj': page_obj,         # Paginated units
        'search_term': search_term,   # Current search term
        'sort_order': sort_order,     # Current sort order
        'sort_field': sort_field,     # Current sort field
        'pagination_data': pagination_data,  # Additional pagination details
    })

def units_pathologist(request):
    # Get the search term and sort order from the query parameters
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'asc')  # Default to 'asc' if no sort order is provided
    sort_field = request.GET.get('sort_field', 'id')  # Default to sorting by 'id'

    # Fetch and filter units based on the search term
    units = Unit.objects.all()
    if search_term:
        units = units.filter(name__icontains=search_term)

       # Sort the units based on the sort order and field
    if sort_field == 'name':
        units = units.order_by('name' if sort_order == 'asc' else '-name')
    else:  # Default to sorting by ID (newest first)
        units = units.order_by('-id')


    # Paginate the units (4 units per page)
    paginator = Paginator(units, 4)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # Check if the request is AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        # Return only the updated units list if it's an AJAX request
        return render(request, 'units_pathologist.html', {
            'page_obj': page_obj,
        })

    # Return the full page with the necessary data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    return render(request, 'units_pathologist.html', {
        'page_obj': page_obj,         # Paginated units
        'search_term': search_term,   # Current search term
        'sort_order': sort_order,     # Current sort order
        'sort_field': sort_field,     # Current sort field
        'pagination_data': pagination_data,  # Additional pagination details
    })

def units_doctor(request):
    # Get the search term and sort order from the query parameters
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'asc')  # Default to 'asc' if no sort order is provided
    sort_field = request.GET.get('sort_field', 'id')  # Default to sorting by 'id'

    # Fetch and filter units based on the search term
    units = Unit.objects.all()
    if search_term:
        units = units.filter(name__icontains=search_term)



        # Sort the units based on the sort order and field
    if sort_field == 'name':
        units = units.order_by('name' if sort_order == 'asc' else '-name')
    else:  # Default to sorting by ID (newest first)
        units = units.order_by('-id')


    # Paginate the units (4 units per page)
    paginator = Paginator(units, 4)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # Check if the request is AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        # Return only the updated units list if it's an AJAX request
        return render(request, 'units_doctor.html', {
            'page_obj': page_obj,
        })

    # Return the full page with the necessary data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    return render(request, 'units_doctor.html', {
        'page_obj': page_obj,         # Paginated units
        'search_term': search_term,   # Current search term
        'sort_order': sort_order,     # Current sort order
        'sort_field': sort_field,     # Current sort field
        'pagination_data': pagination_data,  # Additional pagination details
    })

def units_manager(request):
    # Get the search term and sort order from the query parameters
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'asc')  # Default to 'asc' if no sort order is provided
    sort_field = request.GET.get('sort_field', 'id')  # Default to sorting by 'id'

    # Fetch and filter units based on the search term
    units = Unit.objects.all()
    if search_term:
        units = units.filter(name__icontains=search_term)

        # Sort the units based on the sort order and field
    if sort_field == 'name':
        units = units.order_by('name' if sort_order == 'asc' else '-name')
    else:  # Default to sorting by ID (newest first)
        units = units.order_by('-id')


    # Paginate the units (4 units per page)
    paginator = Paginator(units, 4)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # Check if the request is AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        # Return only the updated units list if it's an AJAX request
        return render(request, 'units_manager.html', {
            'page_obj': page_obj,
        })

    # Return the full page with the necessary data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    return render(request, 'units_manager.html', {
        'page_obj': page_obj,         # Paginated units
        'search_term': search_term,   # Current search term
        'sort_order': sort_order,     # Current sort order
        'sort_field': sort_field,     # Current sort field
        'pagination_data': pagination_data,  # Additional pagination details
    })

def units_superadmin(request):
    # Get the search term and sort order from the query parameters
    search_term = request.GET.get('query', '').strip()
    sort_order = request.GET.get('sort', 'asc')  # Default to 'asc' if no sort order is provided
    sort_field = request.GET.get('sort_field', 'id')  # Default to sorting by 'id'

    # Fetch and filter units based on the search term
    units = Unit.objects.all()
    if search_term:
        units = units.filter(name__icontains=search_term)

      # Sort the units based on the sort order and field
    if sort_field == 'name':
        units = units.order_by('name' if sort_order == 'asc' else '-name')
    else:  # Default to sorting by ID (newest first)
        units = units.order_by('-id')


    # Paginate the units (4 units per page)
    paginator = Paginator(units, 4)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # Check if the request is AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        # Return only the updated units list if it's an AJAX request
        return render(request, 'units_superadmin.html', {
            'page_obj': page_obj,
        })

    # Return the full page with the necessary data
    pagination_data = {
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page_number': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page_number': page_obj.next_page_number() if page_obj.has_next() else None,
    }

    return render(request, 'units_superadmin.html', {
        'page_obj': page_obj,         # Paginated units
        'search_term': search_term,   # Current search term
        'sort_order': sort_order,     # Current sort order
        'sort_field': sort_field,     # Current sort field
        'pagination_data': pagination_data,  # Additional pagination details
    })

def add_parameter_view_radiologist(request):
    if request.method == "POST":
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
        
       # if Parameter.objects.filter(name__iexact=parameter_name).exists():
           # messages.error(request, "A parameter with this name already exists.")
           # return redirect("add_parameter_view")

        try:
            unit = Unit.objects.get(id=unit_id)
            Parameter.objects.create(
                name=parameter_name,
                reference_range_from=reference_range_from,
                reference_range_to=reference_range_to,
                unit=unit,
                des=des,
            )
            #messages.success(request, "Parameter added successfully!")
            # Redirect and append query parameters manually
            return redirect(f"{request.path}?sort=new")
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all units for the dropdown
    units = Unit.objects.all()

    # Handle sorting and filtering for parameters
    sort_order = request.GET.get("sort", "new")  # Default to "new" (newest first)
    search_term = request.GET.get("query", "").strip()

    # Query all parameters and filter based on search
    parameters = Parameter.objects.all()
    if search_term:
        parameters = parameters.filter(
            Q(name__icontains=search_term) |
            Q(des__icontains=search_term)
        )

    # Adjust sorting based on the query parameter
    if sort_order == "asc":
        parameters = parameters.order_by("name")
    elif sort_order == "desc":
        parameters = parameters.order_by("-name")
    elif sort_order == "new":
        parameters = parameters.order_by("-id")  # Newest first by ID

    # Paginate parameters (4 entries per page)
    paginator = Paginator(parameters, 4)  # 4 items per page
    page_number = request.GET.get("page", 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data for the frontend
    pagination_data = {
        "has_previous": page_obj.has_previous(),
        "previous_page_number": page_obj.previous_page_number() if page_obj.has_previous() else None,
        "current_page": page_obj.number,
        "has_next": page_obj.has_next(),
        "next_page_number": page_obj.next_page_number() if page_obj.has_next() else None,
    }

    # Render the template
    return render(request, "parameter_radiologist.html", {
        "units": units,               # Pass all units for the dropdown
        "parameters": page_obj,       # Paginated and sorted parameters
        "sort_order": sort_order,     # Current sort order
        "search_term": search_term,   # Current search query
        "pagination_data": pagination_data,  # Data for pagination controls
    })

def add_parameter_view_pathologist(request):
    if request.method == "POST":
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
        if Parameter.objects.filter(name__iexact=parameter_name).exists():
            messages.error(request, "A parameter with this name already exists.")
            return redirect("add_parameter_view")

        try:
            unit = Unit.objects.get(id=unit_id)
            Parameter.objects.create(
                name=parameter_name,
                reference_range_from=reference_range_from,
                reference_range_to=reference_range_to,
                unit=unit,
                des=des,
            )
            #messages.success(request, "Parameter added successfully!")
            # Redirect and append query parameters manually
            return redirect(f"{request.path}?sort=new")
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all units for the dropdown
    units = Unit.objects.all()

    # Handle sorting and filtering for parameters
    sort_order = request.GET.get("sort", "new")  # Default to "new" (newest first)
    search_term = request.GET.get("query", "").strip()

    # Query all parameters and filter based on search
    parameters = Parameter.objects.all()
    if search_term:
        parameters = parameters.filter(
            Q(name__icontains=search_term) |
            Q(des__icontains=search_term)
        )

    # Adjust sorting based on the query parameter
    if sort_order == "asc":
        parameters = parameters.order_by("name")
    elif sort_order == "desc":
        parameters = parameters.order_by("-name")
    elif sort_order == "new":
        parameters = parameters.order_by("-id")  # Newest first by ID

    # Paginate parameters (4 entries per page)
    paginator = Paginator(parameters, 4)  # 4 items per page
    page_number = request.GET.get("page", 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data for the frontend
    pagination_data = {
        "has_previous": page_obj.has_previous(),
        "previous_page_number": page_obj.previous_page_number() if page_obj.has_previous() else None,
        "current_page": page_obj.number,
        "has_next": page_obj.has_next(),
        "next_page_number": page_obj.next_page_number() if page_obj.has_next() else None,
    }

    # Render the template
    return render(request, "parameter_pathologist.html", {
        "units": units,               # Pass all units for the dropdown
        "parameters": page_obj,       # Paginated and sorted parameters
        "sort_order": sort_order,     # Current sort order
        "search_term": search_term,   # Current search query
        "pagination_data": pagination_data,  # Data for pagination controls
    })    

def add_parameter_view_superadmin(request):
    if request.method == "POST":
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
        if Parameter.objects.filter(name__iexact=parameter_name).exists():
            messages.error(request, "A parameter with this name already exists.")
            return redirect("add_parameter_view")

        try:
            unit = Unit.objects.get(id=unit_id)
            Parameter.objects.create(
                name=parameter_name,
                reference_range_from=reference_range_from,
                reference_range_to=reference_range_to,
                unit=unit,
                des=des,
            )
            #messages.success(request, "Parameter added successfully!")
            # Redirect and append query parameters manually
            return redirect(f"{request.path}?sort=new")
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all units for the dropdown
    units = Unit.objects.all()

    # Handle sorting and filtering for parameters
    sort_order = request.GET.get("sort", "new")  # Default to "new" (newest first)
    search_term = request.GET.get("query", "").strip()

    # Query all parameters and filter based on search
    parameters = Parameter.objects.all()
    if search_term:
        parameters = parameters.filter(
            Q(name__icontains=search_term) |
            Q(des__icontains=search_term)
        )

    # Adjust sorting based on the query parameter
    if sort_order == "asc":
        parameters = parameters.order_by("name")
    elif sort_order == "desc":
        parameters = parameters.order_by("-name")
    elif sort_order == "new":
        parameters = parameters.order_by("-id")  # Newest first by ID

    # Paginate parameters (4 entries per page)
    paginator = Paginator(parameters, 4)  # 4 items per page
    page_number = request.GET.get("page", 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data for the frontend
    pagination_data = {
        "has_previous": page_obj.has_previous(),
        "previous_page_number": page_obj.previous_page_number() if page_obj.has_previous() else None,
        "current_page": page_obj.number,
        "has_next": page_obj.has_next(),
        "next_page_number": page_obj.next_page_number() if page_obj.has_next() else None,
    }

    # Render the template
    return render(request, "parameter_superadmin.html", {
        "units": units,               # Pass all units for the dropdown
        "parameters": page_obj,       # Paginated and sorted parameters
        "sort_order": sort_order,     # Current sort order
        "search_term": search_term,   # Current search query
        "pagination_data": pagination_data,  # Data for pagination controls
    })

def add_parameter_view_manager(request):
    if request.method == "POST":
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
        if Parameter.objects.filter(name__iexact=parameter_name).exists():
            messages.error(request, "A parameter with this name already exists.")
            return redirect("add_parameter_view")

        try:
            unit = Unit.objects.get(id=unit_id)
            Parameter.objects.create(
                name=parameter_name,
                reference_range_from=reference_range_from,
                reference_range_to=reference_range_to,
                unit=unit,
                des=des,
            )
            #messages.success(request, "Parameter added successfully!")
            # Redirect and append query parameters manually
            return redirect(f"{request.path}?sort=new")
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all units for the dropdown
    units = Unit.objects.all()

    # Handle sorting and filtering for parameters
    sort_order = request.GET.get("sort", "new")  # Default to "new" (newest first)
    search_term = request.GET.get("query", "").strip()

    # Query all parameters and filter based on search
    parameters = Parameter.objects.all()
    if search_term:
        parameters = parameters.filter(
            Q(name__icontains=search_term) |
            Q(des__icontains=search_term)
        )

    # Adjust sorting based on the query parameter
    if sort_order == "asc":
        parameters = parameters.order_by("name")
    elif sort_order == "desc":
        parameters = parameters.order_by("-name")
    elif sort_order == "new":
        parameters = parameters.order_by("-id")  # Newest first by ID

    # Paginate parameters (4 entries per page)
    paginator = Paginator(parameters, 4)  # 4 items per page
    page_number = request.GET.get("page", 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data for the frontend
    pagination_data = {
        "has_previous": page_obj.has_previous(),
        "previous_page_number": page_obj.previous_page_number() if page_obj.has_previous() else None,
        "current_page": page_obj.number,
        "has_next": page_obj.has_next(),
        "next_page_number": page_obj.next_page_number() if page_obj.has_next() else None,
    }

    # Render the template
    return render(request, "parameter_manager.html", {
        "units": units,               # Pass all units for the dropdown
        "parameters": page_obj,       # Paginated and sorted parameters
        "sort_order": sort_order,     # Current sort order
        "search_term": search_term,   # Current search query
        "pagination_data": pagination_data,  # Data for pagination controls
    })

def add_parameter_view_doctor(request):
    if request.method == "POST":
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
        if Parameter.objects.filter(name__iexact=parameter_name).exists():
            messages.error(request, "A parameter with this name already exists.")
            return redirect("add_parameter_view")

        try:
            unit = Unit.objects.get(id=unit_id)
            Parameter.objects.create(
                name=parameter_name,
                reference_range_from=reference_range_from,
                reference_range_to=reference_range_to,
                unit=unit,
                des=des,
            )
            #messages.success(request, "Parameter added successfully!")
            # Redirect and append query parameters manually
            return redirect(f"{request.path}?sort=new")
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all units for the dropdown
    units = Unit.objects.all()

    # Handle sorting and filtering for parameters
    sort_order = request.GET.get("sort", "new")  # Default to "new" (newest first)
    search_term = request.GET.get("query", "").strip()

    # Query all parameters and filter based on search
    parameters = Parameter.objects.all()
    if search_term:
        parameters = parameters.filter(
            Q(name__icontains=search_term) |
            Q(des__icontains=search_term)
        )

    # Adjust sorting based on the query parameter
    if sort_order == "asc":
        parameters = parameters.order_by("name")
    elif sort_order == "desc":
        parameters = parameters.order_by("-name")
    elif sort_order == "new":
        parameters = parameters.order_by("-id")  # Newest first by ID

    # Paginate parameters (4 entries per page)
    paginator = Paginator(parameters, 4)  # 4 items per page
    page_number = request.GET.get("page", 1)
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.get_page(1)
    except EmptyPage:
        page_obj = paginator.get_page(paginator.num_pages)

    # Pagination data for the frontend
    pagination_data = {
        "has_previous": page_obj.has_previous(),
        "previous_page_number": page_obj.previous_page_number() if page_obj.has_previous() else None,
        "current_page": page_obj.number,
        "has_next": page_obj.has_next(),
        "next_page_number": page_obj.next_page_number() if page_obj.has_next() else None,
    }

    # Render the template
    return render(request, "parameter_doctor.html", {
        "units": units,               # Pass all units for the dropdown
        "parameters": page_obj,       # Paginated and sorted parameters
        "sort_order": sort_order,     # Current sort order
        "search_term": search_term,   # Current search query
        "pagination_data": pagination_data,  # Data for pagination controls
    })

def edit_parameter_view_radiologist(request, parameter_id):
    # Fetch the parameter to edit
    parameter = get_object_or_404(Parameter, id=parameter_id)

    if request.method == "POST":
        # Get form data from the POST request
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
       # if Parameter.objects.filter(name__iexact=parameter_name).exists():
        #    messages.error(request, "A parameter with this name already exists.")
         #   return redirect("add_parameter_view")

        # Check if all required fields are filled
        #if not parameter_name or not reference_range_from or not reference_range_to or not unit_id or not description:
         #   messages.error(request, "All fields are required.")
          #  return redirect("edit_parameter_view", parameter_id=parameter.id)

        try:
            # Fetch unit and update parameter details
            unit = Unit.objects.get(id=unit_id)

            parameter.name = parameter_name
            parameter.reference_range_from = reference_range_from
            parameter.reference_range_to = reference_range_to
            parameter.des = des

            parameter.unit = unit
            parameter.save()
            print(parameter.des)

            # Show success message and redirect
            #messages.success(request, "Parameter updated successfully!")
            return redirect("add_parameter_view_radiologist")  # Adjust the redirect target as necessary
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all available units for the dropdown
    units = Unit.objects.all()

    return render(request, "parameter_radiologist.html", {
        "parameter": parameter,  # Pass the existing parameter to pre-fill the form
        "units": units,   
                 "is_edit": True,  # Indicates the form is for editing
   # Pass the list of units for the dropdown
    })
    
def edit_parameter_view_pathologist(request, parameter_id):
    # Fetch the parameter to edit
    parameter = get_object_or_404(Parameter, id=parameter_id)

    if request.method == "POST":
        # Get form data from the POST request
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
       # if Parameter.objects.filter(name__iexact=parameter_name).exists():
        #    messages.error(request, "A parameter with this name already exists.")
        #    return redirect("add_parameter_view")

        # Check if all required fields are filled
        #if not parameter_name or not reference_range_from or not reference_range_to or not unit_id or not description:
         #   messages.error(request, "All fields are required.")
          #  return redirect("edit_parameter_view", parameter_id=parameter.id)

        try:
            # Fetch unit and update parameter details
            unit = Unit.objects.get(id=unit_id)

            parameter.name = parameter_name
            parameter.reference_range_from = reference_range_from
            parameter.reference_range_to = reference_range_to
            parameter.des = des

            parameter.unit = unit
            parameter.save()
            print(parameter.des)

            # Show success message and redirect
            #messages.success(request, "Parameter updated successfully!")
            return redirect("add_parameter_view_pathologist")  # Adjust the redirect target as necessary
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all available units for the dropdown
    units = Unit.objects.all()

    return render(request, "parameter_pathologist.html", {
        "parameter": parameter,  # Pass the existing parameter to pre-fill the form
        "units": units,   
                 "is_edit": True,  # Indicates the form is for editing
   # Pass the list of units for the dropdown
    })

def edit_parameter_view_superadmin(request, parameter_id):
    # Fetch the parameter to edit
    parameter = get_object_or_404(Parameter, id=parameter_id)

    if request.method == "POST":
        # Get form data from the POST request
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
        #if Parameter.objects.filter(name__iexact=parameter_name).exists():
       #    messages.error(request, "A parameter with this name already exists.")
        #    return redirect("add_parameter_view")

        # Check if all required fields are filled
        #if not parameter_name or not reference_range_from or not reference_range_to or not unit_id or not description:
         #   messages.error(request, "All fields are required.")
          #  return redirect("edit_parameter_view", parameter_id=parameter.id)

        try:
            # Fetch unit and update parameter details
            unit = Unit.objects.get(id=unit_id)

            parameter.name = parameter_name
            parameter.reference_range_from = reference_range_from
            parameter.reference_range_to = reference_range_to
            parameter.des = des

            parameter.unit = unit
            parameter.save()
            print(parameter.des)

            # Show success message and redirect
            #messages.success(request, "Parameter updated successfully!")
            return redirect("add_parameter_view_superadmin")  # Adjust the redirect target as necessary
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all available units for the dropdown
    units = Unit.objects.all()

    return render(request, "parameter_superadmin.html", {
        "parameter": parameter,  # Pass the existing parameter to pre-fill the form
        "units": units,   
                 "is_edit": True,  # Indicates the form is for editing
   # Pass the list of units for the dropdown
    })

def edit_parameter_view_manager(request, parameter_id):
    # Fetch the parameter to edit
    parameter = get_object_or_404(Parameter, id=parameter_id)

    if request.method == "POST":
        # Get form data from the POST request
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
       # if Parameter.objects.filter(name__iexact=parameter_name).exists():
        #    messages.error(request, "A parameter with this name already exists.")
         #   return redirect("add_parameter_view")

        # Check if all required fields are filled
        #if not parameter_name or not reference_range_from or not reference_range_to or not unit_id or not description:
         #   messages.error(request, "All fields are required.")
          #  return redirect("edit_parameter_view", parameter_id=parameter.id)

        try:
            # Fetch unit and update parameter details
            unit = Unit.objects.get(id=unit_id)

            parameter.name = parameter_name
            parameter.reference_range_from = reference_range_from
            parameter.reference_range_to = reference_range_to
            parameter.des = des

            parameter.unit = unit
            parameter.save()
            print(parameter.des)

            # Show success message and redirect
            #messages.success(request, "Parameter updated successfully!")
            return redirect("add_parameter_view_manager")  # Adjust the redirect target as necessary
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all available units for the dropdown
    units = Unit.objects.all()

    return render(request, "parameter_manager.html", {
        "parameter": parameter,  # Pass the existing parameter to pre-fill the form
        "units": units,   
                 "is_edit": True,  # Indicates the form is for editing
   # Pass the list of units for the dropdown
    })

def edit_parameter_view_doctor(request, parameter_id):
    # Fetch the parameter to edit
    parameter = get_object_or_404(Parameter, id=parameter_id)

    if request.method == "POST":
        # Get form data from the POST request
        parameter_name = request.POST.get("parameter_name")
        reference_range_from = request.POST.get("reference_range_from")
        reference_range_to = request.POST.get("reference_range_to")
        unit_id = request.POST.get("unit")
        des = request.POST.get("des")
       # if Parameter.objects.filter(name__iexact=parameter_name).exists():
        #    messages.error(request, "A parameter with this name already exists.")
         #   return redirect("add_parameter_view")

        # Check if all required fields are filled
        #if not parameter_name or not reference_range_from or not reference_range_to or not unit_id or not description:
         #   messages.error(request, "All fields are required.")
          #  return redirect("edit_parameter_view", parameter_id=parameter.id)

        try:
            # Fetch unit and update parameter details
            unit = Unit.objects.get(id=unit_id)

            parameter.name = parameter_name
            parameter.reference_range_from = reference_range_from
            parameter.reference_range_to = reference_range_to
            parameter.des = des

            parameter.unit = unit
            parameter.save()
            print(parameter.des)

            # Show success message and redirect
            #messages.success(request, "Parameter updated successfully!")
            return redirect("add_parameter_view_doctor")  # Adjust the redirect target as necessary
        except Unit.DoesNotExist:
            messages.error(request, "Selected unit does not exist.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    # Fetch all available units for the dropdown
    units = Unit.objects.all()

    return render(request, "parameter_doctor.html", {
        "parameter": parameter,  # Pass the existing parameter to pre-fill the form
        "units": units,   
                 "is_edit": True,  # Indicates the form is for editing
   # Pass the list of units for the dropdown
    })

def delete_parameter_view_radiologist(request, parameter_id):
    if request.method == "POST":
        try:
            parameter = get_object_or_404(Parameter, id=parameter_id)
            parameter.delete()
            return JsonResponse({"status": "success", "message": f"Parameter '{parameter_id}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

def delete_parameter_view_pathologist(request, parameter_id):
    if request.method == "POST":
        try:
            parameter = get_object_or_404(Parameter, id=parameter_id)
            parameter.delete()
            return JsonResponse({"status": "success", "message": f"Parameter '{parameter_id}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

def delete_parameter_view_superadmin(request, parameter_id):
    if request.method == "POST":
        try:
            parameter = get_object_or_404(Parameter, id=parameter_id)
            parameter.delete()
            return JsonResponse({"status": "success", "message": f"Parameter '{parameter_id}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

def delete_parameter_view_manager(request, parameter_id):
    if request.method == "POST":
        try:
            parameter = get_object_or_404(Parameter, id=parameter_id)
            parameter.delete()
            return JsonResponse({"status": "success", "message": f"Parameter '{parameter_id}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

def delete_parameter_view_doctor(request, parameter_id):
    if request.method == "POST":
        try:
            parameter = get_object_or_404(Parameter, id=parameter_id)
            parameter.delete()
            return JsonResponse({"status": "success", "message": f"Parameter '{parameter_id}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

def update_unit_radiologist(request):
    if request.method == 'POST':
        # Get the unit ID and new name from the POST request
        unit_id = request.POST.get('id')
        new_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=new_name).exclude(id=unit_id).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')

        # Check if both values are provided
        if unit_id and new_name:
            # Fetch the Unit object and update it
            unit = get_object_or_404(Unit, id=unit_id)
            unit.name = new_name
            unit.save()  # Save the updated unit

            # Add a success message
           # messages.success(request, "Unit updated successfully!")

            return redirect('units_radiologist')  # Redirect to the unit list page

        # Add an error message if ID or name is missing
        messages.error(request, "Both unit ID and new name are required.")

    return HttpResponse("Invalid request", status=400)

def update_unit_pathologist(request):
    if request.method == 'POST':
        # Get the unit ID and new name from the POST request
        unit_id = request.POST.get('id')
        new_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=new_name).exclude(id=unit_id).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')
        # Check if both values are provided
        if unit_id and new_name:
            # Fetch the Unit object and update it
            unit = get_object_or_404(Unit, id=unit_id)
            unit.name = new_name
            unit.save()  # Save the updated unit

            # Add a success message
            #messages.success(request, "Unit updated successfully!")

            return redirect('units_pathologist')  # Redirect to the unit list page

        # Add an error message if ID or name is missing
        messages.error(request, "Both unit ID and new name are required.")

    return HttpResponse("Invalid request", status=400)

def update_unit_superadmin(request):
    if request.method == 'POST':
        # Get the unit ID and new name from the POST request
        unit_id = request.POST.get('id')
        new_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=new_name).exclude(id=unit_id).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')

        # Check if both values are provided
        if unit_id and new_name:
            # Fetch the Unit object and update it
            unit = get_object_or_404(Unit, id=unit_id)
            unit.name = new_name
            unit.save()  # Save the updated unit

            # Add a success message
            #messages.success(request, "Unit updated successfully!")

            return redirect('units_superadmin')  # Redirect to the unit list page

        # Add an error message if ID or name is missing
        messages.error(request, "Both unit ID and new name are required.")

    return HttpResponse("Invalid request", status=400)

def update_unit_manager(request):
    if request.method == 'POST':
        # Get the unit ID and new name from the POST request
        unit_id = request.POST.get('id')
        new_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=new_name).exclude(id=unit_id).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')

        # Check if both values are provided
        if unit_id and new_name:
            # Fetch the Unit object and update it
            unit = get_object_or_404(Unit, id=unit_id)
            unit.name = new_name
            unit.save()  # Save the updated unit

            # Add a success message
            #messages.success(request, "Unit updated successfully!")

            return redirect('units_manager')  # Redirect to the unit list page

        # Add an error message if ID or name is missing
        messages.error(request, "Both unit ID and new name are required.")

    return HttpResponse("Invalid request", status=400)

def update_unit_doctor(request):
    if request.method == 'POST':
        # Get the unit ID and new name from the POST request
        unit_id = request.POST.get('id')
        new_name = request.POST.get('name')
        if Unit.objects.filter(name__iexact=new_name).exclude(id=unit_id).exists():
            messages.error(request, "A unit with this name already exists.")
            return redirect('units')

        # Check if both values are provided
        if unit_id and new_name:
            # Fetch the Unit object and update it
            unit = get_object_or_404(Unit, id=unit_id)
            unit.name = new_name
            unit.save()  # Save the updated unit

            # Add a success message
            #messages.success(request, "Unit updated successfully!")

            return redirect('units_doctor')  # Redirect to the unit list page

        # Add an error message if ID or name is missing
        messages.error(request, "Both unit ID and new name are required.")

    return HttpResponse("Invalid request", status=400)

def delete_unit_view_radiologist(request):
    if request.method == 'POST':
        try:
            # Ensure you're reading the raw JSON body
            data = json.loads(request.body)
            unit_id = data.get('id')

            if not unit_id:
                return JsonResponse({"status": "error", "message": "Unit ID missing."})

            unit = get_object_or_404(Unit, id=unit_id)
            unit_name = unit.name  # Save name for response

            # Deleting the unit
            unit.delete()
            
            # Success response
            return JsonResponse({"status": "success", "message": f"Unit '{unit_name}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"An unexpected error occurred: {str(e)}"})

    return JsonResponse({"status": "error", "message": "Invalid request method."})

def delete_unit_view_pathologist(request):
    if request.method == 'POST':
        try:
            # Ensure you're reading the raw JSON body
            data = json.loads(request.body)
            unit_id = data.get('id')

            if not unit_id:
                return JsonResponse({"status": "error", "message": "Unit ID missing."})

            unit = get_object_or_404(Unit, id=unit_id)
            unit_name = unit.name  # Save name for response

            # Deleting the unit
            unit.delete()
            
            # Success response
            return JsonResponse({"status": "success", "message": f"Unit '{unit_name}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"An unexpected error occurred: {str(e)}"})

    return JsonResponse({"status": "error", "message": "Invalid request method."})

def delete_unit_view_superadmin(request):
    if request.method == 'POST':
        try:
            # Ensure you're reading the raw JSON body
            data = json.loads(request.body)
            unit_id = data.get('id')

            if not unit_id:
                return JsonResponse({"status": "error", "message": "Unit ID missing."})

            unit = get_object_or_404(Unit, id=unit_id)
            unit_name = unit.name  # Save name for response

            # Deleting the unit
            unit.delete()
            
            # Success response
            return JsonResponse({"status": "success", "message": f"Unit '{unit_name}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"An unexpected error occurred: {str(e)}"})

    return JsonResponse({"status": "error", "message": "Invalid request method."})

def delete_unit_view_manager(request):
    if request.method == 'POST':
        try:
            # Ensure you're reading the raw JSON body
            data = json.loads(request.body)
            unit_id = data.get('id')

            if not unit_id:
                return JsonResponse({"status": "error", "message": "Unit ID missing."})

            unit = get_object_or_404(Unit, id=unit_id)
            unit_name = unit.name  # Save name for response

            # Deleting the unit
            unit.delete()
            
            # Success response
            return JsonResponse({"status": "success", "message": f"Unit '{unit_name}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"An unexpected error occurred: {str(e)}"})

    return JsonResponse({"status": "error", "message": "Invalid request method."})

def delete_unit_view_doctor(request):
    if request.method == 'POST':
        try:
            # Ensure you're reading the raw JSON body
            data = json.loads(request.body)
            unit_id = data.get('id')

            if not unit_id:
                return JsonResponse({"status": "error", "message": "Unit ID missing."})

            unit = get_object_or_404(Unit, id=unit_id)
            unit_name = unit.name  # Save name for response

            # Deleting the unit
            unit.delete()
            
            # Success response
            return JsonResponse({"status": "success", "message": f"Unit '{unit_name}' deleted successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"An unexpected error occurred: {str(e)}"})

    return JsonResponse({"status": "error", "message": "Invalid request method."})

def edit_category_radiologist(request, id):
    category = get_object_or_404(PathologyCategory, id=id)

    if request.method == 'POST':
        name = request.POST.get('category_name', '').strip()

        if not name:
           # messages.error(request, 'Category name is required!')
            return render(request, 'pathology_radiologist.html', {'category': category})

        if PathologyCategory.objects.filter(name=name).exclude(id=id).exists():
           # messages.error(request, 'A category with this name already exists!')
            return render(request, 'pathology_radiologist.html', {'category': category})

        try:
            category.name = name
            category.save()
           # messages.success(request, 'Category updated successfully!')
            return redirect('pathology_radiologist')
        except Exception as e:
            messages.error(request, f'Error updating category: {e}')

    return render(request, 'pathology_radiologist.html', {'category': category})

def edit_category_pathologist(request, id):
    category = get_object_or_404(PathologyCategory, id=id)

    if request.method == 'POST':
        name = request.POST.get('category_name', '').strip()

        if not name:
           # messages.error(request, 'Category name is required!')
            return render(request, 'pathology_pathologist.html', {'category': category})

        if PathologyCategory.objects.filter(name=name).exclude(id=id).exists():
           # messages.error(request, 'A category with this name already exists!')
            return render(request, 'pathology_pathologist.html', {'category': category})

        try:
            category.name = name
            category.save()
           # messages.success(request, 'Category updated successfully!')
            return redirect('pathology_pathologist')
        except Exception as e:
            messages.error(request, f'Error updating category: {e}')

    return render(request, 'pathology_pathologist.html', {'category': category})

def edit_category_doctor(request, id):
    category = get_object_or_404(PathologyCategory, id=id)

    if request.method == 'POST':
        name = request.POST.get('category_name', '').strip()

        if not name:
           # messages.error(request, 'Category name is required!')
            return render(request, 'pathology_doctor.html', {'category': category})

        if PathologyCategory.objects.filter(name=name).exclude(id=id).exists():
           # messages.error(request, 'A category with this name already exists!')
            return render(request, 'pathology_doctor.html', {'category': category})

        try:
            category.name = name
            category.save()
           # messages.success(request, 'Category updated successfully!')
            return redirect('pathology_doctor')
        except Exception as e:
            messages.error(request, f'Error updating category: {e}')

    return render(request, 'pathology_doctor.html', {'category': category})

def edit_category_superadmin(request, id):
    category = get_object_or_404(PathologyCategory, id=id)

    if request.method == 'POST':
        name = request.POST.get('category_name', '').strip()

        if not name:
           # messages.error(request, 'Category name is required!')
            return render(request, 'pathology_superadmin.html', {'category': category})

        if PathologyCategory.objects.filter(name=name).exclude(id=id).exists():
           # messages.error(request, 'A category with this name already exists!')
            return render(request, 'pathology_superadmin.html', {'category': category})

        try:
            category.name = name
            category.save()
           # messages.success(request, 'Category updated successfully!')
            return redirect('pathology_superadmin')
        except Exception as e:
            messages.error(request, f'Error updating category: {e}')

    return render(request, 'pathology_superadmin.html', {'category': category})

def edit_category_manager(request, id):
    category = get_object_or_404(PathologyCategory, id=id)

    if request.method == 'POST':
        name = request.POST.get('category_name', '').strip()

        if not name:
           # messages.error(request, 'Category name is required!')
            return render(request, 'pathology_manager.html', {'category': category})

        if PathologyCategory.objects.filter(name=name).exclude(id=id).exists():
           # messages.error(request, 'A category with this name already exists!')
            return render(request, 'pathology_manager.html', {'category': category})

        try:
            category.name = name
            category.save()
           # messages.success(request, 'Category updated successfully!')
            return redirect('pathology_manager')
        except Exception as e:
            messages.error(request, f'Error updating category: {e}')

    return render(request, 'pathology_manager.html', {'category': category})

@csrf_exempt
def delete_category_radiologist(request, id):
    if request.method == "POST":
        try:
            category = get_object_or_404(PathologyCategory, id=id)
            category.delete()
            return JsonResponse({"status": "success", "message": "Category deleted successfully."})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

@csrf_exempt
def delete_category_pathologist(request, id):
    if request.method == "POST":
        try:
            category = get_object_or_404(PathologyCategory, id=id)
            category.delete()
            return JsonResponse({"status": "success", "message": "Category deleted successfully."})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

@csrf_exempt
def delete_category_doctor(request, id):
    if request.method == "POST":
        try:
            category = get_object_or_404(PathologyCategory, id=id)
            category.delete()
            return JsonResponse({"status": "success", "message": "Category deleted successfully."})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

@csrf_exempt
def delete_category_superadmin(request, id):
    if request.method == "POST":
        try:
            category = get_object_or_404(PathologyCategory, id=id)
            category.delete()
            return JsonResponse({"status": "success", "message": "Category deleted successfully."})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

@csrf_exempt
def delete_category_manager(request, id):
    if request.method == "POST":
        try:
            category = get_object_or_404(PathologyCategory, id=id)
            category.delete()
            return JsonResponse({"status": "success", "message": "Category deleted successfully."})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Error: {str(e)}"})
    return JsonResponse({"status": "error", "message": "Invalid request method."})

# Display the Product List Page
def add_product(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        product_type = request.POST.get('product_type')

        
        if Product.objects.filter(name__iexact=name, product_type=product_type).exists():
            return JsonResponse({'success': False, 'error': 'Product already exists.'})

       
        product = Product.objects.create(name=name, product_type=product_type)
        return JsonResponse({'success': True, 'product': {'id': product.id, 'name': product.name, 'product_type': product.product_type}})
    
def edit_product(request):
    if request.method == 'POST':
        product_id = request.POST.get('id')
        name = request.POST.get('name').strip()
        product_type = request.POST.get('product_type')

        try:
            product = Product.objects.get(id=product_id)

            # Check if another product with the same name AND same type exists
            if Product.objects.filter(name=name, product_type=product_type).exclude(id=product_id).exists():
                return JsonResponse({'success': False, 'error': 'A product with this name and type already exists.'}, status=400)
            
            product.name = name
            product.product_type = product_type
            product.save()

            return JsonResponse({
                'success': True,
                'product': {
                    'id': product.id,
                    'name': product.name,
                    'product_type': product.product_type,
                }
            })
        except Product.DoesNotExist:
            return JsonResponse({'success': False}, status=404)

@csrf_exempt  
def delete_product(request, product_id):
    if request.method == 'DELETE':
        product = get_object_or_404(Product, id=product_id)
        product.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)

def products(request):
    products = Product.objects.all().order_by('-id')
    paginator = Paginator(products, 5)  # Show 10 products per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'product_list.html', {'products': products,'page_obj': page_obj})

def category_list(request):
    categories = Category.objects.all().order_by('-id')
    paginator = Paginator(categories, 5)  # Show 5 categories per page

    page_number = request.GET.get('page')
    categories = paginator.get_page(page_number)
    return render(request, 'category_list.html', {'categories': categories})

@csrf_exempt
def category(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_name = data.get("category_name", "").strip()

            if not category_name:
                return JsonResponse({"success": False, "error": "Category name cannot be empty."})

            
            if Category.objects.filter(name__iexact=category_name).exists():
                return JsonResponse({"success": False, "error": "Category already exists in the database."})

          
            category = Category.objects.create(name=category_name)

            return JsonResponse({"success": True, "category": {"id": category.id, "name": category.name}})
        
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Invalid JSON format."})

    return JsonResponse({"success": False, "error": "Invalid request method."})

# View to delete a category
def category_dlt(request, category_id):
    if request.method == 'POST':
        try:
            category = Category.objects.get(id=category_id)
            category.delete()  # Delete the category from the database
            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# View to edit a category
def category_edt(request, category_id):
    if request.method == 'POST':
        category_name = request.POST.get('category_name')
        try:
            category = Category.objects.get(id=category_id)
            category.name = category_name
            category.save()
            return JsonResponse({'success': True, 'name': category.name})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})
            

def findings_list(request):
    findings = Finding.objects.all().order_by('-created_at') 
    categories = Category.objects.all()
    paginator = Paginator(findings, 5)  # Show 10 findings per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'findings_list.html', {'findings': findings, 'categories': categories,'page_obj': page_obj})

@csrf_exempt
def add_finding(request):
    if request.method == 'POST':
        name = request.POST.get('finding').strip()
        category_id = request.POST.get('category')
        description = request.POST.get('description').strip()

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid category selected.'})

        
        if Finding.objects.filter(name__iexact=name, category=category).exists():
            return JsonResponse({'success': False, 'error': 'This finding already exists in the selected category.'})

        new_finding = Finding.objects.create(
            name=name,
            category=category,
            description=description
        )

        response_data = {
            'success': True,
            'finding': {
                'id': new_finding.id,
                'name': new_finding.name,
                'category': new_finding.category.name,
                'description': new_finding.description,
            }
        }
        return JsonResponse(response_data)
        

@csrf_exempt
def edit_finding(request, finding_id):
    if request.method == 'GET':  # Add a GET method to fetch the finding data
        finding = get_object_or_404(Finding, id=finding_id)
        data = {
            'id': finding.id,
            'name': finding.name,
            'category_id': finding.category.id,
            'description': finding.description,
        }
        return JsonResponse(data, status=200)
    elif request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('finding')
        category_id = data.get('category')
        description = data.get('description')

        finding = get_object_or_404(Finding, id=finding_id)
        category = get_object_or_404(Category, id=category_id)

        # Check if a finding with the same name and category already exists (excluding the current one)
        existing_finding = Finding.objects.filter(name=name, category=category).exclude(id=finding_id).first()
        if existing_finding:
            return JsonResponse({'error': 'A finding with this name already exists in the selected category!'}, status=400)
        
        finding.name = name
        finding.category = category
        finding.description = description
        finding.save()
        return JsonResponse({'message': 'Finding updated successfully!'})

@csrf_exempt
def delete_finding(request, finding_id):
    if request.method == 'DELETE':
        finding = get_object_or_404(Finding, id=finding_id)
        finding.delete()
        return JsonResponse({'message': 'Finding deleted successfully!'})
#End

def calendar_view(request):
    # Fetch all events
    
    events = Calendar.objects.all().order_by('-id')
    user=request.user
    role=user.role.name
    if role == "Doctor":
        base_template = "dashboard_doctor.html"
    elif role == "Super Admin":
        base_template = "dashboard_superadmin.html"
    elif role == "Manager":
        base_template = "dashboard_manager.html"
    elif role == "Accountant":
        base_template = "dashboard_accountant.html"
    elif role == "Receptionist":
        base_template = "dashboard_receptionist.html"
    elif role == "Billing":
        base_template = "dashboard_billing.html"
    elif role == "Radiologist":
        base_template = "dashboard_radiologist.html"
    elif role == "Pathologist":
        base_template = "dashboard_pathologist.html"
    elif role == "Pharmacist":
        base_template = "dashboard_pharmacist.html"
    elif role == "Head Nurse":
        base_template = "dashboard_headnurse.html"

    elif role == "Nurse":
        base_template = "dashboard_nurse.html"
    elif role == "Admin":
        base_template = "dashboard_admin.html"
    else:
        base_template = "dashboard_doctor.html"

    # Handle type filter
    selected_type = request.GET.get('type', '')  # Get the selected type from the query parameters
    if selected_type:
        events = events.filter(type=selected_type)
    

    # Get unique types for the dropdown
    unique_types = Calendar.objects.values_list('type', flat=True).distinct()
    paginator = Paginator(events, 10)  # Show 10 events per page
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    print(f"Total events: {events.count()}")

    context = {
        'events': page_obj.object_list,
        'page_obj': page_obj,
        
        'unique_types': unique_types,
        'selected_type': selected_type,
        'base_template':base_template  # Keep track of the selected type for the dropdown
    }
    return render(request, 'cal1.html', context)

def save_calendar_event(request):
    user=request.user
    roles = request.session['role']
    print("session role",roles)
    role_name=user.role.name
    print(role_name)
    
    if request.method == "POST":
        # Extract form data
        calendar_type = request.POST.get('type')
        date = request.POST.get('date')  # or 'start_date' and 'end_date' for vacation
        description = request.POST.get('description')
        

        # For Vacation type, check for start_date and end_date
        if calendar_type == "Vacation":
            start_date = request.POST.get('start_date')
            end_date = request.POST.get('end_date')
            # Handle Vacation logic (e.g., saving two date fields if needed)
            # Optionally, parse the dates using `parse_date()` if required
            start_date_parsed = parse_date(start_date) if start_date else None
            end_date_parsed = parse_date(end_date) if end_date else None

            # Save the Vacation record with the start and end dates
            event = Calendar.objects.create(
                type=calendar_type,
                date=start_date_parsed,  # You can store the start date or another logic
                description=description,
                created_by=role_name,
                end_date=end_date_parsed

                
            )
            event.created_by=role_name

        else:  # For Activity and Holiday
            event_date = parse_date(date) if date else None
            event = Calendar.objects.create(
                type=calendar_type,
                date=event_date,
                description=description,
                
                created_by=role_name
            )
            

        return redirect(calendar_view)
    return redirect(calendar_view)

def edit_calendar_event(request):
    
    print("hai")
    print("Request Method: ", request.method)
    user=request.user
    role=user.role.name
    if role == "Doctor":
        base_template = "dashboard_doctor.html"
    elif role == "Super Admin":
        base_template = "dashboard_superadmin.html"
    elif role == "Nurse":
        base_template = "dashboard_nurse.html"
    elif role == "Admin":
        base_template = "dashboard_admin.html"
    elif role == "Manager":
        base_template = "dashboard_manager.html"
    elif role == "Head Nurse":
        base_template = "dashboard_headnurse.html"
    elif role == "Radiologist":
        base_template = "dashboard_radiologist.html"
    elif role == "Pathologist":
        base_template = "dashboard_pathologist.html"
    
    else:
        base_template = "dashboard_doctor.html"

    if request.method == 'POST':
        event_id = request.POST.get("id")
        event = Calendar.objects.get(id=event_id)
        
        event.type = request.POST.get("type")
        date = request.POST.get("date", "").strip()
        start_date=request.POST.get("start_date", "").strip()
        print(date)
        if date:
            event.date = parse_date(date)  # Ensure date is parsed correctly
        else:
            event.date = None  # Handle empty date properly

        # Parse and validate the end_date field (if applicable)
        end_date = request.POST.get("end_date", "").strip()
        if end_date:
            event.end_date = parse_date(end_date)
            event.date=parse_date(start_date)
        else:
            event.end_date = None  # Handle empty end_date
        event.description = request.POST.get("description")
        
        event.save()
        
        return redirect("calendar_view")
        
        
        

        

    # Render the page with the modal and pre-filled event data
    return render(request, 'cal1.html', {'event': event,'base_template':base_template})

def calendar_excel(request):
    # 🔹 Check if sorted data is sent from the frontend
    print("Received GET parameters:", request.GET)

    sorted_data = request.GET.get("sorted_data", "")
    print(f"Received sorted_data: {sorted_data}")

    print("this is --")
    
    print("hello")
    if sorted_data:
        rows = parse_sorted_data(sorted_data)
        print("hai sorted")
        print(rows)
        
    else:
        # 🔹 Fetch data from the database if no sorted data is provided
        events = Calendar.objects.all().order_by('-id')
        print("orm fetched")

        # 🔹 Apply search filter
        search_query = request.GET.get("search", "")
        if search_query:
            events = events.filter(
                Q(description__icontains=search_query) | Q(type__icontains=search_query)
            )

        # 🔹 Apply type filter
        selected_type = request.GET.get("type", "")
        if selected_type:
            events = events.filter(type=selected_type)

        # 🔹 Apply pagination (for display, not for export)
        paginator = Paginator(events, 10)
        page_number = request.GET.get("page")
        page_obj = paginator.get_page(page_number)

        # 🔹 Convert events to a list of lists (similar to `rows`)
        rows = [
            [event.date.strftime("%b %d %Y"), event.type, event.description, event.created_by]
            for event in page_obj.object_list
        ]

    # 🔹 Create an Excel workbook
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Calendar List"

    # 🔹 Write headers
    headers = ["Date", "Type", "Description", "Created By"]
    for col_num, header in enumerate(headers, 1):
        sheet.cell(row=1, column=col_num, value=header)

    # 🔹 Write sorted or fetched data
    for row_num, row in enumerate(rows, start=2):
        for col_num, cell_value in enumerate(row, start=1):
            sheet.cell(row=row_num, column=col_num, value=cell_value)

    # 🔹 Save the workbook to a BytesIO stream
    output = BytesIO()
    workbook.save(output)
    output.seek(0)

    # 🔹 Create the HTTP response
    response = HttpResponse(
        output,
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = "attachment; filename=calendar_list.xlsx"
    return response

def export_to_pdf(request):
    # Retrieve sorted data from frontend
    print("Received GET parameters:", request.GET)
    sorted_data = request.GET.get("sorted_data", "")
    corrected_rows = []  # Store data for PDF

    if sorted_data:
        print("🔹 Sorted data received:", sorted_data)

        rows = []
        for row in sorted_data.split("|"):
            row = row.strip().rstrip(",")  # Remove trailing comma
            
            parts = row.split(",", 2)  # Split at the **first two** commas ONLY
            if len(parts) == 3:
                date = parts[0] + "," + parts[1]  # Rejoin to get full date
                other_parts = parts[2].strip().split(",")  # Split remaining part
                
                if len(other_parts) == 3:  # Ensure exactly 2 more columns
                    final_row = [date] + other_parts  # Merge date with other columns
                    rows.append(final_row)
                else:
                    print(f"⚠️ Skipping malformed row: {row}")
            else:
                print(f"⚠️ Skipping row without date: {row}")

        print("✅ Parsed rows:", rows)

        for row in rows:
            print(f"Row: {row} (Length: {len(row)})")

        # Ensure correct order: ["Date", "Type", "Description", "Created by"]
        for row in rows:
            if len(row) == 4:  # Ensure each row has exactly 4 columns
                corrected_rows.append(row)
            else:
                print(f"⚠️ Skipping malformed row: {row}")

    # Debug final data
        print("📌 Final data to be added in PDF:", corrected_rows)

    else:
        print("❌ No sorted data found. Fetching from database.")
        events = Calendar.objects.all().order_by('-id')

        # Apply filters if needed
        selected_type = request.GET.get('type', '')
        if selected_type:
            events = events.filter(type=selected_type)

        paginator = Paginator(events, 10)  # Paginate events
        page_number = request.GET.get('page', 1)
        page_obj = paginator.get_page(page_number)

        # Convert queryset to list of lists for consistency with sorted_data
        corrected_rows = [[
            event.date.strftime("%b %d %Y"),
            event.type,
            event.description,
            event.created_by
        ] for event in page_obj]

    print("📌 Final data to be added in PDF:", corrected_rows)

    # Create an in-memory PDF
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    elements = []

    # Title
    title = [["Calendar List"]]
    title_table = Table(title, colWidths=[500])
    title_table.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 16),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
    ]))
    elements.append(title_table)

    # Column headers
    headers = ["Date", "Type", "Description", "Created by"]
    data = [headers]  # Start table with headers

    # Get default styles for text formatting
    styles = getSampleStyleSheet()

    # Add sorted or default data rows
    if corrected_rows:
        for row in corrected_rows:
            description_para = Paragraph(row[2], styles["BodyText"])  # Wrap text in description
            data.append([row[0], row[1], description_para, row[3]])
    else:
        print("⚠️ No data to add in PDF!")

    # Create Table with appropriate column widths
    table = Table(data, colWidths=[80, 80, 200, 100])  # Adjust column widths
    table_style=TableStyle([
         ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0056b3")),  # Header color
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),  # Header text color
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),  
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, 0), 12),
    ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
    ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ("FONTSIZE", (0, 1), (-1, -1), 10),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),  
    ])
    for i in range(1, len(data)):  # Skip the header (row 0)
        if i % 2 == 0:  # Even-indexed rows (starting from row 1, which is second row in UI)
            table_style.add("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f2f2f2"))  # Darker gray
    table.setStyle(table_style)
    elements.append(table)

    # Build PDF
    doc.build(elements)

    # Create HTTP Response
    buffer.seek(0)
    response = HttpResponse(buffer, content_type="application/pdf")
    response["Content-Disposition"] = "attachment; filename=calendar_list.pdf"
    return response

def tpa_view(request):
    user=request.user
    role=user.role.name
    if role == "Doctor":
        base_template = "dashboard_doctor.html"
    elif role == "Super Admin":
        base_template = "dashboard_superadmin.html"
    elif role == "Manager":
        base_template = "dashboard_manager.html"
    elif role == "Accountant":
        base_template = "dashboard_accountant.html"
    elif role == "Receptionist":
        base_template = "dashboard_receptionist.html"
    elif role == "Billing":
        base_template = "dashboard_billing.html"
    elif role == "Radiologist":
        base_template = "dashboard_radiologist.html"
    elif role == "Pathologist":
        base_template = "dashboard_pathologist.html"
    elif role == "Pharmacist":
        base_template = "dashboard_pharmacist.html"
    elif role == "Head Nurse":
        base_template = "dashboard_headnurse.html"

    elif role == "Nurse":
        base_template = "dashboard_nurse.html"
    elif role == "Admin":
        base_template = "dashboard_admin.html"
    else:
        base_template = "dashboard_doctor.html"
    print(role)
    tpa_objects = Tpa.objects.all().order_by('-id')
    paginator = Paginator(tpa_objects, 10)  # Show 10 events per page
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    return render(request,'tpa_view.html',{'tpa_objects': page_obj.object_list,'page_obj':page_obj,'role':role,'base_template':base_template})

def add_tpa(request):
    if request.method == "POST":
        name = request.POST.get('name')
        code = request.POST.get('code')
        contact_no = request.POST.get('contact_no')
        address = request.POST.get('address')
        contact_person_name = request.POST.get('contact_person_name')
        contact_person_phone = request.POST.get('contact_person_phone')

        

        Tpa.objects.create(
                name=name,
                code=code,
                contact_no=contact_no,
                address=address,
                contact_person_name=contact_person_name,
                contact_person_phone=contact_person_phone
            )

        
        return redirect('tpa_view')

    return redirect(tpa_view)

def edit_tpa(request):
    # Fetch the TPA object by its ID
    

    # Check if the request is a POST request
    if request.method == 'POST':
        # Get data from the form
        id=request.POST.get('id')
        name = request.POST.get('name')
        code = request.POST.get('code')
        contact_no = request.POST.get('contact')
        address = request.POST.get('address')
        contact_person_name = request.POST.get('contact_person_name')
        contact_person_phone = request.POST.get('contact_person_phone')
        tpa=get_object_or_404(Tpa,id=id)

        # Update the TPA fields
        tpa.name = name
        tpa.code = code
        tpa.contact_no = contact_no
        tpa.address = address
        tpa.contact_person_name = contact_person_name
        tpa.contact_person_phone = contact_person_phone

        # Save the updated TPA object
        tpa.save()

        # Redirect back to the TPA view page after saving the changes
        return redirect('tpa_view')

    # If GET request, render the modal with pre-filled data
    return render(request, 'tpa_view.html', {'tpa': tpa})

def delete_tpa(request, tpa_id):
    # Ensure the user has permission (optional)
    if request.method == "POST":
        tpa = get_object_or_404(Tpa, id=tpa_id)
        tpa.delete()
        
        return redirect(tpa_view)  # Replace with the name of your list view
    else:
       
        return redirect(tpa_view)
    
def delete_c(request, event_id):
    # Ensure the user has permission (optional)
    if request.method == "POST":
        print("dlete calndr")
        tpa = get_object_or_404(Calendar, id=event_id)
        tpa.delete()
        
        return redirect(calendar_view)  # Replace with the name of your list view
    else:
        
        return redirect(calendar_view)
    
def tpa_excel(request):
    sorted_data = request.GET.get("sorted_data", "")
    print("this is --")
    print(sorted_data)
    print("hello")
    if sorted_data:
        # 🔹 Use sorted frontend data
        rows = [process_row(row) for row in sorted_data.split("||")]
        print(rows)
        
    else:

    # Fetch data
        tpa = Tpa.objects.all().order_by('-id')
        search_query = request.GET.get('search', '')
        print(search_query)

        # Apply search filtration if a search query is provided
        if search_query:
            tpa = tpa.filter(
                # Searching by description or type, you can modify this based on your needs
                Q(description__icontains=search_query) | 
                Q(type__icontains=search_query)
            )
        # Check if filtration is applied
        selected_type = request.GET.get('type', '')
        if selected_type:
             tpa = tpa.filter(type=selected_type)
        paginator = Paginator(tpa, 10)  # Show 10 events per page
        page_number = request.GET.get('page')
        print(page_number)
        page_obj = paginator.get_page(page_number)
        rows = [
            [event.name, event.code, event.contact_no, event.address,event.contact_person_name,event.contact_person_phone]
            for event in page_obj.object_list
        ]
    
    

    # Create an in-memory workbook
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Calendar Events"

    # Write header row
    headers = ["Name", "Code", "Contact", "Address", "Contact_person_name", "Contact_person_phone"]
    for col_num, header in enumerate(headers, 1):
        sheet.cell(row=1, column=col_num, value=header)

    # Write data rows
    for row_num, row in enumerate(rows, start=2):
        for col_num, cell_value in enumerate(row, start=1):
            sheet.cell(row=row_num, column=col_num, value=cell_value)

    # Save the workbook to a BytesIO stream
    output = BytesIO()
    workbook.save(output)
    output.seek(0)

    # Create the HTTP response
    response = HttpResponse(
        output,
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = "attachment; filename=tpa_management_list.xlsx"
    return response

def tpa_pdf(request):
    # Retrieve sorting data from GET request
    sorted_data = request.GET.get("sorted_data", "")
    print(sorted_data)
    def format_address(address):
            # Split the address into words, preserving commas and spaces
            # Normalize spaces and remove hidden characters
            address = address.replace("\xa0", " ")  # Remove non-breaking spaces
            address = re.sub(r"\u200B", "", address)  # Remove zero-width spaces
            address = address.replace("\r\n", "\n")  # Standardize newlines

            words = re.split(r'([, ]+)', address)  # Keeps commas and spaces

            formatted_address = []
            line = []
            word_count = 0

            for word in words:
                if word.strip():  # Ignore empty strings
                    line.append(word)
                    word_count += 1
                
                if word_count == 3:  # Insert a newline after every 3 words/parts
                    formatted_address.append("".join(line))
                    line = []
                    word_count = 0

            if line:
                formatted_address.append("".join(line))  # Append remaining words

            return "\n".join(formatted_address) 
        
    if sorted_data:
    # 🔹 Use sorted frontend data
        rows = []
        for row in sorted_data.split("|"):
            parts = row.rsplit(",", 3)  # Split from the right at most 2 times (for Contact Person & Phone)

            if len(parts) >= 3:  # Ensure we have enough parts
                contact_person = parts[-3].strip()  # Second last part is Contact Person
                contact_phone = parts[-2].strip()   # Last part is Contact Phone

                first_part = parts[0].split(",", 3)  # Split at first three commas

                if len(first_part) >= 4:  # Ensure we have Name, Code, Contact, and Address
                    name, code, contact_no = first_part[0].strip(), first_part[1].strip(), first_part[2].strip()
                    # address = first_part[3].strip()  
                    address = format_address(first_part[3].strip())

                    rows.append([name, code, contact_no, address, contact_person, contact_phone])

                    # Debugging Statements
                    print(f"Debug: Extracted values -> Name: {name}, Code: {code}, Contact: {contact_no}, Address: {address}, Contact Person: {contact_person}, Phone: {contact_phone}")



    else:
        # Fetch data normally if no sorted data is provided
        tpa_records = Tpa.objects.all().order_by('-id')
        paginator = Paginator(tpa_records, 10)  # Paginate events
        page_number = request.GET.get('page', 1)
        page_obj = paginator.get_page(page_number)
        def format_address2(address):
            # Split the address into words, preserving commas and spaces
            address = address.replace("\xa0", " ")  # Remove non-breaking spaces
            address = re.sub(r"\u200B", "", address)  # Remove zero-width spaces
            address = address.replace("\r\n", "\n")  # Standardize newlines
            words = re.split(r'([, ]+)', address)  # Keeps commas and spaces

            formatted_address = []
            line = []
            word_count = 0

            for word in words:
                if word.strip():  # Ignore empty strings
                    line.append(word)
                    word_count += 1
                
                if word_count == 3:  # Insert a newline after every 3 words/parts
                    formatted_address.append("".join(line))
                    line = []
                    word_count = 0

            if line:
                formatted_address.append("".join(line))  # Append remaining words

            return "\n".join(formatted_address) 
        
        rows = [
            [tpa.name, tpa.code, tpa.contact_no,format_address2(tpa.address), tpa.contact_person_name, tpa.contact_person_phone]
            for tpa in page_obj
        ]

    # Create an in-memory PDF
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    elements = []

    # Title
    title = [["TPA Management List"]]
    title_table = Table(title, colWidths=[500])
    title_table.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 16),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
    ]))
    elements.append(title_table)

    # Column headers
    headers = ["Name", "Code", "Contact", "Address", "Contact Person", "Phone"]
    data = [headers] + rows  # Append headers and sorted/unsorted rows

    # Get default styles for text formatting
    styles = getSampleStyleSheet()

    # Create Table with appropriate column widths
    table = Table(data, colWidths=[100, 70, 80, 150, 120, 80])
    table_style=TableStyle([
         ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0056b3")),  # Header color
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),  # Header text color
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),  
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, 0), 12),
    ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
    ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ("FONTSIZE", (0, 1), (-1, -1), 10),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),  
    ])
    for i in range(1, len(data)):  # Skip the header (row 0)
        if i % 2 == 0:  # Even-indexed rows (starting from row 1, which is second row in UI)
            table_style.add("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f2f2f2"))  # Darker gray
    table.setStyle(table_style)
    

    elements.append(table)

    # Build PDF
    doc.build(elements)

    # Create HTTP Response
    buffer.seek(0)
    response = HttpResponse(buffer, content_type="application/pdf")
    response["Content-Disposition"] = "attachment; filename=tpa_management_list.pdf"
    return response

def check_unit_type(request):
    unit_type = request.GET.get('unit_type')
    exists = UnitType.objects.filter(unit_type__iexact=unit_type).exists()
    if exists:
        return JsonResponse({'error': "Unit type already exists."})
    return JsonResponse({'sucess': True})
    

def validate_unit_type(request):
    unit_type = request.GET.get('unit_type', '').strip()
    exclude_id = request.GET.get('exclude_id')

    if UnitType.objects.filter(unit_type=unit_type).exclude(id=exclude_id).exists():
        return JsonResponse({'error': 'This unit type already exists.'})
    
    return JsonResponse({'success': True})

def check_tax_category(request):
    name = request.GET.get('name')
    # Validate inputs
    if not name:
        return JsonResponse({'error': 'Name is required.'}, status=400)

    try:
        # Check if the tax category exists
        exists = TaxCategory.objects.filter(name__iexact=name).exists()
        if exists:
            return JsonResponse({'error': "Tax category already exists."})
        return JsonResponse({'success': True})
    except Exception as e:
        # Log the error (optional)
        print(f"Error in check_tax_category: {e}")
        return JsonResponse({'error': 'An unexpected error occurred.'}, status=500)
    

def validate_tax_category(request):
    name = request.GET.get('name')
    exclude_id = request.GET.get('exclude_id')

    # Validate inputs
    if not name :
        return JsonResponse({'error': 'Name is required.'}, status=400)

    try:
        # Check if the tax category exists
        exists = TaxCategory.objects.filter(name__iexact=name).exclude(id=exclude_id).exists()
        if exists:
            return JsonResponse({'error': "Tax category already exists."})
        return JsonResponse({'success': True})
    except Exception as e:
        # Log the error (optional)
        print(f"Error in check_tax_category: {e}")
        return JsonResponse({'error': 'An unexpected error occurred.'}, status=500)


def check_charge_type(request):
    charge_type = request.GET.get('charge_type')
    exists = ChargeType.objects.filter(charge_type__iexact=charge_type).exists()
    if exists:
        return JsonResponse({'error': "Charge type already exists."})
    return JsonResponse({'sucess': True})


def validate_charge_type(request):
    charge_type = request.GET.get('charge_type')
    exclude_id = request.GET.get('exclude_id')
    exist = ChargeType.objects.filter(charge_type=charge_type).exclude(id=exclude_id).exists()
    if exist:
        return JsonResponse({'error': 'This charge type already exists.'})
    
    return JsonResponse({'success': True})

def check_charge_category(request):
    charge_cat = request.GET.get('charge')
    exists = ChargeCategory.objects.filter(name__iexact=charge_cat).exists()
    if exists:
        return JsonResponse({'error': "Charge category already exists."})
    return JsonResponse({'sucess': True})
    

def validate_charge_category(request):
    charge = request.GET.get('charge', '').strip()
    exclude_id = request.GET.get('exclude_id')

    if ChargeCategory.objects.filter(name__iexact=charge).exclude(id=exclude_id).exists():
        return JsonResponse({'error': 'This charge category already exists.'})
    
    return JsonResponse({'success': True})


def check_charges(request):
    charge = request.GET.get('name')
    exists = Charges.objects.filter(charge_name__iexact=charge).exists()
    if exists:
        return JsonResponse({'error': "Charge name already exists."})
    return JsonResponse({'sucess': True})
    

def validate_charges(request):
    charge = request.GET.get('name', '').strip()
    exclude_id = request.GET.get('exclude_id')

    if Charges.objects.filter(charge_name__iexact=charge).exclude(id=exclude_id).exists():
        return JsonResponse({'error': 'This charge name already exists.'})
    
    return JsonResponse({'success': True})

def appointment_priority(request):

    query = request.GET.get('search', '')
    sort_order = request.GET.get('sort',  None)

    priorities = AppointmentPriority.objects.all()
    if query:
        priorities = AppointmentPriority.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
    if sort_order == 'asc':
        priorities = AppointmentPriority.objects.all().order_by('priority')
    elif sort_order == 'desc':
        priorities = AppointmentPriority.objects.all().order_by('-priority')
    else:
        priorities = AppointmentPriority.objects.all().order_by('-id')

    paginator = Paginator(priorities, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")

    return render (request, "appointment_priority.html", {
        'template_name':template_name,
        'priorities': page_obj,
        'page_obj': page_obj,
        'sort_order': sort_order,
        'query': query, 
    })

def add_priority(request):
    if request.method == 'POST':
        priorities = request.POST.getlist('name[]', [])
        errors = []
        added_any = False

        for priority_name in priorities:
            priority_name = priority_name.strip()

            if not priority_name:
                errors.append('Priority name cannot be empty!')
            elif AppointmentPriority.objects.filter(priority=priority_name).exists():
                errors.append(f'A priority with the name "{priority_name}" already exists!')
            else:
                try:
                    AppointmentPriority.objects.create(priority=priority_name)
                    added_any = True
                except Exception as e:
                    errors.append(f'An error occurred while adding "{priority_name}": {str(e)}')

        return redirect('appointment-priority')

def edit_priority(request):
    if request.method == 'POST':
        priority_id = request.POST.get('id')
        priority_name = request.POST.get('priority', '').strip()

        if not priority_name:
            return redirect('appointment-priority')
        else:
            try:
                existing_priority = AppointmentPriority.objects.filter(priority=priority_name).exclude(id=priority_id)
                if not existing_priority.exists():
                    priority = get_object_or_404(AppointmentPriority, id=priority_id)
                    priority.priority = priority_name
                    priority.save()
            except AppointmentPriority.DoesNotExist:
                pass

        return redirect('appointment-priority')
    
def delete_priority(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            priority_id = data.get('id')
            
            priority = get_object_or_404(AppointmentPriority, id=priority_id)
            priority.delete()
            
            return JsonResponse({'success': True})
        
        except AppointmentPriority.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Priority not found!'})
        
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

def shift(request):
    query = request.GET.get('search', '')
    sort_order = request.GET.get('sort', 'desc')
    sort_field = request.GET.get('sort_field', 'id')

    allowed_sort_fields = ['name', 'timefrom', 'timeto', 'id']
    if sort_field not in allowed_sort_fields:
        sort_field = 'id'

    sort_prefix = '' if sort_order == 'asc' else '-'
    sort_by = f"{sort_prefix}{sort_field}"

    shifts = Shift.objects.all()
    if query:
        shifts = shifts.filter(Q(name__icontains=query) | Q(description__icontains=query))

    shifts = shifts.order_by(sort_by)

    paginator = Paginator(shifts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':  
        shifts_data = [
            {
                'id': shift.id,
                'name': shift.name,
                'timefrom': shift.timefrom.strftime("%H:%M"),
                'timeto': shift.timeto.strftime("%H:%M")
            }
            for shift in page_obj
        ]
        return JsonResponse({'shifts': shifts_data})

    role_name = request.session.get('role', '')
    role_templates = {
        'Doctor': 'dashboard_doctor.html',
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Accountant': 'dashboard_accountant.html',
    }
    template_name = role_templates.get(role_name, 'dashboard_admin.html')

    return render(request, "shift.html", {
        'template_name': template_name,
        'shifts': page_obj,
        'page_obj': page_obj,
        'sort_order': sort_order,
        'sort_field': sort_field,
        'query': query,
    })

def add_shift(request):
    if request.method == 'POST':
        shift_name = request.POST.get('name', '').strip()
        time_from = request.POST.get('timefrom', '').strip()
        time_to = request.POST.get('timeto', '').strip()

        errors = []

        if not shift_name or not time_from or not time_to:
            return redirect('shift')
        
        if Shift.objects.filter(name=shift_name, timefrom=time_from, timeto=time_to).exists():
            return redirect('shift')

        try:
            Shift.objects.create(name=shift_name, timefrom=time_from, timeto=time_to)
        except Exception as e:
            pass

        return redirect('shift')
    
def edit_shift(request):
    if request.method == 'POST':
        shift_id = request.POST.get('id')
        shift_name = request.POST.get('name', '').strip()
        time_from = request.POST.get('timefrom', '').strip()
        time_to = request.POST.get('timeto', '').strip()

        if not shift_name or not time_from or not time_to:
            return redirect('shift')
        else:
            try:
                existing_shift = Shift.objects.filter(name=shift_name, timefrom=time_from, timeto=time_to).exclude(id=shift_id)
                if not existing_shift.exists():
                    shift = get_object_or_404(Shift, id=shift_id)
                    shift.name = shift_name
                    shift.timefrom = time_from
                    shift.timeto = time_to
                    shift.save()
            except Shift.DoesNotExist:
                pass
            except Exception as e:
                pass

        return redirect('shift')
    
def delete_shift(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            shift_id = data.get('id')
            
            shift = get_object_or_404(Shift, id=shift_id)
            shift.delete()
            
            return JsonResponse({'success': True})
        
        except Shift.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Shift not found!'})
        
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

def doctor_shift(request):
    query = request.GET.get('search', '')
    sort_field = request.GET.get('sort_field', 'id')
    sort_order = request.GET.get('sort', 'asc')


    doctors = Staff.objects.annotate(lower_role=Lower('role')).filter(lower_role="doctor")

    for doctor in doctors:
        full_name = f"{doctor.first_name} {doctor.last_name}".strip()
        DoctorShift.objects.get_or_create(name=full_name)
    
    doctor_shifts = DoctorShift.objects.all()
    if query:
        doctor_shifts = doctor_shifts.filter(Q(name__icontains=query))

    if sort_order == 'asc':
        doctor_shifts = doctor_shifts.order_by(sort_field)
    elif sort_order == 'desc':
        doctor_shifts = doctor_shifts.order_by(f"-{sort_field}")

    paginator = Paginator(doctor_shifts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    all_shifts = Shift.objects.all()

    role_name = request.session.get('role', '')
    role_templates = {
        'Doctor': 'dashboard_doctor.html',
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Accountant': 'dashboard_accountant.html',
    }
    template_name = role_templates.get(role_name, 'dashboard_admin.html')

    print(f"Using base template: {template_name}")

    assigned_shifts = {
        doctor_shift.id: set(doctor_shift.details.values_list("shift_id", flat=True))
        for doctor_shift in doctor_shifts
    }

    return render(request, "doctor_shift.html", {
        'template_name':template_name,
        'doctor_shifts': page_obj,
        'page_obj': page_obj,
        'all_shifts': all_shifts,
        'sort_order': sort_order,
        'sort_field': sort_field,
        'query': query,
        "assigned_shifts": assigned_shifts,
    })

@csrf_exempt
def update_shift_assignment(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            doctor_id = data.get('doctor_id')
            shift_id = data.get('shift_id')
            is_checked = data.get('is_checked')

            doctor_shift = DoctorShift.objects.get(id=doctor_id)
            shift = Shift.objects.get(id=shift_id)

            if is_checked:
                DoctorShiftDetails.objects.get_or_create(doctor_shift=doctor_shift, shift=shift)
            else:
                DoctorShiftDetails.objects.filter(doctor_shift=doctor_shift, shift=shift).delete()

            return JsonResponse({'success': True, 'message': 'Shift assignment updated successfully.'})
        except (DoctorShift.DoesNotExist, Shift.DoesNotExist):
            return JsonResponse({'success': False, 'message': 'Doctor or Shift not found.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})

    return JsonResponse({'success': False, 'message': 'Invalid request method.'})

def slots(request):
    default_doctors = list(DoctorShift.objects.values("id", "name"))

    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    charge_type_obj = ChargeType.objects.filter(appointment=True).first()
    charge_category_queryset = ChargeCategory.objects.filter(charge_type=charge_type_obj) if charge_type_obj else []
    charge_queryset = Charges.objects.filter(charge_category__in=charge_category_queryset) if charge_category_queryset else []

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")

    return render(request, "slots.html", {
        'template_name': template_name,
        'default_doctors': default_doctors,
        'weekdays': weekdays,
    })

def get_shifts(request):
    doctor_name = request.GET.get('doctor_name')
    if doctor_name:
        try:
            doctor_shift = DoctorShift.objects.get(name=doctor_name)
            shifts = Shift.objects.filter(details__doctor_shift=doctor_shift)

            shift_data = []
            for shift in shifts:
                shift_data.append({
                    'id': shift.id,
                    'name': shift.name,
                    'timefrom': shift.timefrom.strftime('%H:%M'),
                    'timeto': shift.timeto.strftime('%H:%M')
                })

            return JsonResponse({'shifts': shift_data}, status=200)
        except DoctorShift.DoesNotExist:
            return JsonResponse({'shifts': []}, status=404)
    
    return JsonResponse({'shifts': []}, status=400)

def get_charge_categories1(request):
    categories = ChargeCategory.objects.filter(charge_type__appointment=True).values('id', 'name')
    return JsonResponse(list(categories), safe=False)

def get_charge_amount(request):
    charge_id = request.GET.get('charge_id')
    charge = Charges.objects.filter(id=charge_id).values('standard_charge', 'tax_percentage').first()
    
    if charge:
        standard_charge = Decimal(charge['standard_charge']) if charge['standard_charge'] else Decimal(0)
        tax_percentage = Decimal(charge['tax_percentage']) if charge['tax_percentage'] else Decimal(0)
        total_amount = standard_charge + (standard_charge * tax_percentage / 100)

        total_amount = total_amount.quantize(Decimal('0.01'), rounding=ROUND_DOWN)
        
        return JsonResponse({'standard_charge': standard_charge, 'total_amount': total_amount})
    
    return JsonResponse({'error': 'Charge not found'}, status=404)

def get_slots(request):
    doctor_shift_id = request.GET.get('doctor_shift_id')

    if doctor_shift_id:
        slots = Slot.objects.filter(doctor_shift_id=doctor_shift_id).order_by("weekday")

        if slots.exists():
            slots_data = [
                {
                    "id": slot.id,
                    "weekday": slot.get_weekday_display(),
                    "time_from": slot.time_from.strftime("%H:%M"),
                    "time_to": slot.time_to.strftime("%H:%M")
                }
                for slot in slots
            ]
        else:
            shift = DoctorShift.objects.filter(id=doctor_shift_id).first()
            if shift:
                shift_default = {
                    "time_from": "09:00",
                    "time_to": "17:00",
                }
            else:
                shift_default = None

            return JsonResponse({"slots": [], "shift_default": shift_default}, status=200)

        return JsonResponse({"slots": slots_data}, status=200)

    return JsonResponse({"error": "Invalid doctor shift ID"}, status=400)

@csrf_exempt
def save_slots(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            doctor_name = data.get("doctor_name")
            shift_id = data.get("shift_id")
            slots = data.get("slots", [])

            print("Received Data:", data)

            doctor_shift = DoctorShift.objects.get(name=doctor_name)
            shift = Shift.objects.get(id=shift_id)

            if not DoctorShiftDetails.objects.filter(doctor_shift=doctor_shift, shift=shift).exists():
                return JsonResponse({"success": False, "message": f"Shift {shift_id} is not assigned to DoctorShift {doctor_shift.id}"})

            for slot in slots:
                Slot.objects.create(
                    doctor_shift=doctor_shift,
                    shift=shift,
                    weekday=slot["weekday"],
                    time_from=slot["time_from"],
                    time_to=slot["time_to"]
                )

            return JsonResponse({"success": True, "message": "Slots saved successfully!"})

        except (DoctorShift.DoesNotExist, Shift.DoesNotExist):
            return JsonResponse({"success": False, "message": "DoctorShift or Shift not found."})
        except Exception as e:
            return JsonResponse({"success": False, "message": str(e)})

    return JsonResponse({"success": False, "message": "Invalid request method."})

def get_existing_slots(request):
    doctor_name = request.GET.get("doctor_name")
    shift_id = request.GET.get("shift_id")

    if not doctor_name or not shift_id:
        return JsonResponse({"error": "Invalid request parameters"}, status=400)

    try:
        doctor_shift = DoctorShift.objects.filter(name=doctor_name).first()

        if not doctor_shift:
            return JsonResponse({"slots": [], "message": "No doctor shift found"}, status=404)
        
        shift_details = DoctorShiftDetails.objects.filter(doctor_shift=doctor_shift, shift_id=shift_id).first()

        shift = get_object_or_404(Shift, id=shift_id)
        shift_time_from = shift.timefrom.strftime("%H:%M")
        shift_time_to = shift.timeto.strftime("%H:%M")

        if not shift_details:
            return JsonResponse({"slots": [], "message": "No shift details found for this doctor"}, status=404)
        
        slots = Slot.objects.filter(doctor_shift=doctor_shift, shift_id=shift_id).values(
            "id", "weekday", "time_from", "time_to"
        )

        return JsonResponse({"slots": list(slots), "shift_time_from": shift_time_from, "shift_time_to": shift_time_to,})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
    
@csrf_exempt
def delete_slot(request, slot_id):
    if request.method == "DELETE":
        try:
            slot = Slot.objects.get(id=slot_id)
            slot.delete()
            return JsonResponse({"success": True, "message": "Slot deleted successfully."})
        except Slot.DoesNotExist:
            return JsonResponse({"success": False, "message": "Slot not found."}, status=404)
    return JsonResponse({"success": False, "message": "Invalid request method."}, status=400)

@csrf_exempt
def update_slot(request, slot_id):
    if request.method == "PUT":
        try:
            data = json.loads(request.body)
            time_from = data.get("time_from")
            time_to = data.get("time_to")

            if not time_from or not time_to:
                return JsonResponse({"success": False, "message": "Both time_from and time_to are required."})

            try:
                slot = Slot.objects.get(id=slot_id)
                slot.time_from = time_from
                slot.time_to = time_to
                slot.save()

                return JsonResponse({"success": True, "message": "Slot updated successfully!"})
            except Slot.DoesNotExist:
                return JsonResponse({"success": False, "message": f"Slot with ID {slot_id} not found."})

        except Exception as e:
            return JsonResponse({"success": False, "message": str(e)})

    return JsonResponse({"success": False, "message": "Invalid request method."})
    
@csrf_exempt
def add_slot(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            doctor_shift_id = data.get("doctor_shift_id")
            slots = data.get("slots")

            if not doctor_shift_id or not slots:
                return JsonResponse({"error": "Missing required fields"}, status=400)

            doctor_shift = DoctorShift.objects.get(id=doctor_shift_id)

            for slot in slots:
                weekday = slot.get("weekday")
                time_from = slot.get("time_from")
                time_to = slot.get("time_to")

                if not (weekday and time_from and time_to):
                    return JsonResponse({"error": "Missing required fields in slot data"}, status=400)

                Slot.objects.create(
                    doctor_shift=doctor_shift,
                    weekday=weekday,
                    time_from=time_from,
                    time_to=time_to,
                )

            return JsonResponse({"message": "Slots added successfully"}, status=201)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
def edit_slot(request, slot_id):
    if request.method == "PUT":
        data = json.loads(request.body)
        try:
            slot = Slot.objects.get(id=slot_id)
            slot.time_from = data.get("time_from", slot.time_from)
            slot.time_to = data.get("time_to", slot.time_to)
            slot.save()
            return JsonResponse({"message": "Slot updated successfully"})
        except Slot.DoesNotExist:
            return JsonResponse({"error": "Slot not found"}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
        
def get_finding(request, finding_id):
    try:
        finding = Finding.objects.get(id=finding_id)
        response_data = {
            'success': True,
            'finding': {
                'id': finding.id,
                'name': finding.name,
                'category': {'id': finding.category.id, 'name': finding.category.name},
                'description': finding.description,
            }
        }
    except Finding.DoesNotExist:
        response_data = {'success': False, 'message': 'Finding not found'}

    return JsonResponse(response_data)

def get_priorities(request):
    priorities = list(AppointmentPriority.objects.values_list('priority', flat=True))
    return JsonResponse(priorities, safe=False)

# Radiology Test details part

def radiology_testdetails_radiology(request):
    query = request.GET.get('query', '')
    charges=Charges.objects.all()
    charge_type=ChargeType.objects.filter(radiology=True)
    print(charge_type)
    charge_categories = ChargeCategory.objects.filter(charge_type__id__in=charge_type)
    categoryname=RadiologyCategory.objects.all()
    testparameter=RadiologyParameterList.objects.all()
    # radiologytestpara=RadiologyTestParameters.objects.all().order_by('-id')
    radiologytest=RadiologyTest.objects.all().prefetch_related('radiologytest').order_by('-id')

     # Get the selected records per page from request (default to 10)
    records_per_page = request.GET.get('records_per_page', 5)
    
    # Handle "All" case
    if records_per_page == "all":
        records_per_page = RadiologyTest.objects.count()
    else:
        records_per_page = int(records_per_page)

    if query:
        radiologytest = radiologytest.filter(
            Q(test_name__icontains=query) | 
            Q(test_type__icontains=query) | 
            Q(category_name__icontains=query) | 
            Q(sub_category__icontains=query)
        )

    # Paginate the results
    paginator = Paginator(radiologytest, records_per_page)  # Show 10 items per page
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Radiologist':
        template_name = 'dashboard_radiologist.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Nurse':
        template_name = 'dashboard_nurse.html'
    elif role_name == 'Head Nurse':
        template_name = 'dashboard_headnurse.html'
    else:
        template_name = 'index.html'

    return render(request,
                  'radiology_testdetails_radiology.html',
                  {'charges':charges,'chargecategories':charge_categories,'categoryname':categoryname,'testparameter':testparameter,
                   'radiologytest':page_obj,'query': query,'page_object':page_obj,'records_per_page': records_per_page,
                   'template_name':template_name})

def get_charge_names(request):
    category_id = request.GET.get('categoryId')
    print(category_id)
    charge_names = Charges.objects.filter(charge_category=category_id).values('id', 'charge_name','tax_percentage','standard_charge')
    return JsonResponse(list(charge_names), safe=False)

def get_test_parameters(request):
    test_id = request.GET.get('Id')
    print(test_id)
    test_names = RadiologyParameterList.objects.filter(id=test_id).values('reference_range','unit__unit')
    return JsonResponse(list(test_names), safe=False)

def add_radiology_test(request):
    if request.method=='POST':
        tname=request.POST.get('tname')
        sname=request.POST.get('sname')
        ttype=request.POST.get('ttype')
        cname=request.POST.get('cname')
        scategory=request.POST.get('subcategory')
        method=request.POST.get('method')
        rdays=request.POST.get('days')
        categoryid=request.POST.get('ccategory')
        category=ChargeCategory.objects.get(id=categoryid).name
        chargenameid=request.POST.get('chargename')
        chargename=Charges.objects.get(id=chargenameid).charge_name
        tax=request.POST.get('tax')
        standardcharge=request.POST.get('scharge')
        amount=request.POST.get('amt')

         # Check if radiology test with the same details already exists
        if RadiologyTest.objects.filter(
            test_name=tname, short_name=sname, test_type=ttype, category_name=cname,
            sub_category=scategory, method=method, report_days=rdays, charge_category=category,
            charge_name=chargename, tax=tax, standard_charge=standardcharge, amount=amount
        ).exists():
            messages.error(request, "A radiology test with these details already exists!")
            return redirect('radiology_testdetails_radiology')

        rtest=RadiologyTest(test_name=tname,short_name=sname,test_type=ttype,category_name=cname,sub_category=scategory,
                      method=method,report_days=rdays,charge_category=category,charge_name=chargename,tax=tax,standard_charge=standardcharge,amount=amount)
        
        rtest.save()

        test_parameter_ids = request.POST.getlist('testpara[]')
        ranges = request.POST.getlist('range[]')
        units = request.POST.getlist('unit[]')

        for i in range(len(test_parameter_ids)):
            test_parameter = RadiologyParameterList.objects.get(id=test_parameter_ids[i])

             # Check if the parameter already exists for this test
            if RadiologyTestParameters.objects.filter(
                test_parameter_name=test_parameter.parameter,
                reference_range=ranges[i],
                report_value=units[i],
                radiology_test=rtest
            ).exists():
                messages.warning(request, f"Test parameter '{test_parameter.parameter}' with same details already exists!")
                continue
            rtestpara = RadiologyTestParameters(
                test_parameter_name=test_parameter.parameter,
                reference_range=ranges[i],
                report_value=units[i],
                radiology_test=rtest
            )
            rtestpara.save()
        return redirect('radiology_testdetails_radiology')
    return render(request,'radiology_testdetails_radiology.html')

def edit_test_details(request, id):
    # Fetch the radiology test instance based on the ID provided
    radiology_test = get_object_or_404(RadiologyTest, id=id)
    
    if request.method == "POST":
        # Update radiology test fields
        radiology_test.test_name = request.POST.get("tname", radiology_test.test_name)
        radiology_test.short_name = request.POST.get("sname", radiology_test.short_name)
        radiology_test.test_type = request.POST.get("ttype", radiology_test.test_type)
        radiology_test.category_name = request.POST.get("cname", radiology_test.category_name)
        radiology_test.sub_category = request.POST.get("subcategory", radiology_test.sub_category)
        radiology_test.method = request.POST.get("method", radiology_test.method)
        radiology_test.report_days = request.POST.get("days", radiology_test.report_days)
        
        # Charge category and charge name updates
        charge_category_id = request.POST.get("ccategory", radiology_test.charge_category)
        if charge_category_id:
            radiology_test.charge_category = get_object_or_404(ChargeCategory, id=charge_category_id).name
        
        charge_nameid = request.POST.get("chargename", radiology_test.charge_name)
        radiology_test.charge_name = Charges.objects.get(id=charge_nameid).charge_name
        radiology_test.tax = request.POST.get("tax", radiology_test.tax)
        radiology_test.standard_charge = request.POST.get("scharge", radiology_test.standard_charge)
        radiology_test.amount = request.POST.get("amt", radiology_test.amount)

        # ✅ Check for duplicate test name
        # if RadiologyTest.objects.filter(test_name=radiology_test.test_name).exclude(id=id).exists():
        #     messages.error(request, "A test with this name already exists!")
        #     return redirect('radiology_testdetails_radiology')

        # Save the updated radiology test
        radiology_test.save()

        # Updating multiple test parameters
        test_parameter_ids = request.POST.getlist('testpara[]')
        ranges = request.POST.getlist('range[]')
        units = request.POST.getlist('unit[]')

        # Remove old test parameters
        RadiologyTestParameters.objects.filter(radiology_test=radiology_test).delete()

        for test_parameter_id, reference_range, unit in zip(test_parameter_ids, ranges, units):
            test_parameter = get_object_or_404(RadiologyParameterList, id=test_parameter_id)

            RadiologyTestParameters.objects.create(
                radiology_test=radiology_test,
                test_parameter_name=test_parameter.parameter,
                reference_range=reference_range,
                report_value=unit
            )
        
        # Redirect to the radiology test details page after the update
        return redirect("radiology_testdetails_radiology")
    return render(request,'radiology_testdetails_radiology.html')

def delete_test_details(request,id):
    testid=RadiologyTestParameters.objects.filter(radiology_test=id)
    radiologyid=RadiologyTest.objects.get(id=id)
    testid.delete()
    radiologyid.delete()
    return redirect('radiology_testdetails_radiology')

def role_required(allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        def wrapped_view(request, *args, **kwargs):
            role_name = request.session.get('role', '')
            if role_name not in allowed_roles:
                raise PermissionDenied
            return view_func(request, *args, **kwargs)
        return wrapped_view
    return decorator

def get_role_template(role_name):
    template_mapping = {
       'Doctor': 'dashboard_doctor.html',
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Admin': 'dashboard_admin.html',
        'Radiologist': 'dashboard_radiologist.html',
        'Billing': 'dashboard_billing.html'
    }
    return template_mapping.get(role_name, 'index.html')


@role_required(['Doctor', 'Manager', 'Super Admin', 'Admin','Billing', 'Radiologist'])
def radiology_category(request):
    role_name = request.session.get('role', '')
    template_name = get_role_template(role_name)
    
    if request.method == "POST":
        category_name = request.POST.get("category_name")
        if category_name:
            # Check if category already exists (case-insensitive)
            if RadiologyCategory.objects.filter(category_name__iexact=category_name).exists():
                return JsonResponse({
                    "success": False, 
                    "error": "This category name already exists."
                })
            RadiologyCategory.objects.create(category_name=category_name)
            return JsonResponse({"success": True})
        return JsonResponse({
            "success": False, 
            "error": "Category name is required."
        })
    
    # Get all categories for pagination
    categories = RadiologyCategory.objects.all().order_by('-id')
    return render(request, 'radiology_category.html', {
        "categories": categories,
        "template_name": template_name
    })

def edit_category(request, category_id):
    if request.method == "POST":
        category_name = request.POST.get("category_name")
        if category_name:
            # Check if category exists excluding the current category
            if RadiologyCategory.objects.filter(category_name__iexact=category_name).exclude(id=category_id).exists():
                return JsonResponse({
                    "success": False,
                    "error": "This category name already exists."
                })
            
            try:
                category = RadiologyCategory.objects.get(id=category_id)
                category.category_name = category_name
                category.save()
                return JsonResponse({"success": True})
            except RadiologyCategory.DoesNotExist:
                return JsonResponse({
                    "success": False,
                    "error": "Category not found."
                })
        
        return JsonResponse({
            "success": False,
            "error": "Category name is required."
        })

@csrf_exempt
def delete_category(request, category_id):
    if request.method == "POST":
        category = RadiologyCategory.objects.filter(id=category_id).first()
        
        if category:
            category.delete()
            return JsonResponse({"success": True})
        else:
            return JsonResponse({"success": False, "error": "Category not found"})
    return JsonResponse({"success": False, "error": "Invalid request method"})
    
def edit_radiology_unit(request, unit_id):
    if request.method == "PUT":
        try:
            unit = RadiologyUnit.objects.get(id=unit_id)
            data = json.loads(request.body)
            new_unit_name = data.get("unit", "").strip()

            if not new_unit_name:
                return JsonResponse({"success": False, "error": "Unit name is required."})

            # Check if the unit name already exists (excluding the current unit)
            if RadiologyUnit.objects.exclude(id=unit_id).filter(unit=new_unit_name).exists():
                return JsonResponse({"success": False, "error": "Unit name already exists."})

            unit.unit = new_unit_name
            unit.save()
            return JsonResponse({"success": True})

        except RadiologyUnit.DoesNotExist:
            return JsonResponse({"success": False, "error": "Unit not found."})

    return JsonResponse({"success": False, "error": "Invalid request method."})


@csrf_exempt
def delete_radiology_unit(request, unit_id):
    if request.method == "DELETE":
        try:
            unit = RadiologyUnit.objects.get(id=unit_id)
            unit.delete()
            return JsonResponse({"success": True})
        except RadiologyUnit.DoesNotExist:
            return JsonResponse({"success": False, "error": "Unit not found"})

    return JsonResponse({"success": False, "error": "Invalid request method"})


@role_required(['Doctor', 'Manager', 'Super Admin', 'Admin','Billing', 'Radiologist'])
def radiology_unit(request):
    role_name = request.session.get('role', '')
    template_name = get_role_template(role_name)

    if request.method == "POST":
        unit_name = request.POST.get("unit", "").strip()
        if not unit_name:
            return JsonResponse({"success": False, "error": "Unit name is required."})

        unit, created = RadiologyUnit.objects.get_or_create(unit=unit_name)
        
        if not created:
            return JsonResponse({"success": False, "error": "Unit already exists."})

        return JsonResponse({"success": True, "created": created, "unit_id": unit.id})

    # Fetch all units and paginate (10 per page)
    units_list = RadiologyUnit.objects.all().order_by('-id')
    paginator = Paginator(units_list, 10)

    page_number = request.GET.get('page', 1)

    try:
        page_number = int(page_number)
        if page_number < 1:
            raise EmptyPage  # Force redirection to page 1 if less than 1
        page_obj = paginator.get_page(page_number)
    except (PageNotAnInteger, ValueError, EmptyPage):
        page_obj = paginator.get_page(1)  # Default to first page

    return render(request, 'radiology_unit.html', {
        "page_obj": page_obj,
        "template_name": template_name
    })


@role_required(['Doctor', 'Manager', 'Super Admin', 'Admin','Billing', 'Radiologist'])
def radiology_parameter(request):
    role_name = request.session.get('role', '')
    template_name = get_role_template(role_name)

    if request.method == "POST":
        try:
            data = json.loads(request.body)
            parameter = data.get("parameter")
            from_value = data.get("from")
            to_value = data.get("to")
            unit_id = data.get("unit")
            description = data.get("description", "N/A")

            # Check if parameter already exists
            if RadiologyParameterList.objects.filter(parameter__iexact=parameter, unit__id=unit_id).exists():                return JsonResponse({
                    "success": False, 
                    "error": "Parameter already exists for this unit",
                    "field": "parameter"
                })

            if parameter and from_value and to_value and unit_id:
                try:
                    unit = RadiologyUnit.objects.get(id=unit_id)
                    reference_range = f"{from_value} - {to_value}"
                    
                    new_parameter = RadiologyParameterList.objects.create(
                        parameter=parameter,
                        reference_range=reference_range,
                        unit=unit,
                        description=description
                    )
                    return JsonResponse({
                        "success": True,
                        "id": new_parameter.id,
                        "parameter": new_parameter.parameter,
                        "reference_range": new_parameter.reference_range,
                        "unit": new_parameter.unit.unit, 
                        "description": new_parameter.description
                    })
                except RadiologyUnit.DoesNotExist:
                    return JsonResponse({"success": False, "error": "Invalid unit selected", "field": "unit"})
            return JsonResponse({"success": False, "error": "Missing required fields"})
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Invalid JSON data"})

    parameters = RadiologyParameterList.objects.all().order_by('-id') 
    units = RadiologyUnit.objects.all()
    
    return render(request, 'radiology_parameter.html', {
        "parameters": parameters, 
        "units": units,
        "template_name": template_name
    })


@csrf_exempt
def edit_parameter(request, parameter_id):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            param = RadiologyParameterList.objects.get(id=parameter_id)

            # Check if parameter already exists for this unit (excluding the current record)
            if RadiologyParameterList.objects.filter(
                parameter__iexact=data.get("parameter"),
                unit__id=data.get("unit")
            ).exclude(id=parameter_id).exists():
                return JsonResponse({
                    "success": False,
                    "error": "Parameter already exists for this unit",
                    "field": "parameter"
                })

            param.parameter = data.get("parameter", param.parameter)
            param.reference_range = f"{data.get('from_value')} - {data.get('to_value')}"
            param.unit_id = data.get("unit", param.unit_id)
            param.description = data.get("description", param.description)
            param.save()

            return JsonResponse({
                "success": True,
                "id": param.id,
                "parameter": param.parameter,
                "from_value": param.reference_range.split(" - ")[0],
                "to_value": param.reference_range.split(" - ")[1],
                "unit": param.unit.id,
                "description": param.description
            })
        except RadiologyParameterList.DoesNotExist:
            return JsonResponse({"success": False, "error": "Parameter not found"})
    
    return JsonResponse({"success": False, "error": "Invalid request"})
    
@csrf_exempt
def get_parameter(request, id):
    if request.method == "GET":
        try:
            parameter = RadiologyParameterList.objects.get(id=id)
            return JsonResponse({
                "success": True,
                "id": parameter.id,
                "parameter": parameter.parameter,
                "reference_range": parameter.reference_range,  
                "unit": parameter.unit.id,
                "description": parameter.description
            })
        except RadiologyParameterList.DoesNotExist:
            return JsonResponse({
                "success": False, 
                "error": f"Parameter with ID {id} not found"
            }, status=404)
        except Exception as e:
            return JsonResponse({
                "success": False, 
                "error": str(e)
            }, status=500)
            
    return JsonResponse({
        "success": False, 
        "error": "Invalid request method"
    }, status=405)
    
@csrf_exempt
def delete_parameter(request, parameter_id):
    if request.method == "DELETE":
        try:
            parameter = RadiologyParameterList.objects.get(id=parameter_id)
            parameter.delete()
            return JsonResponse({"success": True})
        except RadiologyParameterList.DoesNotExist:
            return JsonResponse({"success": False, "error": "Parameter not found"})
    
    return JsonResponse({"success": False, "error": "Invalid request"})


def check_duplicate_category(request):
    name = request.GET.get("name", "").strip()  # Fetch "name" from request

    if not name:  # Prevent errors if input is empty
        return JsonResponse({"exists": False})

    exists = PathologyCategory.objects.filter(name__iexact=name).exists()
    return JsonResponse({"exists": exists})

def check_unit_exists(request):
    unit_name = request.GET.get('name')
    unit_id = request.GET.get('id')

    # Check if a unit with the same name exists, excluding the current unit being edited
    exists = Unit.objects.filter(name__iexact=unit_name).exclude(id=unit_id).exists()

    return JsonResponse({'exists': exists})


import logging

logger = logging.getLogger(__name__)

def check_parameter_exists(request):
    param_name = request.GET.get("name", "").strip()
    logger.debug(f"Checking parameter: {param_name}")
    
    exists = Parameter.objects.filter(name__iexact=param_name).exists()
    return JsonResponse({"exists": exists})

def check_duplicate_parameter(request):
    name = request.GET.get("name", "").strip()  # Fetch "name" instead of "parameter_name"

    if not name:  # Prevent errors if input is empty
        return JsonResponse({"exists": False})

    exists = Parameter.objects.filter(name__iexact=name).exists()
    return JsonResponse({"exists": exists})

@csrf_exempt
def update_category(request, category_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        category_name = data.get('name')

          # Check if the new category name already exists (excluding the current category being edited)
        if Category.objects.filter(name=category_name).exclude(id=category_id).exists():
            return JsonResponse({'success': False, 'error': 'Category name already exists'})

        try:
            category = Category.objects.get(id=category_id)
            category.name = category_name
            category.save()

            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def income(request):
    income_heads = IncomeHead.objects.all()
    date = datetime.now().date().strftime('%d/%m/%Y')
    role_name = request.session.get('role', '')

    search_query = request.GET.get('search', '').lower()
    if search_query:
        Data = Income.objects.filter(IncomeHead__income_head__icontains=search_query)
    else:
        Data = Income.objects.all().order_by('-id')
    
    if role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    else:
        template_name = 'dashboard_accountant.html'

    context = {
        'income_heads': income_heads,
        'Date': date,
        'Data': Data,
        'template_name': template_name
    }
    return render(request, 'Income.html', context)

def add_income(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        invoice_number = request.POST.get('invoiceNumber')
        amount = request.POST.get('amount')
        document = request.FILES.get('file')
        description = request.POST.get('description')
        date = datetime.now().date().strftime('%Y-%m-%d')

        select = request.POST["incomeHead"]
        income_head = IncomeHead.objects.get(id=select)

        Data = Income(
            IncomeHead=income_head,
            Name=name,
            Invoice_Number=invoice_number,
            Date=date,
            Amount=amount,
            Document=document,
            Description=description
        )
        Data.save()
        return redirect('income')

def edit_add_income(request):
    if request.method == 'POST':
        income_id = request.POST.get('income_id')
        income = get_object_or_404(Income, id= income_id)
        
        income.IncomeHead_id = request.POST.get('incomeHead')
        income.Name = request.POST.get('name')
        income.Invoice_Number = request.POST.get('invoiceNumber')
        income.Date = request.POST.get('date')
        income.Amount = request.POST.get('amount')
        income.Description = request.POST.get('description')
        file = request.POST.get('file')

        if file:
            income.Document = request.POST.get('file')
        
        income.save()
        return redirect('income')

def removeIncome(request,id):
    Data=Income.objects.get(id=id)
    Data.delete()
    return redirect('income')
    
def pdf_income_report(request):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    
    # Get data
    income_data = Income.objects.all()
    
    # Create HTTP Response
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Income_List.pdf"'
    
    # Create document
    doc = SimpleDocTemplate(
        response,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )
    
    # Container for elements to be added to document
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        alignment=1  # Center align
    )
    normal_style = ParagraphStyle(
        'normal',
        fontName='Helvetica',
        fontSize=9,
        leading=12
    )
    
    # Add title
    title = Paragraph("Income List", title_style)
    elements.append(title)
    elements.append(Spacer(1, 5))
    
    # Create table data
    table_data = [["Income Head", "Name", "Invoice Number", "Date", "Amount", "Description"]]
    
    # Add income data to table
    for income in income_data:
        income_head_text = income.IncomeHead.income_head if income.IncomeHead else ''
        name_text = income.Name
        invoice_number_text = str(income.Invoice_Number)
        date_text = str(income.Date)
        amount_text = str(income.Amount)
        description_text = income.Description if income.Description else ''
        
        # Add row to table
        table_data.append([
            Paragraph(income_head_text, normal_style),
            Paragraph(name_text, normal_style),
            Paragraph(invoice_number_text, normal_style),
            Paragraph(date_text, normal_style),
            Paragraph(amount_text, normal_style),
            Paragraph(description_text, normal_style),
        ])
    
    # Set column widths
    col_widths = [80, 80, 80, 60, 60, 150]
    
    # Create the table
    table = Table(table_data, colWidths=col_widths, repeatRows=1)
    
    # Style the table
    table.setStyle(TableStyle([
        # Header row styling
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#337ab7")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
        # Table grid
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        
        # Data row styling
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ALIGN', (0, 1), (4, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
    ]))
    
    # Add the table to elements
    elements.append(table)
    
    # Build the document
    doc.build(elements)
    
    return response

def export_income(request):
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet.title = 'Income'
    headers = ['Income Head', 'Name', 'Invoice Number', 'Date', 'Amount', 'Description']
    sheet.append(headers)
    sheet.column_dimensions['A'].width = 40 
    sheet.column_dimensions['B'].width = 30  
    sheet.column_dimensions['C'].width = 20
    sheet.column_dimensions['D'].width = 20
    sheet.column_dimensions['E'].width = 15
    sheet.column_dimensions['F'].width = 50
    # sheet.column_dimensions['G'].width = 50
    data = Income.objects.all()
    for item in data:
        row = [
            item.IncomeHead.income_head if item.IncomeHead else '',
            item.Name,
            item.Invoice_Number,
            item.Date,
            item.Amount,
            # item.Document.url if item.Document else '',
            item.Description
        ]
        sheet.append(row)
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=Income_List.xlsx'
    wb.save(response)
    return response

def expense(request):
    Expense_heads = ExpenseHead.objects.all()
    date = datetime.now().date().strftime('%d/%m/%Y')
    search_query = request.GET.get('search', '')
    role_name = request.session.get('role', '')
    if search_query:
        Data = Expense.objects.filter(ExpenseHead__expense_head__icontains=search_query).order_by('-id')
    else:
        Data = Expense.objects.all().order_by('-id')

    if role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    else:
        template_name = 'dashboard_accountant.html'

    context = {
        'Expense_heads': Expense_heads,
        'Date': date,
        'Data': Data,
        'template_name': template_name
    }
    return render(request, 'Expense.html', context)

def add_Expense(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        invoice_number = request.POST.get('invoiceNumber')
        amount = request.POST.get('amount')
        document = request.FILES.get('file')
        description = request.POST.get('description')
        date = datetime.now().date().strftime('%Y-%m-%d')

        select = request.POST["ExpenseHead"]
        Expense_head = ExpenseHead.objects.get(id=select)

        Data = Expense(
            ExpenseHead=Expense_head,
            Name=name,
            Invoice_Number=invoice_number,
            Date=date,
            Amount=amount,
            Document=document,
            Description=description
        )
        Data.save()
        return redirect('expense')

def edit_add_expense(request):
    if request.method == 'POST':
        expense_id = request.POST.get('expense_id')
        expense = get_object_or_404(Expense, id= expense_id)
        
        expense.ExpenseHead_id = request.POST.get('expenseHead')
        expense.Name = request.POST.get('name')
        expense.Invoice_Number = request.POST.get('invoiceNumber')
        expense.Date = request.POST.get('date')
        expense.Amount = request.POST.get('amount')
        expense.Description = request.POST.get('description')
        file = request.POST.get('file')

        if file:
            expense.Document = request.POST.get('file')
        
        expense.save()
        return redirect('expense')

def removeExpense(request,id):
    Data=Expense.objects.get(id=id)
    Data.delete()
    return redirect('expense')
    
def pdf_expense_report(request):
    expense_data = Expense.objects.all()
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Expense List.pdf"'
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    p.setFont("Helvetica-Bold", 16)
    heading = "Expense List"
    heading_width = p.stringWidth(heading, "Helvetica-Bold", 16)
    
    # Further reduce vertical space between heading and table
    p.drawString((width - heading_width) / 2, height - 90, heading)  # Changed from height - 80 to height - 90

    table_data = [
        ["Expense Head", "Name", "Invoice Number", "Date", "Amount", "Description"]
    ]
    style = ParagraphStyle('normal', fontName='Helvetica', fontSize=9, leading=12)
    
    for expense in expense_data:
        expense_head_text = expense.ExpenseHead.expense_head if expense.ExpenseHead else ''
        name_text = expense.Name
        invoice_number_text = str(expense.Invoice_Number)
        date_text = expense.Date
        amount_text = str(expense.Amount)
        description_text = expense.Description if expense.Description else ''
        
        expense_head_paragraph = Paragraph(expense_head_text, style)
        name_paragraph = Paragraph(name_text, style)
        invoice_number_paragraph = Paragraph(invoice_number_text, style)
        date_paragraph = Paragraph(date_text, style)
        amount_paragraph = Paragraph(amount_text, style)
        description_paragraph = Paragraph(description_text, style)
        
        table_data.append([
            expense_head_paragraph,
            name_paragraph,
            invoice_number_paragraph,
            date_paragraph,
            amount_paragraph,
            description_paragraph
        ])

    col_widths = [80,80,80,60,60,150]
    table = Table(table_data, colWidths=col_widths)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#337ab7")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ALIGN', (5, 1), (-1, -1), 'LEFT'),
        ('TEXTCOLOR', (5, 1), (-1, -1), colors.black),
    ]))

    x_position = 50
    # Adjusted y_position to start even closer to the heading
    y_position = height - 110  # Changed from height - 120

    table.wrapOn(p, width, height)
    table_height = table.wrap(width, y_position)[1]
    
    if table_height < y_position:
        table.drawOn(p, x_position, y_position - table_height)
    else:
        table_split = table.split(width, y_position - 50)
        for split_table in table_split:
            split_table.wrapOn(p, width, height)
            split_table.drawOn(p, x_position, y_position - table_height)
            p.showPage()
            y_position = height - 100

    p.save()
    return response

def export_export(request):
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet.title = 'Expense'
    headers = ['Expense Head','Name','Invoice Number','Date','Amount','Description']
    sheet.append(headers)
    sheet.column_dimensions['A'].width = 40 
    sheet.column_dimensions['B'].width = 30  
    sheet.column_dimensions['C'].width = 20
    sheet.column_dimensions['D'].width = 20
    sheet.column_dimensions['E'].width = 15
    sheet.column_dimensions['F'].width = 50
    data = Expense.objects.all()
    for item in data:
        row = [
            item.ExpenseHead.expense_head if item.ExpenseHead else '',
            item.Name,
            item.Invoice_Number,
            item.Date,
            item.Amount,
            # item.Document.url if item.Document else '',
            item.Description
        ]
        sheet.append(row)
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=Expense_List.xlsx'
    wb.save(response)
    return response

def get_category(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
        return JsonResponse({'id': category.id, 'name': category.name})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)

def check_code(request):
    if request.method == "POST":
        code = request.POST.get("code", "").strip()
        exists = Tpa.objects.filter(code=code).exists()
        return JsonResponse({"exists": exists})
    return JsonResponse({"error": "Invalid request"}, status=400)
    
def check_edit_code(request):
    if request.method == "POST":
        code = request.POST.get("code", "").strip()
        exists = Tpa.objects.filter(code=code).exists()
        return JsonResponse({"exists": exists})
    return JsonResponse({"error": "Invalid request"}, status=400)

@csrf_exempt
def get_staff(request):
    if request.method == 'GET':
        staff_list = Staff.objects.all()
        staff_data = [{'id': staff.id, 'first_name': staff.first_name, 'last_name': staff.last_name} for staff in staff_list]
        return JsonResponse({'staff': staff_data})

@csrf_exempt
def get_opd_patients(request):
    if request.method == 'GET':
        opd_patients = Opd.objects.select_related('patient').all()  
        patient_data = [{'id': opd.patient.id, 'name': opd.patient.name} for opd in opd_patients]
        return JsonResponse({'patients': patient_data})

@csrf_exempt
def get_ipd_patients(request):
    if request.method == 'GET':
        ipd_patients = IPD.objects.select_related('patient').all()  
        patient_data = [{'id': ipd.patient.id, 'name': ipd.patient.name} for ipd in ipd_patients]
        return JsonResponse({'patients': patient_data})


#-------Pharmacy---------------
# ------Medicine Category------
def pharmacy_category(request):

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    elif user_role == 'Billing':
        base_template = 'dashboard_billing.html'
    elif user_role == 'Doctor':
        base_template = 'dashboard_doctor.html'
    else:
        return redirect('loginpage')


    if request.method=='POST':
        category_names= request.POST.getlist('category_name[]') 
        

        for name in category_names:
            MedicineCategory.objects.create(medicine_category=name.strip())
        return redirect('pharmacy_category')
    
    srch=request.GET.get('search','')
    if srch:
        cat=MedicineCategory.objects.filter(medicine_category__icontains=srch )
    else:    
        cat=MedicineCategory.objects.all().order_by('-id')
    
    sort_column=request.GET.get('sort','')
    sort_order=request.GET.get('order','')

    if sort_column=='medicine_category':
        if sort_order=='desc':
            cat=cat.order_by('-medicine_category')
        else:
            cat=cat.order_by('medicine_category')

    paginator = Paginator(cat, 6)  
    page_number = request.GET.get('page') 
    page_obj = paginator.get_page(page_number)

    return render(request,'pharmacy_category.html',{'cat':cat ,'base_template': base_template, 'page_obj': page_obj, 'records': paginator.count, 'srch':srch, 'sort_column':sort_column,'sort_order':sort_order })

def check_category_exists(request):
    if request.method == "GET":
        category_name = request.GET.get("category_name", "").strip()
        exists = MedicineCategory.objects.filter(medicine_category__iexact=category_name).exists()
        return JsonResponse({"exists": exists})


def check_supplier_exists(request):
    field_name = request.GET.get('field_name')
    field_value = request.GET.get('field_value').strip()
    
    # Mapping field names to model fields
    field_map = {
        'supplier_contact': 'supplier_contact',
        'licence': 'drug_license_number'
    }
    
    if field_name in field_map:
        model_field = field_map[field_name]
        exists = MedicineSupplier.objects.filter(**{model_field: field_value}).exists()
        return JsonResponse({"exists": exists, "field": field_name})
    else:
        return JsonResponse({"error": "Invalid field name", "field": field_name}, status=400)

def check_dosage_exists(request):
    category_id = request.GET.get("category")
    dosage = request.GET.get("dosage", "").strip()
    unit_id = request.GET.get("unit")

    if not category_id or not dosage or not unit_id:
        return JsonResponse({"exists": False})  # Prevent validation issues

    exists = MedicineDosage.objects.filter(
        medicine_category_id=category_id, dose__iexact=dosage, unit_id=unit_id
    ).exists()

    return JsonResponse({"exists": exists})

def check_interval_exists(request):
    if request.method=="GET":
        interval=request.GET.get("interval","").strip()
        exists=DosageInterval.objects.filter(interval__iexact=interval).exists()
        return JsonResponse({"exists":exists})

# ------Does Duration------

def check_duration_exists(request):
    if request.method=="GET":
        durtion=request.GET.get("duration","").strip()
        exists=DosageDuration.objects.filter(duration__iexact=durtion).exists()
        return JsonResponse({"exists":exists})
    

def check_company_exists(request):
    if request.method=="GET":
        comp_name=request.GET.get("company_name","").strip()
        exists=CompanyName.objects.filter(company_name__iexact=comp_name).exists()
        return JsonResponse({"exists":exists})


def check_group_exists(request):
    if request.method=="GET":
        grp_name=request.GET.get("medicine_group","").strip()
        exists=MedicineGroup.objects.filter(medicine_group__iexact=grp_name).exists()
        return JsonResponse({"exists":exists})


#DUTY ROSTER SECTION

# def duty_roster(request):
#     # Fetch all roster entries
#     rosters = Roster.objects.all()
#     assignrosters = AssignRoster.objects.all()
    
#     a = AssignRoster.objects.all()


#     # Create a dictionary to group AssignRoster by shift (or another key if relevant)
#     assign_dict = {}
#     for assign in assignrosters:
#         key = assign.shift  # Using shift since there's no direct link to Roster
#         if key not in assign_dict:
#             assign_dict[key] = []
#         assign_dict[key].append(assign)

#     return render(request, 'duty_roster/duty_roster.html', {
#         'rosters': rosters,
#         'assign_dict': assign_dict,
#         'a':a,
#     })

def duty_roster(request):
    assigned_list = AssignRoster.objects.select_related('staff').all()
    staff_list = Staff.objects.all()  # Ensure staff data is fetched

    # Get filter parameters from the request
    time_duration = request.GET.get('timeDuration', "")
    staff_id = request.GET.get('staff', "")

    today = timezone.now().date()

    # Initially show only today's records
    assigned_list = assigned_list.filter(roster__start_date=today)

    # Apply filtering only if any search parameter is used
    if time_duration or staff_id:
        assigned_list = AssignRoster.objects.select_related('staff').all()

        # Filter by staff
        if staff_id:
            assigned_list = assigned_list.filter(staff_id=staff_id)

        # Apply time duration filter
        if time_duration:
            if time_duration == "Today":
                assigned_list = assigned_list.filter(roster__start_date=today)
            elif time_duration == "This Week":
                start_of_week = today - timedelta(days=today.weekday())
                assigned_list = assigned_list.filter(roster__start_date__gte=start_of_week)
            elif time_duration == "Last Week":
                start_of_last_week = today - timedelta(days=today.weekday() + 7)
                end_of_last_week = start_of_last_week + timedelta(days=6)
                assigned_list = assigned_list.filter(roster__start_date__range=[start_of_last_week, end_of_last_week])
            elif time_duration == "This Month":
                assigned_list = assigned_list.filter(roster__start_date__year=today.year, roster__start_date__month=today.month)
            elif time_duration == "Last Month":
                last_month = today - relativedelta(months=1)
                assigned_list = assigned_list.filter(roster__start_date__year=last_month.year, roster__start_date__month=last_month.month)
            elif time_duration == "Last 3 Months":
                assigned_list = assigned_list.filter(roster__start_date__gte=today - relativedelta(months=3))
            elif time_duration == "Last 6 Months":
                assigned_list = assigned_list.filter(roster__start_date__gte=today - relativedelta(months=6))
            elif time_duration == "Last 12 Months":
                assigned_list = assigned_list.filter(roster__start_date__gte=today - relativedelta(months=12))
            elif time_duration == "This Year":
                assigned_list = assigned_list.filter(roster__start_date__year=today.year)
            elif time_duration == "Last Year":
                assigned_list = assigned_list.filter(roster__start_date__year=today.year - 1)

    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")

    return render(request, 'duty_roster/duty_roster.html', {
        'staff_list': staff_list,
        'assigned_list': assigned_list,
        'template_name': template_name
    })

def generate_assign_roster_pdf(request):
    rosters = Roster.objects.all()
    assigned_rosters = AssignRoster.objects.all()
    
    
    # Dictionary to group assigned rosters by shift ID (instead of shift_name)
    assign_dict = {}
    for assigned in assigned_rosters:
        shift_id = assigned.shift.id  # Use shift ID to match correctly
        if shift_id not in assign_dict:
            assign_dict[shift_id] = []  # Initialize if not exists
        assign_dict[shift_id].append(assigned)  # Append assigned staff

    # Calculate shift hours dynamically
    for roster in rosters:
        if hasattr(roster.shift_name, 'timeto') and hasattr(roster.shift_name, 'timefrom'):
            shift_duration = (
                datetime.combine(date.today(), roster.shift_name.timeto) - 
                datetime.combine(date.today(), roster.shift_name.timefrom)
            )
            roster.shift_hrs = shift_duration.total_seconds() / 3600  # Convert to hours

    # Render template with context
    context = {
        "rosters": rosters,
        "assign_dict": assign_dict,  # Ensure correct mapping
        'assigned_rosters': assigned_rosters,
    }
    template_html = render_to_string("duty_roster/duty_roster_pdf.html", context)

    # Create PDF response
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="roster.pdf"'
    
    pdf = pisa.CreatePDF(io.BytesIO(template_html.encode("UTF-8")), dest=response)
    if pdf.err:
        return HttpResponse("Error generating PDF", content_type="text/plain")

    return response

def shift_list(request):
    # Get sorting parameters from request
    sort_field = request.GET.get('sort', '-id')  # Default to '-id' if not provided
    order = request.GET.get('order', 'desc')  # Default to 'desc' if not provided

    # Fetch and sort data
    shift_data = Shift_Roster.objects.all().order_by(sort_field)

    # Pagination setup (10 items per page)
    paginator = Paginator(shift_data, 10)
    page_number = request.GET.get('page', 1)  # Default to first page if not provided
    page_obj = paginator.get_page(page_number)

    # Determine template based on role
    role_name = request.session.get('role', '')
    template_map = {
        'Doctor': 'dashboard_doctor.html',
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Accountant': 'dashboard_accountant.html',
    }
    template_name = template_map.get(role_name, 'dashboard_admin.html')

    return render(request, 'duty_roster/shift_list.html', {
        'page_obj': page_obj,
        'template_name': template_name,
        'sort_field': sort_field,
        'order': order
    })


def shift_edit(request):
    if request.method == 'POST':
        shift_id = request.POST.get('id')
        shift_name = request.POST.get('name', '').strip()
        time_from_str = request.POST.get('timefrom', '').strip()
        time_to_str = request.POST.get('timeto', '').strip()

        if not shift_name:
            return JsonResponse({'status': 'error', 'message': 'Shift name is required!'})

        if not time_from_str:
            return JsonResponse({'status': 'error', 'message': 'Start time is required!'})

        if not time_to_str:
            return JsonResponse({'status': 'error', 'message': 'End time is required!'})

        try:
            # Convert string times to datetime.time
            time_from = datetime.strptime(time_from_str, "%H:%M").time()
            time_to = datetime.strptime(time_to_str, "%H:%M").time()

            existing_shift = Shift_Roster.objects.filter(name=shift_name).exclude(id=shift_id)
            if existing_shift.exists():
                return JsonResponse({'status': 'error', 'message': 'A shift with this name already exists!'})

            shift = get_object_or_404(Shift_Roster, id=shift_id)
            shift.name = shift_name
            shift.timefrom = time_from
            shift.timeto = time_to
            shift.save()

            return JsonResponse({'status': 'success', 'message': f'Shift "{shift_name}" updated successfully!'})
        except ValueError:
            return JsonResponse({'status': 'error', 'message': 'Invalid time format!'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': f'An error occurred: {str(e)}'})

    return JsonResponse({'status': 'error', 'message': 'Invalid request method!'})

@csrf_exempt  # Use this only if CSRF issues occur (for debugging)
def shift_delete(request):
    if request.method == "POST":
        import json
        data = json.loads(request.body)
        shift_id = data.get("id")

        if not shift_id:
            return JsonResponse({"success": False, "error": "Shift ID not provided"}, status=400)

        shift = get_object_or_404(Shift_Roster, id=shift_id)
        shift.delete()

        return JsonResponse({"success": True})

    return JsonResponse({"success": False, "error": "Invalid request"}, status=400)
    
def shift_fun(request):
    if request.method == 'POST':
        shift_name = request.POST.get('name', '').strip()
        time_from = request.POST.get('timefrom', '').strip()
        time_to = request.POST.get('timeto', '').strip()

        errors = []

        if not shift_name:
            errors.append('Shift name cannot be empty!')
        elif Shift_Roster.objects.filter(name=shift_name).exists():
            errors.append(f'A shift with the name "{shift_name}" already exists!')

        if not time_from:
            errors.append('Start time cannot be empty!')

        if not time_to:
            errors.append('End time cannot be empty!')

        if errors:
            return JsonResponse({'status': 'error', 'errors': errors})

        try:
            Shift_Roster.objects.create(name=shift_name, timefrom=time_from, timeto=time_to)
            return JsonResponse({'status': 'success', 'message': f'Shift "{shift_name}" added successfully!'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'errors': [f'An error occurred: {str(e)}']})

    return JsonResponse({'status': 'error', 'errors': ['Invalid request method!']})


def delete_shift_roster(request, id):
    shift = get_object_or_404(Shift, id=id)
    shift.delete()
    return redirect('shift_list')  # Redirect to shift list page


#export to excel
def export_shifts_excel(request):
    shifts = Shift.objects.all()

    # Create an Excel workbook and worksheet
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Shifts"

    # Headers
    headers = ["Shift Name", "Start Time", "End Time", "Shift Hours"]
    ws.append(headers)

    # Add data rows
    for shift in shifts:
        shift_hrs = (datetime.combine(date.today(), shift.timeto) - datetime.combine(date.today(), shift.timefrom)).seconds / 3600
        ws.append([shift.name, str(shift.timefrom), str(shift.timeto), f"{shift_hrs:.2f} hours"])

    # Create response
    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment; filename="shifts.xlsx"'
    
    wb.save(response)
    return response


def export_shifts_pdf(request):
    shifts = Shift.objects.all()

    # Calculate shift hours
    for shift in shifts:
        shift.shift_hrs = (datetime.combine(date.today(), shift.timeto) - datetime.combine(date.today(), shift.timefrom)).seconds / 3600

    context = {"shifts": shifts}
    template = render_to_string("duty_roster/shift_pdf_template.html", context)

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="shifts.pdf"'
    
    pdf = pisa.CreatePDF(io.BytesIO(template.encode("UTF-8")), dest=response)
    if pdf.err:
        return HttpResponse("Error generating PDF", content_type="text/plain")
    
    return response

def roster_list(request):
    """List all roster entries with sorting and pagination."""
    search_query = request.GET.get('search', '')  
    records_per_page = request.GET.get('records', '10')
    sort_field = request.GET.get('sort', '-id')  # Default sorting by shift start
    order = request.GET.get('order', 'asc')  

    if order == 'desc':
        sort_field = '-' + sort_field  # Prefix with '-' for descending order

    # Fetch all roster data
    rosters = Roster.objects.all()

    # Apply search filter
    if search_query:
        rosters = rosters.filter(shift__name__icontains=search_query)

    # Apply sorting
    rosters = rosters.order_by(sort_field)

    # Apply pagination
    paginator = Paginator(rosters, int(records_per_page))
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    role_name = request.session.get('role', '')
    
    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")

    return render(
        request, 
        "duty_roster/roster_list.html", 
        {
            "page_obj": page_obj,
            "shifts": Shift_Roster.objects.all(),
            "search_query": search_query,
            "records_per_page": records_per_page,
            "order": order,  # Pass order to template
            "sort_field": sort_field.lstrip('-'),  # Remove '-' if descending
            'template_name': template_name
        }
    )

from datetime import datetime
def add_roster(request):
    """Add a new roster entry."""
    if request.method == "POST":
        shift_id = request.POST.get("shiftname")
        start_date = request.POST.get("startdate")
        end_date = request.POST.get("enddate")

        errors = []

        # Validate Shift ID
        if not shift_id:
            errors.append("Shift ID is required!")

        # Fetch the Shift object
        try:
            shift = Shift_Roster.objects.get(id=shift_id)
        except Shift_Roster.DoesNotExist:
            errors.append("Invalid Shift ID")

        # Validate start_date and end_date
        if not start_date or not end_date:
            errors.append("Start and End dates are required!")
        else:
            try:
                start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
                end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
            except ValueError:
                errors.append("Invalid Date Format")

        # Validate date range
        if start_date > end_date:
            errors.append("Start date cannot be after end date")

        # Check if roster entry already exists
        if Roster.objects.filter(shift=shift, start_date=start_date, end_date=end_date).exists():
            errors.append("Roster already exists for this date range!")

        if errors:
            return JsonResponse({'status': 'error', 'errors': errors})

        # Calculate roster days
        roster_days = (end_date - start_date).days + 1  

        # Create Roster entry
        try:
            Roster.objects.create(
                shift=shift,
                start_date=start_date,
                end_date=end_date,
                roster_days=roster_days
            )
            return JsonResponse({'status': 'success', 'message': 'Roster added successfully!'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'errors': [f'An error occurred: {str(e)}']})

    return JsonResponse({'status': 'error', 'errors': ['Invalid request method!']})

import logging
logger = logging.getLogger(__name__)

def edit_roster(request, roster_id):
    """Edit an existing roster entry."""
    try:
        roster = get_object_or_404(Roster, id=roster_id)

        if request.method == "POST":
            shift_id = request.POST.get("shiftname")
            start_date = request.POST.get("startdate")
            end_date = request.POST.get("enddate")

            errors = []

            # Validate Shift ID
            if not shift_id:
                errors.append("Shift ID is required!")
            else:
                try:
                    shift = Shift_Roster.objects.get(id=shift_id)
                except Shift_Roster.DoesNotExist:
                    errors.append("Invalid Shift ID")

            # Validate Dates
            if not start_date or not end_date:
                errors.append("Start and End dates are required!")
            else:
                try:
                    start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
                    end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
                except ValueError:
                    errors.append("Invalid Date Format")

            # Validate Date Range
            if start_date and end_date and start_date > end_date:
                errors.append("Start date cannot be after end date")

            if errors:
                return JsonResponse({'status': 'error', 'errors': errors})

            # Calculate number of roster days
            roster_days = (end_date - start_date).days + 1  

            # Update roster object
            roster.shift = shift  
            roster.start_date = start_date
            roster.end_date = end_date
            roster.roster_days = roster_days
            roster.save()

            return JsonResponse({'status': 'success', 'message': 'Roster updated successfully!'})

        return render(request, "roster_template.html", {"roster": roster})

    except Exception as e:
        logger.error(f"Error editing roster: {str(e)}")
        return JsonResponse({'status': 'error', 'errors': [f'An error occurred: {str(e)}']})

def delete_roster(request, id):
    if request.method == 'POST':
        roster = get_object_or_404(Roster, id=id)
        roster.delete()
        return JsonResponse ({"status": "success", "message": "Roster deleted successfully"})
    return JsonResponse({"status": "error", "message": "Invalid request"}, status=400)

def export_roster_excel(request):
    """Generate an Excel file of the Roster list."""
    rosters = Roster.objects.all().values(
        "shift_name__name", "shift_start", "shift_end",
        "shift_name__timefrom", "shift_name__timeto"
    )

    df = pd.DataFrame(rosters)
    df.rename(columns={
        "shift_name__name": "Shift Name",
        "shift_start": "Start Date",
        "shift_end": "End Date",
        "shift_name__timefrom": "Shift Start",
        "shift_name__timeto": "Shift End"
    }, inplace=True)

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=roster.xlsx'
    df.to_excel(response, index=False)
    return response

def export_roster_pdf(request):
    rosters = Roster.objects.all()

    # Calculate shift hours dynamically
    for roster in rosters:
        roster.shift_hrs = (datetime.combine(date.today(), roster.shift_name.timeto) - 
                            datetime.combine(date.today(), roster.shift_name.timefrom)).seconds / 3600

    context = {"rosters": rosters}
    template = render_to_string("duty_roster/roster_pdf_template.html", context)

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="roster.pdf"'

    pdf = pisa.CreatePDF(io.BytesIO(template.encode("UTF-8")), dest=response)
    if pdf.err:
        return HttpResponse("Error generating PDF", content_type="text/plain")

    return response


def assign_roster(request):
    roster = Roster.objects.all()
    floor = Floor.objects.all()
    dept = Department.objects.all()
    staff = Staff.objects.all()

    # Pagination setup for AssignRoster
    assignroster_list = AssignRoster.objects.all().order_by('-id')
    paginator = Paginator(assignroster_list, 10)  # Show 10 items per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Determine template based on role
    role_name = request.session.get('role', '')
    
    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'dashboard_admin.html'

    print(f"Using base template: {template_name}")

    return render(request, 'duty_roster/assign_roster.html', {
        'roster': roster,
        'floor': floor,
        'dept': dept,
        'staff': staff,
        'page_obj': page_obj,  # Pass paginated data
        'template_name': template_name,
    })


def get_shift_dates(request):
    """AJAX View to return shift start and end dates."""
    shift_id = request.GET.get('shift_id')

    if shift_id:
        try:
            rosters = Roster.objects.filter(id=shift_id)
            roster_data = [
                {
                    "id": roster.id,
                    "start_date": roster.start_date.strftime('%Y-%m-%d') if roster.start_date else None,
                    "end_date": roster.end_date.strftime('%Y-%m-%d') if roster.end_date else None
                }
                for roster in rosters
            ]
            return JsonResponse({'rosters': roster_data})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid shift ID'}, status=400)

@csrf_exempt  # Use only if you have CSRF issues (not recommended in production)
def add_roster_assignment(request):
    if request.method == "POST":
        roster_id = request.POST.get("shift")
        staff_id = request.POST.get("staff")
        floor_id = request.POST.get("floor")
        department_id = request.POST.get("department")

        try:
            # Fetch related objects
            roster = get_object_or_404(Roster, id=roster_id)
            floor = get_object_or_404(Floor, id=floor_id)
            staff = get_object_or_404(Staff, id=staff_id)
            dept = get_object_or_404(Department, id=department_id)

            # Create new AssignRoster entry
            assign_roster = AssignRoster.objects.create(
                roster=roster,
                staff=staff,
                floor=floor,
                department=dept,
            )

            return JsonResponse({"success": True, "message": "Roster assigned successfully!"})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    return render(request, 'duty_roster/assign_roster.html')
 
def update_roster(request):
    if request.method == "POST":
        try:
            # Get AssignRoster ID from form
            assign_roster_id = request.POST.get("id")
            if not assign_roster_id:
                return JsonResponse({"success": False, "error": "AssignRoster ID is missing."})

            # Retrieve the AssignRoster instance
            assign_roster = get_object_or_404(AssignRoster, id=assign_roster_id)

            # Get form values
            roster_id = request.POST.get("roster_id")  
            staff_id = request.POST.get("staff")
            floor_id = request.POST.get("floor")
            department_id = request.POST.get("department")

            print("Received Data:", request.POST)  # Debugging

            # Validate required fields
            if not roster_id or not staff_id:
                return JsonResponse({"success": False, "error": "Missing required fields."})

            # Update AssignRoster with new data
            assign_roster.roster = get_object_or_404(Roster, id=roster_id)
            assign_roster.staff = get_object_or_404(Staff, id=staff_id)
            assign_roster.floor = get_object_or_404(Floor, id=floor_id)
            assign_roster.department = get_object_or_404(Department, id=department_id)

            # Save the updates
            assign_roster.save()

            return redirect('assign_roster')

        except Exception as e:
            return JsonResponse({"success": False, "error": f"Error: {str(e)}"})

    return JsonResponse({"success": False, "error": "Invalid request method."})

@require_http_methods(["DELETE"])
@csrf_exempt  # Remove this if CSRF is correctly handled via JavaScript
def delete_assignroster(request, id):
    try:
        assign_roster = get_object_or_404(AssignRoster, id=id)
        assign_roster.delete()
        return JsonResponse({"success": True})
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=400)


def add_productsadmin(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        product_type = request.POST.get('product_type')

        
        if Product.objects.filter(name__iexact=name, product_type=product_type).exists():
            return JsonResponse({'success': False, 'error': 'Product already exists.'})

       
        product = Product.objects.create(name=name, product_type=product_type)
        return JsonResponse({'success': True, 'product': {'id': product.id, 'name': product.name, 'product_type': product.product_type}})
    
def edit_productsadmin(request):
    if request.method == 'POST':
        product_id = request.POST.get('id')
        name = request.POST.get('name').strip()
        product_type = request.POST.get('product_type')

        try:
            product = Product.objects.get(id=product_id)

            # Check if another product with the same name AND same type exists
            if Product.objects.filter(name=name, product_type=product_type).exclude(id=product_id).exists():
                return JsonResponse({'success': False, 'error': 'A product with this name and type already exists.'}, status=400)
            
            product.name = name
            product.product_type = product_type
            product.save()

            return JsonResponse({
                'success': True,
                'product': {
                    'id': product.id,
                    'name': product.name,
                    'product_type': product.product_type,
                }
            })
        except Product.DoesNotExist:
            return JsonResponse({'success': False}, status=404)

@csrf_exempt  
def delete_productsadmin(request, product_id):
    if request.method == 'DELETE':
        product = get_object_or_404(Product, id=product_id)
        product.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)

def products_sadmin(request):
    products = Product.objects.all().order_by('-id')
    paginator = Paginator(products, 5)  # Show 10 products per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'product_list_superadmin.html', {'products': products,'page_obj': page_obj})

def category_listsuperadmin(request):
    categories = Category.objects.all().order_by('-id')
    paginator = Paginator(categories, 5)  # Show 5 categories per page

    page_number = request.GET.get('page')
    categories = paginator.get_page(page_number)
    return render(request, 'category_listsadmin.html', {'categories': categories})

@csrf_exempt
def category_listsadmin(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_name = data.get("category_name", "").strip()

            if not category_name:
                return JsonResponse({"success": False, "error": "Category name cannot be empty."})

            
            if Category.objects.filter(name__iexact=category_name).exists():
                return JsonResponse({"success": False, "error": "Category already exists in the database."})

          
            category = Category.objects.create(name=category_name)

            return JsonResponse({"success": True, "category": {"id": category.id, "name": category.name}})
        
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Invalid JSON format."})

    return JsonResponse({"success": False, "error": "Invalid request method."})
    
# View to delete a category
@csrf_exempt
def category_dltsadmin(request, category_id):
    if request.method == 'POST':
        try:
            category = Category.objects.get(id=category_id)
            category.delete()  # Delete the category from the database
            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def get_categorysadmin(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
        return JsonResponse({'id': category.id, 'name': category.name})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)

@csrf_exempt
def update_categorysadmin(request, category_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        category_name = data.get('name')

        # Check if the new category name already exists (excluding the current category being edited)
        if Category.objects.filter(name=category_name).exclude(id=category_id).exists():
            return JsonResponse({'success': False, 'error': 'Category name already exists'})

        try:
            category = Category.objects.get(id=category_id)
            category.name = category_name
            category.save()

            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

import json
def findings_listsadmin(request):
    findings = Finding.objects.all().order_by('-created_at') 
    categories = Category.objects.all()
    paginator = Paginator(findings, 5)  # Show 10 findings per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'findings_listsadmin.html', {'findings': findings, 'categories': categories,'page_obj': page_obj})

@csrf_exempt
def add_findingsadmin(request):
    if request.method == 'POST':
        name = request.POST.get('finding').strip()
        category_id = request.POST.get('category')
        description = request.POST.get('description').strip()

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid category selected.'})

        
        if Finding.objects.filter(name__iexact=name, category=category).exists():
            return JsonResponse({'success': False, 'error': 'This finding already exists in the selected category.'})

        new_finding = Finding.objects.create(
            name=name,
            category=category,
            description=description
        )

        response_data = {
            'success': True,
            'finding': {
                'id': new_finding.id,
                'name': new_finding.name,
                'category': new_finding.category.name,
                'description': new_finding.description,
            }
        }
        return JsonResponse(response_data)
    
def get_findingsadmin(request, finding_id):
    try:
        finding = Finding.objects.get(id=finding_id)
        response_data = {
            'success': True,
            'finding': {
                'id': finding.id,
                'name': finding.name,
                'category': {'id': finding.category.id, 'name': finding.category.name},
                'description': finding.description,
            }
        }
    except Finding.DoesNotExist:
        response_data = {'success': False, 'message': 'Finding not found'}

    return JsonResponse(response_data)
    

@csrf_exempt
def edit_findingsadmin(request, finding_id):
    if request.method == 'GET':  # Add a GET method to fetch the finding data
        finding = get_object_or_404(Finding, id=finding_id)
        data = {
            'id': finding.id,
            'name': finding.name,
            'category_id': finding.category.id,
            'description': finding.description,
        }
        return JsonResponse(data, status=200)
    elif request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('finding')
        category_id = data.get('category')
        description = data.get('description')

        finding = get_object_or_404(Finding, id=finding_id)
        category = get_object_or_404(Category, id=category_id)

        # Check if a finding with the same name and category already exists (excluding the current one)
        existing_finding = Finding.objects.filter(name=name, category=category).exclude(id=finding_id).first()
        if existing_finding:
            return JsonResponse({'error': 'A finding with this name already exists in the selected category!'}, status=400)
        
        finding.name = name
        finding.category = category
        finding.description = description
        finding.save()
        return JsonResponse({'message': 'Finding updated successfully!'})


@csrf_exempt
def delete_findingsadmin(request, finding_id):
    if request.method == 'DELETE':
        finding = get_object_or_404(Finding, id=finding_id)
        finding.delete()
        return JsonResponse({'message': 'Finding deleted successfully!'})

## doctor
def add_productdoctor(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        product_type = request.POST.get('product_type')

        
        if Product.objects.filter(name__iexact=name, product_type=product_type).exists():
            return JsonResponse({'success': False, 'error': 'Product already exists.'})

       
        product = Product.objects.create(name=name, product_type=product_type)
        return JsonResponse({'success': True, 'product': {'id': product.id, 'name': product.name, 'product_type': product.product_type}})
    
def edit_productdoctor(request):
    if request.method == 'POST':
        product_id = request.POST.get('id')
        name = request.POST.get('name').strip()
        product_type = request.POST.get('product_type')

        try:
            product = Product.objects.get(id=product_id)

            # Check if another product with the same name AND same type exists
            if Product.objects.filter(name=name, product_type=product_type).exclude(id=product_id).exists():
                return JsonResponse({'success': False, 'error': 'A product with this name and type already exists.'}, status=400)
            

            product.name = name
            product.product_type = product_type
            product.save()

            return JsonResponse({
                'success': True,
                'product': {
                    'id': product.id,
                    'name': product.name,
                    'product_type': product.product_type,
                }
            })
        except Product.DoesNotExist:
            return JsonResponse({'success': False}, status=404)

@csrf_exempt  
def delete_productdoctor(request, product_id):
    if request.method == 'DELETE':
        product = get_object_or_404(Product, id=product_id)
        product.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)

def products_doctor(request):
    products = Product.objects.all().order_by('-id')
    paginator = Paginator(products, 5)  # Show 10 products per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'product_listdoctor.html', {'products': products,'page_obj': page_obj})

def category_listdoctor(request):
    categories = Category.objects.all().order_by('-id')
    paginator = Paginator(categories, 5)  # Show 5 categories per page

    page_number = request.GET.get('page')
    categories = paginator.get_page(page_number)
    return render(request, 'category_listdoctor.html', {'categories': categories})

@csrf_exempt
def category_doctor(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_name = data.get("category_name", "").strip()

            if not category_name:
                return JsonResponse({"success": False, "error": "Category name cannot be empty."})

            
            if Category.objects.filter(name__iexact=category_name).exists():
                return JsonResponse({"success": False, "error": "Category already exists in the database."})

          
            category = Category.objects.create(name=category_name)

            return JsonResponse({"success": True, "category": {"id": category.id, "name": category.name}})
        
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Invalid JSON format."})

    return JsonResponse({"success": False, "error": "Invalid request method."})
    
# View to delete a category
@csrf_exempt
def category_dltdoctor(request, category_id):
    if request.method == 'POST':
        try:
            category = Category.objects.get(id=category_id)
            category.delete()  # Delete the category from the database
            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def get_categorydoctor(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
        return JsonResponse({'id': category.id, 'name': category.name})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)

@csrf_exempt
def update_categorydoctor(request, category_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        category_name = data.get('name')

        # Check if the new category name already exists (excluding the current category being edited)
        if Category.objects.filter(name=category_name).exclude(id=category_id).exists():
            return JsonResponse({'success': False, 'error': 'Category name already exists'})

        try:
            category = Category.objects.get(id=category_id)
            category.name = category_name
            category.save()

            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

import json
def findings_listdoctor(request):
    findings = Finding.objects.all().order_by('-created_at') 
    categories = Category.objects.all()
    paginator = Paginator(findings, 5)  # Show 10 findings per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'findings_listdoctor.html', {'findings': findings, 'categories': categories,'page_obj': page_obj})

@csrf_exempt
def add_findingsdoctor(request):
    if request.method == 'POST':
        name = request.POST.get('finding').strip()
        category_id = request.POST.get('category')
        description = request.POST.get('description').strip()

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid category selected.'})

        
        if Finding.objects.filter(name__iexact=name, category=category).exists():
            return JsonResponse({'success': False, 'error': 'This finding already exists in the selected category.'})

        new_finding = Finding.objects.create(
            name=name,
            category=category,
            description=description
        )

        response_data = {
            'success': True,
            'finding': {
                'id': new_finding.id,
                'name': new_finding.name,
                'category': new_finding.category.name,
                'description': new_finding.description,
            }
        }
        return JsonResponse(response_data)
    
def get_findingsdoctor(request, finding_id):
    try:
        finding = Finding.objects.get(id=finding_id)
        response_data = {
            'success': True,
            'finding': {
                'id': finding.id,
                'name': finding.name,
                'category': {'id': finding.category.id, 'name': finding.category.name},
                'description': finding.description,
            }
        }
    except Finding.DoesNotExist:
        response_data = {'success': False, 'message': 'Finding not found'}

    return JsonResponse(response_data)
    
@csrf_exempt
def edit_findingsdoctor(request, finding_id):
    if request.method == 'GET':  # Add a GET method to fetch the finding data
        finding = get_object_or_404(Finding, id=finding_id)
        data = {
            'id': finding.id,
            'name': finding.name,
            'category_id': finding.category.id,
            'description': finding.description,
        }
        return JsonResponse(data, status=200)
    elif request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('finding')
        category_id = data.get('category')
        description = data.get('description')

        finding = get_object_or_404(Finding, id=finding_id)
        category = get_object_or_404(Category, id=category_id)

        # Check if a finding with the same name and category already exists (excluding the current one)
        existing_finding = Finding.objects.filter(name=name, category=category).exclude(id=finding_id).first()
        if existing_finding:
            return JsonResponse({'error': 'A finding with this name already exists in the selected category!'}, status=400)
        
        finding.name = name
        finding.category = category
        finding.description = description
        finding.save()
        return JsonResponse({'message': 'Finding updated successfully!'})


@csrf_exempt
def delete_findingsdoctor(request, finding_id):
    if request.method == 'DELETE':
        finding = get_object_or_404(Finding, id=finding_id)
        finding.delete()
        return JsonResponse({'message': 'Finding deleted successfully!'})

##### Nurse

def add_productnurse(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        product_type = request.POST.get('product_type')

        
        if Product.objects.filter(name__iexact=name, product_type=product_type).exists():
            return JsonResponse({'success': False, 'error': 'Product already exists.'})

       
        product = Product.objects.create(name=name, product_type=product_type)
        return JsonResponse({'success': True, 'product': {'id': product.id, 'name': product.name, 'product_type': product.product_type}})
    
def edit_productnurse(request):
    if request.method == 'POST':
        product_id = request.POST.get('id')
        name = request.POST.get('name').strip()
        product_type = request.POST.get('product_type')

        try:
            product = Product.objects.get(id=product_id)

            # Check if another product with the same name AND same type exists
            if Product.objects.filter(name=name, product_type=product_type).exclude(id=product_id).exists():
                return JsonResponse({'success': False, 'error': 'A product with this name and type already exists.'}, status=400)
            

            product.name = name
            product.product_type = product_type
            product.save()

            return JsonResponse({
                'success': True,
                'product': {
                    'id': product.id,
                    'name': product.name,
                    'product_type': product.product_type,
                }
            })
        except Product.DoesNotExist:
            return JsonResponse({'success': False}, status=404)

@csrf_exempt  
def delete_productnurse(request, product_id):
    if request.method == 'DELETE':
        product = get_object_or_404(Product, id=product_id)
        product.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)

def products_nurse(request):
    products = Product.objects.all().order_by('-id')
    paginator = Paginator(products, 5)  # Show 10 products per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'product_listnurse.html', {'products': products,'page_obj': page_obj})


def category_listnurse(request):
    categories = Category.objects.all().order_by('-id')
    paginator = Paginator(categories, 5)  # Show 5 categories per page

    page_number = request.GET.get('page')
    categories = paginator.get_page(page_number)
    return render(request, 'category_listnurse.html', {'categories': categories})

@csrf_exempt
def category_nurse(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_name = data.get("category_name", "").strip()

            if not category_name:
                return JsonResponse({"success": False, "error": "Category name cannot be empty."})

            
            if Category.objects.filter(name__iexact=category_name).exists():
                return JsonResponse({"success": False, "error": "Category already exists in the database."})

          
            category = Category.objects.create(name=category_name)

            return JsonResponse({"success": True, "category": {"id": category.id, "name": category.name}})
        
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Invalid JSON format."})

    return JsonResponse({"success": False, "error": "Invalid request method."})
    
# View to delete a category
@csrf_exempt
def category_dltnurse(request, category_id):
    if request.method == 'POST':
        try:
            category = Category.objects.get(id=category_id)
            category.delete()  # Delete the category from the database
            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def get_categorynurse(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
        return JsonResponse({'id': category.id, 'name': category.name})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)

@csrf_exempt
def update_categorynurse(request, category_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        category_name = data.get('name')

        # Check if the new category name already exists (excluding the current category being edited)
        if Category.objects.filter(name=category_name).exclude(id=category_id).exists():
            return JsonResponse({'success': False, 'error': 'Category name already exists'})

        try:
            category = Category.objects.get(id=category_id)
            category.name = category_name
            category.save()

            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

import json
def findings_listsnurse(request):
    findings = Finding.objects.all().order_by('-created_at') 
    categories = Category.objects.all()
    paginator = Paginator(findings, 5)  # Show 10 findings per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'findings_listnurse.html', {'findings': findings, 'categories': categories,'page_obj': page_obj})

@csrf_exempt
def add_findingnurse(request):
    if request.method == 'POST':
        name = request.POST.get('finding').strip()
        category_id = request.POST.get('category')
        description = request.POST.get('description').strip()

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid category selected.'})

        
        if Finding.objects.filter(name__iexact=name, category=category).exists():
            return JsonResponse({'success': False, 'error': 'This finding already exists in the selected category.'})

        new_finding = Finding.objects.create(
            name=name,
            category=category,
            description=description
        )

        response_data = {
            'success': True,
            'finding': {
                'id': new_finding.id,
                'name': new_finding.name,
                'category': new_finding.category.name,
                'description': new_finding.description,
            }
        }
        return JsonResponse(response_data)
    
def get_findingnurse(request, finding_id):
    try:
        finding = Finding.objects.get(id=finding_id)
        response_data = {
            'success': True,
            'finding': {
                'id': finding.id,
                'name': finding.name,
                'category': {'id': finding.category.id, 'name': finding.category.name},
                'description': finding.description,
            }
        }
    except Finding.DoesNotExist:
        response_data = {'success': False, 'message': 'Finding not found'}

    return JsonResponse(response_data)
    

@csrf_exempt
def edit_findingnurse(request, finding_id):
    if request.method == 'GET':  # Add a GET method to fetch the finding data
        finding = get_object_or_404(Finding, id=finding_id)
        data = {
            'id': finding.id,
            'name': finding.name,
            'category_id': finding.category.id,
            'description': finding.description,
        }
        return JsonResponse(data, status=200)
    elif request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('finding')
        category_id = data.get('category')
        description = data.get('description')

        finding = get_object_or_404(Finding, id=finding_id)
        category = get_object_or_404(Category, id=category_id)

        # Check if a finding with the same name and category already exists (excluding the current one)
        existing_finding = Finding.objects.filter(name=name, category=category).exclude(id=finding_id).first()
        if existing_finding:
            return JsonResponse({'error': 'A finding with this name already exists in the selected category!'}, status=400)
        
        finding.name = name
        finding.category = category
        finding.description = description
        finding.save()
        return JsonResponse({'message': 'Finding updated successfully!'})


@csrf_exempt
def delete_findingnurse(request, finding_id):
    if request.method == 'DELETE':
        finding = get_object_or_404(Finding, id=finding_id)
        finding.delete()
        return JsonResponse({'message': 'Finding deleted successfully!'})

##### Head Nurse

def add_producthnurse(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        product_type = request.POST.get('product_type')

        
        if Product.objects.filter(name__iexact=name, product_type=product_type).exists():
            return JsonResponse({'success': False, 'error': 'Product already exists.'})

       
        product = Product.objects.create(name=name, product_type=product_type)
        return JsonResponse({'success': True, 'product': {'id': product.id, 'name': product.name, 'product_type': product.product_type}})
    
def edit_producthnurse(request):
    if request.method == 'POST':
        product_id = request.POST.get('id')
        name = request.POST.get('name').strip()
        product_type = request.POST.get('product_type')

        try:
            product = Product.objects.get(id=product_id)

            # Check if another product with the same name AND same type exists
            if Product.objects.filter(name=name, product_type=product_type).exclude(id=product_id).exists():
                return JsonResponse({'success': False, 'error': 'A product with this name and type already exists.'}, status=400)
            
            product.name = name
            product.product_type = product_type
            product.save()

            return JsonResponse({
                'success': True,
                'product': {
                    'id': product.id,
                    'name': product.name,
                    'product_type': product.product_type,
                }
            })
        except Product.DoesNotExist:
            return JsonResponse({'success': False}, status=404)

@csrf_exempt  
def delete_producthnurse(request, product_id):
    if request.method == 'DELETE':
        product = get_object_or_404(Product, id=product_id)
        product.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)

def products_hnurse(request):
    products = Product.objects.all().order_by('-id')
    paginator = Paginator(products, 5)  # Show 10 products per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'product_listhnurse.html', {'products': products,'page_obj': page_obj})


def category_listhnurse(request):
    categories = Category.objects.all().order_by('-id')
    paginator = Paginator(categories, 5)  # Show 5 categories per page

    page_number = request.GET.get('page')
    categories = paginator.get_page(page_number)
    return render(request, 'category_listhnurse.html', {'categories': categories})

@csrf_exempt
def category_hnurse(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_name = data.get("category_name", "").strip()

            if not category_name:
                return JsonResponse({"success": False, "error": "Category name cannot be empty."})

            
            if Category.objects.filter(name__iexact=category_name).exists():
                return JsonResponse({"success": False, "error": "Category already exists in the database."})

          
            category = Category.objects.create(name=category_name)

            return JsonResponse({"success": True, "category": {"id": category.id, "name": category.name}})
        
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Invalid JSON format."})

    return JsonResponse({"success": False, "error": "Invalid request method."})
    
# View to delete a category
@csrf_exempt
def category_dlthnurse(request, category_id):
    if request.method == 'POST':
        try:
            category = Category.objects.get(id=category_id)
            category.delete()  # Delete the category from the database
            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def get_categoryhnurse(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
        return JsonResponse({'id': category.id, 'name': category.name})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)

@csrf_exempt
def update_categoryhnurse(request, category_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        category_name = data.get('name')

        # Check if the new category name already exists (excluding the current category being edited)
        if Category.objects.filter(name=category_name).exclude(id=category_id).exists():
            return JsonResponse({'success': False, 'error': 'Category name already exists'})

        try:
            category = Category.objects.get(id=category_id)
            category.name = category_name
            category.save()

            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

import json
def findings_listshnurse(request):
    findings = Finding.objects.all().order_by('-created_at') 
    categories = Category.objects.all()
    paginator = Paginator(findings, 5)  # Show 10 findings per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'findings_listhnurse.html', {'findings': findings, 'categories': categories,'page_obj': page_obj})

@csrf_exempt
def add_findinghnurse(request):
    if request.method == 'POST':
        name = request.POST.get('finding').strip()
        category_id = request.POST.get('category')
        description = request.POST.get('description').strip()

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid category selected.'})

        
        if Finding.objects.filter(name__iexact=name, category=category).exists():
            return JsonResponse({'success': False, 'error': 'This finding already exists in the selected category.'})

        new_finding = Finding.objects.create(
            name=name,
            category=category,
            description=description
        )

        response_data = {
            'success': True,
            'finding': {
                'id': new_finding.id,
                'name': new_finding.name,
                'category': new_finding.category.name,
                'description': new_finding.description,
            }
        }
        return JsonResponse(response_data)
    
def get_findinghnurse(request, finding_id):
    try:
        finding = Finding.objects.get(id=finding_id)
        response_data = {
            'success': True,
            'finding': {
                'id': finding.id,
                'name': finding.name,
                'category': {'id': finding.category.id, 'name': finding.category.name},
                'description': finding.description,
            }
        }
    except Finding.DoesNotExist:
        response_data = {'success': False, 'message': 'Finding not found'}

    return JsonResponse(response_data)
    

@csrf_exempt
def edit_findinghnurse(request, finding_id):
    if request.method == 'GET':  # Add a GET method to fetch the finding data
        finding = get_object_or_404(Finding, id=finding_id)
        data = {
            'id': finding.id,
            'name': finding.name,
            'category_id': finding.category.id,
            'description': finding.description,
        }
        return JsonResponse(data, status=200)
    elif request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('finding')
        category_id = data.get('category')
        description = data.get('description')

        finding = get_object_or_404(Finding, id=finding_id)
        category = get_object_or_404(Category, id=category_id)

        # Check if a finding with the same name and category already exists (excluding the current one)
        existing_finding = Finding.objects.filter(name=name, category=category).exclude(id=finding_id).first()
        if existing_finding:
            return JsonResponse({'error': 'A finding with this name already exists in the selected category!'}, status=400)
        
        finding.name = name
        finding.category = category
        finding.description = description
        finding.save()
        return JsonResponse({'message': 'Finding updated successfully!'})


@csrf_exempt
def delete_findinghnurse(request, finding_id):
    if request.method == 'DELETE':
        finding = get_object_or_404(Finding, id=finding_id)
        finding.delete()
        return JsonResponse({'message': 'Finding deleted successfully!'})

###### Manager

def add_productmanager(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        product_type = request.POST.get('product_type')

        
        if Product.objects.filter(name__iexact=name, product_type=product_type).exists():
            return JsonResponse({'success': False, 'error': 'Product already exists.'})

       
        product = Product.objects.create(name=name, product_type=product_type)
        return JsonResponse({'success': True, 'product': {'id': product.id, 'name': product.name, 'product_type': product.product_type}})
    
def edit_productmanager(request):
    if request.method == 'POST':
        product_id = request.POST.get('id')
        name = request.POST.get('name').strip()
        product_type = request.POST.get('product_type')

        try:
            product = Product.objects.get(id=product_id)

             # Check if another product with the same name AND same type exists
            if Product.objects.filter(name=name, product_type=product_type).exclude(id=product_id).exists():
                return JsonResponse({'success': False, 'error': 'A product with this name and type already exists.'}, status=400)
            
            product.name = name
            product.product_type = product_type
            product.save()

            return JsonResponse({
                'success': True,
                'product': {
                    'id': product.id,
                    'name': product.name,
                    'product_type': product.product_type,
                }
            })
        except Product.DoesNotExist:
            return JsonResponse({'success': False}, status=404)

@csrf_exempt  
def delete_productmanager(request, product_id):
    if request.method == 'DELETE':
        product = get_object_or_404(Product, id=product_id)
        product.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)

def products_manager(request):
    products = Product.objects.all().order_by('-id')
    paginator = Paginator(products, 5)  # Show 10 products per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'product_listmanager.html', {'products': products,'page_obj': page_obj})


def category_listmanager(request):
    categories = Category.objects.all().order_by('-id')
    paginator = Paginator(categories, 5)  # Show 5 categories per page

    page_number = request.GET.get('page')
    categories = paginator.get_page(page_number)
    return render(request, 'category_listmanager.html', {'categories': categories})

@csrf_exempt
def category_manager(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_name = data.get("category_name", "").strip()

            if not category_name:
                return JsonResponse({"success": False, "error": "Category name cannot be empty."})

            
            if Category.objects.filter(name__iexact=category_name).exists():
                return JsonResponse({"success": False, "error": "Category already exists in the database."})

          
            category = Category.objects.create(name=category_name)

            return JsonResponse({"success": True, "category": {"id": category.id, "name": category.name}})
        
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Invalid JSON format."})

    return JsonResponse({"success": False, "error": "Invalid request method."})
    
# View to delete a category
@csrf_exempt
def category_dltmanager(request, category_id):
    if request.method == 'POST':
        try:
            category = Category.objects.get(id=category_id)
            category.delete()  # Delete the category from the database
            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def get_categorymanager(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
        return JsonResponse({'id': category.id, 'name': category.name})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)

@csrf_exempt
def update_categorymanager(request, category_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        category_name = data.get('name')

        # Check if the new category name already exists (excluding the current category being edited)
        if Category.objects.filter(name=category_name).exclude(id=category_id).exists():
            return JsonResponse({'success': False, 'error': 'Category name already exists'})

        try:
            category = Category.objects.get(id=category_id)
            category.name = category_name
            category.save()

            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

import json
def findings_listsmanager(request):
    findings = Finding.objects.all().order_by('-created_at') 
    categories = Category.objects.all()
    paginator = Paginator(findings, 5)  # Show 10 findings per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'findings_listmanager.html', {'findings': findings, 'categories': categories,'page_obj': page_obj})

@csrf_exempt
def add_findingmanager(request):
    if request.method == 'POST':
        name = request.POST.get('finding').strip()
        category_id = request.POST.get('category')
        description = request.POST.get('description').strip()

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid category selected.'})

        
        if Finding.objects.filter(name__iexact=name, category=category).exists():
            return JsonResponse({'success': False, 'error': 'This finding already exists in the selected category.'})

        new_finding = Finding.objects.create(
            name=name,
            category=category,
            description=description
        )

        response_data = {
            'success': True,
            'finding': {
                'id': new_finding.id,
                'name': new_finding.name,
                'category': new_finding.category.name,
                'description': new_finding.description,
            }
        }
        return JsonResponse(response_data)
    
def get_findingmanager(request, finding_id):
    try:
        finding = Finding.objects.get(id=finding_id)
        response_data = {
            'success': True,
            'finding': {
                'id': finding.id,
                'name': finding.name,
                'category': {'id': finding.category.id, 'name': finding.category.name},
                'description': finding.description,
            }
        }
    except Finding.DoesNotExist:
        response_data = {'success': False, 'message': 'Finding not found'}

    return JsonResponse(response_data)
    

@csrf_exempt
def edit_findingmanager(request, finding_id):
    if request.method == 'GET':  # Add a GET method to fetch the finding data
        finding = get_object_or_404(Finding, id=finding_id)
        data = {
            'id': finding.id,
            'name': finding.name,
            'category_id': finding.category.id,
            'description': finding.description,
        }
        return JsonResponse(data, status=200)
    elif request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('finding')
        category_id = data.get('category')
        description = data.get('description')

        finding = get_object_or_404(Finding, id=finding_id)
        category = get_object_or_404(Category, id=category_id)

        # Check if a finding with the same name and category already exists (excluding the current one)
        existing_finding = Finding.objects.filter(name=name, category=category).exclude(id=finding_id).first()
        if existing_finding:
            return JsonResponse({'error': 'A finding with this name already exists in the selected category!'}, status=400)
        

        finding.name = name
        finding.category = category
        finding.description = description
        finding.save()
        return JsonResponse({'message': 'Finding updated successfully!'})


@csrf_exempt
def delete_findingmanager(request, finding_id):
    if request.method == 'DELETE':
        finding = get_object_or_404(Finding, id=finding_id)
        finding.delete()
        return JsonResponse({'message': 'Finding deleted successfully!'})

#### Pathologist

def category_listpathologist(request):
    categories = Category.objects.all().order_by('-id')
    paginator = Paginator(categories, 5)  # Show 5 categories per page

    page_number = request.GET.get('page')
    categories = paginator.get_page(page_number)
    return render(request, 'category_listpathologist.html', {'categories': categories})

@csrf_exempt
def category_pathologist(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_name = data.get("category_name", "").strip()

            if not category_name:
                return JsonResponse({"success": False, "error": "Category name cannot be empty."})

            
            if Category.objects.filter(name__iexact=category_name).exists():
                return JsonResponse({"success": False, "error": "Category already exists in the database."})

          
            category = Category.objects.create(name=category_name)

            return JsonResponse({"success": True, "category": {"id": category.id, "name": category.name}})
        
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Invalid JSON format."})

    return JsonResponse({"success": False, "error": "Invalid request method."})
    
# View to delete a category
@csrf_exempt
def category_dltpathologist(request, category_id):
    if request.method == 'POST':
        try:
            category = Category.objects.get(id=category_id)
            category.delete()  # Delete the category from the database
            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def get_categorypathologist(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
        return JsonResponse({'id': category.id, 'name': category.name})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)

@csrf_exempt
def update_categorypathologist(request, category_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        category_name = data.get('name')

        # Check if the new category name already exists (excluding the current category being edited)
        if Category.objects.filter(name=category_name).exclude(id=category_id).exists():
            return JsonResponse({'success': False, 'error': 'Category name already exists'})

        try:
            category = Category.objects.get(id=category_id)
            category.name = category_name
            category.save()

            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

import json
def findings_listspathologist(request):
    findings = Finding.objects.all().order_by('-created_at') 
    categories = Category.objects.all()
    paginator = Paginator(findings, 5)  # Show 10 findings per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'findings_listpathologist.html', {'findings': findings, 'categories': categories,'page_obj': page_obj})

@csrf_exempt
def add_findingpathologist(request):
    if request.method == 'POST':
        name = request.POST.get('finding').strip()
        category_id = request.POST.get('category')
        description = request.POST.get('description').strip()

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid category selected.'})

        
        if Finding.objects.filter(name__iexact=name, category=category).exists():
            return JsonResponse({'success': False, 'error': 'This finding already exists in the selected category.'})

        new_finding = Finding.objects.create(
            name=name,
            category=category,
            description=description
        )

        response_data = {
            'success': True,
            'finding': {
                'id': new_finding.id,
                'name': new_finding.name,
                'category': new_finding.category.name,
                'description': new_finding.description,
            }
        }
        return JsonResponse(response_data)
    
def get_findingpathologist(request, finding_id):
    try:
        finding = Finding.objects.get(id=finding_id)
        response_data = {
            'success': True,
            'finding': {
                'id': finding.id,
                'name': finding.name,
                'category': {'id': finding.category.id, 'name': finding.category.name},
                'description': finding.description,
            }
        }
    except Finding.DoesNotExist:
        response_data = {'success': False, 'message': 'Finding not found'}

    return JsonResponse(response_data)
    

@csrf_exempt
def edit_findingpathologist(request, finding_id):
    if request.method == 'GET':  # Add a GET method to fetch the finding data
        finding = get_object_or_404(Finding, id=finding_id)
        data = {
            'id': finding.id,
            'name': finding.name,
            'category_id': finding.category.id,
            'description': finding.description,
        }
        return JsonResponse(data, status=200)
    elif request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('finding')
        category_id = data.get('category')
        description = data.get('description')

        finding = get_object_or_404(Finding, id=finding_id)
        category = get_object_or_404(Category, id=category_id)
        # Check if a finding with the same name and category already exists (excluding the current one)
        existing_finding = Finding.objects.filter(name=name, category=category).exclude(id=finding_id).first()
        if existing_finding:
            return JsonResponse({'error': 'A finding with this name already exists in the selected category!'}, status=400)
        

        finding.name = name
        finding.category = category
        finding.description = description
        finding.save()
        return JsonResponse({'message': 'Finding updated successfully!'})


@csrf_exempt
def delete_findingpathologist(request, finding_id):
    if request.method == 'DELETE':
        finding = get_object_or_404(Finding, id=finding_id)
        finding.delete()
        return JsonResponse({'message': 'Finding deleted successfully!'})

##### Radiologist

def category_listradiologist(request):
    categories = Category.objects.all().order_by('-id')
    paginator = Paginator(categories, 5)  # Show 5 categories per page

    page_number = request.GET.get('page')
    categories = paginator.get_page(page_number)
    return render(request, 'category_listradiologist.html', {'categories': categories})

@csrf_exempt
def category_radiologist(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_name = data.get("category_name", "").strip()

            if not category_name:
                return JsonResponse({"success": False, "error": "Category name cannot be empty."})

            
            if Category.objects.filter(name__iexact=category_name).exists():
                return JsonResponse({"success": False, "error": "Category already exists in the database."})

          
            category = Category.objects.create(name=category_name)

            return JsonResponse({"success": True, "category": {"id": category.id, "name": category.name}})
        
        except json.JSONDecodeError:
            return JsonResponse({"success": False, "error": "Invalid JSON format."})

    return JsonResponse({"success": False, "error": "Invalid request method."})
    
# View to delete a category
@csrf_exempt
def category_dltradiologist(request, category_id):
    if request.method == 'POST':
        try:
            category = Category.objects.get(id=category_id)
            category.delete()  # Delete the category from the database
            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def get_categoryradiologist(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
        return JsonResponse({'id': category.id, 'name': category.name})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)

@csrf_exempt
def update_categoryradiologist(request, category_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        category_name = data.get('name')

        # Check if the new category name already exists (excluding the current category being edited)
        if Category.objects.filter(name=category_name).exclude(id=category_id).exists():
            return JsonResponse({'success': False, 'error': 'Category name already exists'})

        try:
            category = Category.objects.get(id=category_id)
            category.name = category_name
            category.save()

            return JsonResponse({'success': True})
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Category not found'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

import json
def findings_listsradiologist(request):
    findings = Finding.objects.all().order_by('-created_at') 
    categories = Category.objects.all()
    paginator = Paginator(findings, 5)  # Show 10 findings per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'findings_listradiologist.html', {'findings': findings, 'categories': categories,'page_obj': page_obj})

@csrf_exempt
def add_findingradiologist(request):
    if request.method == 'POST':
        name = request.POST.get('finding').strip()
        category_id = request.POST.get('category')
        description = request.POST.get('description').strip()

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid category selected.'})

        
        if Finding.objects.filter(name__iexact=name, category=category).exists():
            return JsonResponse({'success': False, 'error': 'This finding already exists in the selected category.'})

        new_finding = Finding.objects.create(
            name=name,
            category=category,
            description=description
        )

        response_data = {
            'success': True,
            'finding': {
                'id': new_finding.id,
                'name': new_finding.name,
                'category': new_finding.category.name,
                'description': new_finding.description,
            }
        }
        return JsonResponse(response_data)
    
def get_findingradiologist(request, finding_id):
    try:
        finding = Finding.objects.get(id=finding_id)
        response_data = {
            'success': True,
            'finding': {
                'id': finding.id,
                'name': finding.name,
                'category': {'id': finding.category.id, 'name': finding.category.name},
                'description': finding.description,
            }
        }
    except Finding.DoesNotExist:
        response_data = {'success': False, 'message': 'Finding not found'}

    return JsonResponse(response_data)
    

@csrf_exempt
def edit_findingradiologist(request, finding_id):
    if request.method == 'GET':  # Add a GET method to fetch the finding data
        finding = get_object_or_404(Finding, id=finding_id)
        data = {
            'id': finding.id,
            'name': finding.name,
            'category_id': finding.category.id,
            'description': finding.description,
        }
        return JsonResponse(data, status=200)
    elif request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('finding')
        category_id = data.get('category')
        description = data.get('description')

        finding = get_object_or_404(Finding, id=finding_id)
        category = get_object_or_404(Category, id=category_id)

        # Check if a finding with the same name and category already exists (excluding the current one)
        existing_finding = Finding.objects.filter(name=name, category=category).exclude(id=finding_id).first()
        if existing_finding:
            return JsonResponse({'error': 'A finding with this name already exists in the selected category!'}, status=400)
        

        finding.name = name
        finding.category = category
        finding.description = description
        finding.save()
        return JsonResponse({'message': 'Finding updated successfully!'})


@csrf_exempt
def delete_findingradiologist(request, finding_id):
    if request.method == 'DELETE':
        finding = get_object_or_404(Finding, id=finding_id)
        finding.delete()
        return JsonResponse({'message': 'Finding deleted successfully!'})


###### Receptionist

def add_productrecept(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        product_type = request.POST.get('product_type')

        
        if Product.objects.filter(name__iexact=name, product_type=product_type).exists():
            return JsonResponse({'success': False, 'error': 'Product already exists.'})

       
        product = Product.objects.create(name=name, product_type=product_type)
        return JsonResponse({'success': True, 'product': {'id': product.id, 'name': product.name, 'product_type': product.product_type}})
    
def edit_productrecept(request):
    if request.method == 'POST':
        product_id = request.POST.get('id')
        name = request.POST.get('name').strip()
        product_type = request.POST.get('product_type')

        try:
            product = Product.objects.get(id=product_id)
            
             # Check if another product with the same name AND same type exists
            if Product.objects.filter(name=name, product_type=product_type).exclude(id=product_id).exists():
                return JsonResponse({'success': False, 'error': 'A product with this name and type already exists.'}, status=400)
            
            product.name = name
            product.product_type = product_type
            product.save()

            return JsonResponse({
                'success': True,
                'product': {
                    'id': product.id,
                    'name': product.name,
                    'product_type': product.product_type,
                }
            })
        except Product.DoesNotExist:
            return JsonResponse({'success': False}, status=404)

@csrf_exempt  
def delete_productrecept(request, product_id):
    if request.method == 'DELETE':
        product = get_object_or_404(Product, id=product_id)
        product.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)

def products_recept(request):
    products = Product.objects.all().order_by('-id')
    paginator = Paginator(products, 5)  # Show 10 products per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'product_listreceptionist.html', {'products': products,'page_obj': page_obj})


def ambulance_requests(request):
    user = request.user
    role = getattr(user, 'role', None)  # Get role safely
    role_name = getattr(role, 'name', '') if role else ''

    # Role-based template selection
    if role_name == "Doctor":
        base_template = "dashboard_doctor.html"
    elif role_name == "Super Admin":
        base_template = "dashboard_superadmin.html"
    elif role_name == "Manager":
        base_template = "dashboard_manager.html"
    elif role_name == "Receptionist":
        base_template = "dashboard_receptionist.html"
    elif role_name == "Billing":
        base_template = "dashboard_billing.html"
    elif role_name == "Head Nurse":
        base_template = "dashboard_headnurse.html"
    elif role_name == "Nurse":
        base_template = "dashboard_nurse.html"
    elif role_name == "Admin":
        base_template = "dashboard_admin.html"
    else:
        base_template = "dashboard_doctor.html"  # Default template to prevent errors

    ambulance_calls = AmbulanceCall.objects.all().order_by("-id")  # Get all ambulance calls

    context = {
        'ambulance_calls': ambulance_calls,  # Pass all ambulance calls without pagination
        'role': role_name,
        'base_template': base_template,
    }

    return render(request, 'ambulance_requests.html', context)

def ambulance_list(request):
    user = request.user
    role = getattr(user, 'role', None)  # Get role safely
    role_name = getattr(role, 'name', '') if role else ''

    # Role-based template selection (same as previous)
    if role_name == "Doctor":
        base_template = "dashboard_doctor.html"
    elif role_name == "Super Admin":
        base_template = "dashboard_superadmin.html"
    elif role_name == "Manager":
        base_template = "dashboard_manager.html"
    elif role_name == "Receptionist":
        base_template = "dashboard_receptionist.html"
    elif role_name == "Billing":
        base_template = "dashboard_billing.html"
    elif role_name == "Head Nurse":
        base_template = "dashboard_headnurse.html"
    elif role_name == "Nurse":
        base_template = "dashboard_nurse.html"
    elif role_name == "Admin":
        base_template = "dashboard_admin.html"
    else:
        base_template = "dashboard_doctor.html"  # Default template to prevent errors

    # Get search query
    search_query = request.GET.get('search', '').strip()

    # Fetch ambulance list and filter based on search query
    ambulances = Ambulance.objects.all().order_by('-id')
    if search_query:
        ambulances = ambulances.filter(
            Q(vehicle_no__icontains=search_query) | Q(driver_name__icontains=search_query)
        )

    return render(request, 'ambulance_list.html', {
        'ambulances': ambulances,
        'search_query': search_query,
        'role': role_name,
        'base_template': base_template,
    })

def add_ambulance(request):
    if request.method == "POST":
        # Get form data
        vehicle_no = request.POST.get('vehicle_number')  
        vehicle_model = request.POST.get('vehicle_model')
        year_made = request.POST.get('year_made')
        driver_name = request.POST.get('driver_name')
        driver_license = request.POST.get('driver_license')
        driver_contact = request.POST.get('driver_contact')
        vehicle_type = request.POST.get('vehicle_type')
        note = request.POST.get('note')

        # Save ambulance details
        ambulance = Ambulance(
            vehicle_no=vehicle_no,
            vehicle_model=vehicle_model,
            year_made=year_made,
            driver_name=driver_name,
            driver_license=driver_license,
            driver_contact=driver_contact,
            vehicle_type=vehicle_type,
            note=note,
        )
        ambulance.save()
      
        return redirect('ambulance_list')
    return redirect('ambulance_list')

def validate_ambulance_field(request):
    field_name = None
    value = None

    if 'vehicle_number' in request.GET:
        field_name = 'vehicle_no'  # Match model field name
        value = request.GET.get('vehicle_number')
        message = "This vehicle number is already in use."
    elif 'driver_license' in request.GET:
        field_name = 'driver_license'
        value = request.GET.get('driver_license')
        message = "This driver license is already in use."
    elif 'driver_contact' in request.GET:
        field_name = 'driver_contact'
        value = request.GET.get('driver_contact')
        if not value.isdigit() or len(value) != 10:
            return JsonResponse({'exists': True, 'message': "Driver contact must be a valid 10-digit number."})
        message = "This driver contact is already in use."
    else:
        return JsonResponse({'exists': False, 'message': "Invalid request."})

    if field_name and value:
        exists = Ambulance.objects.filter(**{field_name: value}).exists()
        return JsonResponse({'exists': exists, 'message': message if exists else ""})

    return JsonResponse({'exists': False, 'message': ""})

def validate_edit_ambulance_field(request):
    field_name = None
    value = None
    ambulance_id = request.GET.get('ambulance_id')

    if 'vehicle_number' in request.GET:
        field_name = 'vehicle_no'
        value = request.GET.get('vehicle_number')
        message = "This vehicle number is already in use."
    elif 'driver_license' in request.GET:
        field_name = 'driver_license'
        value = request.GET.get('driver_license')
        message = "This driver license is already in use."
    elif 'driver_contact' in request.GET:
        field_name = 'driver_contact'
        value = request.GET.get('driver_contact')
        if not value.isdigit() or len(value) != 10:
            return JsonResponse({'exists': True, 'message': "Driver contact must be a valid 10-digit number."})
        message = "This driver contact is already in use."
    else:
        return JsonResponse({'exists': False, 'message': "Invalid request."})

    if field_name and value:
        exists = Ambulance.objects.filter(**{field_name: value}).exclude(id=ambulance_id).exists()
        return JsonResponse({'exists': exists, 'message': message if exists else ""})

    return JsonResponse({'exists': False, 'message': ""})

def validate_patient_field(request):
    field_name = None
    value = None

    if 'phone_number' in request.GET:
        field_name = 'phone_number'
        value = request.GET.get('phone_number')
        if not value.isdigit() or len(value) != 10:
            return JsonResponse({'exists': True, 'message': "Phone number must be exactly 10 digits."})
        message = "This phone number is already in use."
    elif 'email' in request.GET:
        field_name = 'email'
        value = request.GET.get('email')
        if not value.endswith(".com"):
            return JsonResponse({'exists': True, 'message': "Email must have a .com domain."})
        message = "This email is already in use."
    elif 'national_id' in request.GET:
        field_name = 'national_id'
        value = request.GET.get('national_id')
        message = "This National ID is already in use."
    elif 'alternative_number' in request.GET:
        field_name = 'alternative_number'
        value = request.GET.get('alternative_number')
        if not value.isdigit() or len(value) != 10:
            return JsonResponse({'exists': True, 'message': "Alternate number must be exactly 10 digits."})
        message = "This alternate number is already in use."
    else:
        return JsonResponse({'exists': False, 'message': "Invalid request."})

    if field_name and value:
        exists = PatientDetails.objects.filter(**{field_name: value}).exists()
        return JsonResponse({'exists': exists, 'message': message if exists else ""})

    return JsonResponse({'exists': False, 'message': ""})


def delete_ambulance(request, ambulance_id):
    ambulance = get_object_or_404(Ambulance, id=ambulance_id)
    ambulance.delete()
  
    return redirect('ambulance_list')

def delete_ambulance_call(request, call_id):
    ambulance_call = get_object_or_404(AmbulanceCall, id=call_id)
    ambulance_call.delete()
    return redirect('ambulance_requests')

def delete_payment(request, payment_id):
    try:
        payment = get_object_or_404(AmbulanceCallPayment, id=payment_id)
        payment.delete()
        return JsonResponse({'status': 'success'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})


def edit_ambulance(request, ambulance_id):
   
    ambulance = get_object_or_404(Ambulance, id=ambulance_id)
    
  
    if request.method == 'POST':
        
        vehicle_no = request.POST.get('vehicle_no')
        vehicle_model = request.POST.get('vehicle_model')
        year_made = request.POST.get('year_made')
        driver_name = request.POST.get('driver_name')
        driver_license = request.POST.get('driver_license')
        driver_contact = request.POST.get('driver_contact')
        note = request.POST.get('note')
        vehicle_type = request.POST.get('vehicle_type')
        
        # Update the ambulance object with the new data
        ambulance.vehicle_no = vehicle_no
        ambulance.vehicle_model = vehicle_model
        ambulance.year_made = year_made
        ambulance.driver_name = driver_name
        ambulance.driver_license = driver_license
        ambulance.driver_contact = driver_contact
        ambulance.note = note
        ambulance.vehicle_type = vehicle_type
        
        # Save the updated ambulance object to the database
        ambulance.save()


        return redirect('ambulance_list')  
    
    
    return render(request, 'edit_ambulance.html', {'ambulance': ambulance})

def export_data(request):
    format = request.GET.get('format', 'pdf')  # Default to PDF
    search_query = request.GET.get('search', '').strip()
    row_limit = request.GET.get('rowLimit', 'all')

    # Fetch data with filtering
    ambulance_list = Ambulance.objects.all().order_by('-id')
    if search_query:
        ambulance_list = ambulance_list.filter(
            Q(vehicle_no__icontains=search_query) | 
            Q(driver_name__icontains=search_query)
        )
    if row_limit != 'all' and row_limit.isdigit():
        ambulance_list = ambulance_list[:int(row_limit)]

    if format == 'pdf':
        # Generate PDF with improved table formatting
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="ambulance_list.pdf"'

        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=landscape(letter))
        doc.title = "Ambulance List"  
        elements = []

        # Define styles for the heading
        styles = getSampleStyleSheet()
        heading_style = ParagraphStyle(
            'Heading1',
            parent=styles['Heading1'],
            fontSize=16,
            alignment=1,  # Center alignment
            spaceAfter=20,
        )

        # Add heading to the document
        heading = Paragraph("Ambulance List", heading_style)
        elements.append(heading)
        elements.append(Spacer(1, 10))  # Add space between heading and table

        # Define table headers
        data = [
            ["Vehicle No", "Model", "Year", "Driver Name", "License", "Contact", "Note", "Vehicle Type"]
        ]

        # Populate table with ambulance details
        for ambulance in ambulance_list:
            data.append([
                ambulance.vehicle_no,
                ambulance.vehicle_model,
                ambulance.year_made,
                ambulance.driver_name,
                ambulance.driver_license,
                ambulance.driver_contact,
                ambulance.note if ambulance.note else "N/A",
                ambulance.vehicle_type
            ])

        # Adjust column widths
        col_widths = [1.5 * inch, 1.2 * inch, 0.8 * inch, 1.5 * inch, 1.8 * inch, 1.5 * inch, 1.5 * inch, 1.5 * inch]

        # Create table with styles
        table = Table(data, colWidths=col_widths)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))

        elements.append(table)
        doc.build(elements)

        buffer.seek(0)
        response.write(buffer.getvalue())
        buffer.close()
        return response

    elif format == 'excel':
        # Generate Excel
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = 'attachment; filename="ambulance_list.xlsx"'

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = 'Ambulance Data'

        # Add headers
        headers = ['Vehicle Number', 'Model', 'Year Made', 'Driver Name', 'Driver License', 'Driver Contact', 'Note', 'Vehicle Type']
        sheet.append(headers)

        # Populate rows with ambulance details
        for ambulance in ambulance_list:
            sheet.append([
                ambulance.vehicle_no,
                ambulance.vehicle_model,
                ambulance.year_made,
                ambulance.driver_name,
                ambulance.driver_license,
                ambulance.driver_contact,
                ambulance.note if ambulance.note else "N/A",
                ambulance.vehicle_type
            ])

        # Save to buffer
        buffer = BytesIO()
        workbook.save(buffer)
        buffer.seek(0)
        response.write(buffer.getvalue())
        buffer.close()
        return response

    else:
        return HttpResponse("Invalid format", status=400)
    
def add_or_edit_ambulance_call(request, call_id=None):
    user = request.user
    role = getattr(user, 'role', None)
    role_name = getattr(role, 'name', '') if role else ''

    # Role-based dashboard template selection
    dashboard_templates = {
        "Doctor": "dashboard_doctor.html",
        "Super Admin": "dashboard_superadmin.html",
        "Manager": "dashboard_manager.html",
        "Receptionist": "dashboard_receptionist.html",
        "Billing": "dashboard_billing.html",
        "Head Nurse": "dashboard_headnurse.html",
        "Nurse": "dashboard_nurse.html",
        "Admin": "dashboard_admin.html",
    }

    base_template = dashboard_templates.get(role_name, "dashboard_doctor.html")  # Default to doctor dashboard

    if request.method == "POST":
        print(" Received POST Data:", request.POST)  # Debugging

        # Extract data from form
        patient_id = request.POST.get('custom_patient_id', '').strip()
        vehicle_no = request.POST.get('vehicle_model', '').strip()
        charge_category_id = request.POST.get('charge_category', '').strip()
        charge_name_id = request.POST.get('charge_name', '').strip()
        call_date = request.POST.get('call_date', '').strip()
        note = request.POST.get('note', '').strip()
        payment_mode = request.POST.get('payment_mode', '').strip()
        payment_amount_input = request.POST.get('payment_amount', '').strip()

        if not all([patient_id, vehicle_no, charge_category_id, charge_name_id]):
            messages.error(request, "All required fields must be filled.")
            return redirect('add_ambulance_call')

        try:
            # Convert date properly
            current_time = datetime.now().strftime("%H:%M")
            if call_date:
                naive_datetime = datetime.strptime(call_date + " " + current_time, "%Y-%m-%d %H:%M")
                call_date = timezone.make_aware(naive_datetime, timezone.get_current_timezone())
            else:
                call_date = timezone.now()

            # Fetch related objects safely
            patient = get_object_or_404(PatientDetails, id=patient_id)
            ambulance = get_object_or_404(Ambulance, vehicle_no=vehicle_no)
            charge_category = get_object_or_404(ChargeCategory, id=charge_category_id)
            charge_name = get_object_or_404(Charges, id=charge_name_id)

            # Calculate charges
            standard_charge = Decimal(charge_name.standard_charge)
            discount_percentage = Decimal(request.POST.get("discount", "0").strip() or "0")
            tax_percentage = Decimal(request.POST.get("tax", "0").strip() or "0")

            tax_amount = (standard_charge * tax_percentage) / 100
            discount_amount = (standard_charge * discount_percentage) / 100
            net_amount = (standard_charge + tax_amount) - discount_amount

            payment_amount = Decimal(payment_amount_input) if payment_amount_input else net_amount
            balance_amount = net_amount - payment_amount

            with transaction.atomic():  # Ensures all database changes are done safely
                # Create or update the ambulance call
                if call_id:
                    ambulance_call = get_object_or_404(AmbulanceCall, id=call_id)
                    message = ""
                else:
                    ambulance_call = AmbulanceCall()
                    message = ""

                ambulance_call.patient = patient
                ambulance_call.ambulance = ambulance
                ambulance_call.vehicle_model = ambulance.vehicle_model
                ambulance_call.driver_name = ambulance.driver_name
                ambulance_call.charge_category = charge_category.name
                ambulance_call.charge_name = charge_name.charge_name
                ambulance_call.standard_charge = standard_charge
                ambulance_call.total = standard_charge
                ambulance_call.discount = discount_amount
                ambulance_call.tax = tax_amount
                ambulance_call.net_amount = net_amount
                ambulance_call.payment_mode = payment_mode
                ambulance_call.payment_amount = payment_amount
                ambulance_call.balance_amount = balance_amount
                ambulance_call.date = call_date
                ambulance_call.note = note
                ambulance_call.save()

                AmbulanceCallPayment.objects.create(
                    ambulance_call=ambulance_call,
                    date=call_date,
                    amount=payment_amount,
                    payment_mode=payment_mode,
                    note=note,
                )

            messages.success(request, message)
            return redirect('add_ambulance_call')

        except Exception as e:
            print(" Error Saving Data:", e)
            messages.error(request, f"Error: {str(e)}")
            return redirect('add_ambulance_call')

    else:
        # Fetch necessary data for form and transaction table
        patients = PatientDetails.objects.filter(is_active=True).values('id', 'name', 'custom_patient_id')
        ambulances = Ambulance.objects.all().values('id', 'vehicle_no', 'vehicle_model', 'driver_name')
        charge_category = ChargeCategory.objects.all().values('id', 'name')
        charges = Charges.objects.all().values('id', 'charge_name', 'standard_charge')

        # Prefetch payment details for all ambulance calls
        ambulance_calls = AmbulanceCall.objects.prefetch_related(
            Prefetch('ambulancecallpayment_set', queryset=AmbulanceCallPayment.objects.order_by('-date'))
        ).order_by("-id")

        context = {
            'patients': patients,
            'ambulances': ambulances,
            'charge_category': charge_category,
            'charges': charges,
            'ambulance_calls': ambulance_calls,
            'base_template': base_template,
            'role': role_name,
        }
        return render(request, 'ambulance_requests.html', context)


def get_charge_name(request):
    charge_category_id = request.GET.get('charge_category_id')
    charges = Charges.objects.filter(charge_category_id=charge_category_id).values('id', 'charge_name', 'standard_charge', 'tax_percentage')

    return JsonResponse(list(charges), safe=False)


def gets_charge_categories(request):
    try:
        # Get all charge types where Ambulance is checked
        selected_charge_types = ChargeType.objects.filter(ambulance=True).values_list('charge_type', flat=True)

       
        categories = ChargeCategory.objects.filter(charge_type__charge_type__in=selected_charge_types).values('id', 'name')

        return JsonResponse(list(categories), safe=False)
    except ChargeType.DoesNotExist:
        return JsonResponse([], safe=False) 

def get_tpas(request):
    tpas = Tpa.objects.values("id", "name")
    return JsonResponse(list(tpas), safe=False)
    
def get_patients(request):
    patients = PatientDetails.objects.filter(is_active=True).values('id', 'name', 'custom_patient_id')
    return JsonResponse(list(patients), safe=False)

def get_ambulances(request):
    ambulances = list(Ambulance.objects.values('id', 'vehicle_no', 'vehicle_model', 'driver_name'))
    return JsonResponse(ambulances, safe=False)

from django.shortcuts import render, redirect
from django.contrib import messages
from datetime import datetime, date
import uuid
from .models import PatientDetails

def create_unique_patient_id():
    """Generates a unique sequential Patient ID (e.g., PA0001, PA0002)."""
    last_patient = PatientDetails.objects.order_by('-id').first()
    if last_patient and last_patient.custom_patient_id:
        try:
            last_id_number = int(last_patient.custom_patient_id[2:])  # Extract number
            new_id = f"PA{last_id_number + 1:04d}"  # Format as PAxxxx
        except ValueError:
            new_id = "PA0001"  # Fallback if format is wrong
    else:
        new_id = "PA0001"  # First patient case

    return new_id
    
def save_patient(request):
    if request.method == "POST":
        try:
            print("Received Data:", request.POST)
            print("Received Files:", request.FILES)

            name = request.POST.get('name', '').strip()
            date_of_birth = request.POST.get('date_of_birth', '').strip()
            national_id = request.POST.get('national_id', '').strip()
            guardian_name = request.POST.get('guardian_name', '').strip()
            gender = request.POST.get('gender', '').strip()
            blood_group = request.POST.get('blood_group', '').strip()
            marital_status = request.POST.get('marital_status', '').strip()
            phone_number = request.POST.get('phone_number', '').strip()
            alternative_number = request.POST.get('alternative_number', '').strip()
            email = request.POST.get('email', '').strip()
            address = request.POST.get('address', '').strip()
            remarks = request.POST.get('remarks', '').strip()
            allergies = request.POST.get('allergies', '').strip()
            tpa = request.POST.get('tpa', '').strip()
            tpa_id = request.POST.get('tpa_id', '').strip()
            tpa_validity = request.POST.get('tpa_validity', '').strip()

            # Get the uploaded patient photo
            photo = request.FILES.get('documents', None)  # Ensure 'documents' matches input name

            # Validate National ID to prevent duplicates
            if national_id and PatientDetails.objects.filter(national_id=national_id).exists():
                messages.error(request, "National ID already exists. Please enter a unique one.")
                return redirect('ambulance_requests')

            # Convert date safely (avoid empty string error)
            if date_of_birth:
                try:
                    date_of_birth = datetime.strptime(date_of_birth, "%Y-%m-%d").date()
                except ValueError:
                    messages.error(request, "Invalid date format. Please use YYYY-MM-DD.")
                    return redirect('ambulance_requests')
            else:
                date_of_birth = None  # Set None if empty

            # Calculate Age (Only if date_of_birth is provided)
            age = str((date.today() - date_of_birth).days // 365) if date_of_birth else ""

            # Generate Unique Patient ID
            custom_patient_id = create_unique_patient_id()

            # Create & save the patient
            patient = PatientDetails(
                custom_patient_id=custom_patient_id,
                name=name,
                date_of_birth=date_of_birth,
                age=age,
                national_id=national_id,
                guardian_name=guardian_name,
                gender=gender,
                blood_group=blood_group,
                marital_status=marital_status,
                phone_number=phone_number,
                alternative_number=alternative_number,
                email=email,
                address=address,
                remarks=remarks,
                allergies=allergies,
                tpa=tpa,
                tpa_id=tpa_id,
                tpa_validity=tpa_validity,
                photo=photo,  # Save the uploaded photo
                is_active=True
            )
            patient.save()

           
            return redirect('ambulance_requests')

        except Exception as e:
            print("Error Saving Patient:", e)
            messages.error(request, f"Error saving patient: {str(e)}")

    return render(request, 'ambulance_requests.html')

from datetime import datetime
def add_payment(request):
    if request.method == 'POST':
        ambulance_call_id = request.POST.get('ambulance_call_id')
        payment_date = request.POST.get('payment_date') 
        payment_mode = request.POST.get('payment_mode')
        payment_amount = request.POST.get('payment_amount')
        payment_note = request.POST.get('payment_note', '')

        # Additional payment fields
        cheque_number = request.POST.get('cheque_number', '')
        cheque_date = request.POST.get('cheque_date', None)
        cheque_attachment = request.FILES.get('cheque_attachment', None)

        bank_account_number = request.POST.get('bank_account_number', '')
        ifsc_code = request.POST.get('ifsc_code', '')
        branch_name = request.POST.get('branch_name', '')

        upi_transaction_id = request.POST.get('upi_transaction_id', '')

        online_transaction_id = request.POST.get('online_transaction_id', '')
        payment_gateway = request.POST.get('payment_gateway', '')

        other_payment_note = request.POST.get('other_payment_note', '')

        ambulance_call = get_object_or_404(AmbulanceCall, id=ambulance_call_id)

      
        selected_date = datetime.strptime(payment_date, "%Y-%m-%d")  
        current_time = datetime.now().time()
        payment_datetime = datetime.combine(selected_date, current_time)

        new_payment = AmbulanceCallPayment.objects.create(
            ambulance_call=ambulance_call,
            date=payment_datetime,
            amount=payment_amount,
            payment_mode=payment_mode,
            note=payment_note,
            cheque_number=cheque_number if payment_mode == "Cheque" else None,
            cheque_date=cheque_date if payment_mode == "Cheque" else None,
            cheque_attachment=cheque_attachment if payment_mode == "Cheque" else None,
            bank_account_number=bank_account_number if payment_mode == "Bank" else None,
            ifsc_code=ifsc_code if payment_mode == "Bank" else None,
            branch_name=branch_name if payment_mode == "Bank" else None,
            upi_transaction_id=upi_transaction_id if payment_mode == "UPI" else None,
            online_transaction_id=online_transaction_id if payment_mode == "Online" else None,
            payment_gateway=payment_gateway if payment_mode == "Online" else None,
            other_payment_note=other_payment_note if payment_mode == "Other" else None
        )

        return redirect(request.META.get('HTTP_REFERER', 'some_default_view'))

    return redirect('add_payment')

def patient(request):
    # Get the user's role from the session
    user_role = request.session.get('role', None)

    # Map user roles to base templates
    role_template_map = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Admin': 'dashboard_admin.html',
        'Doctor': 'dashboard_doctor.html',
        'Accountant': 'dashboard_accountant.html',
    }

    base_template = role_template_map.get(user_role, 'index.html')

    # Get search and filter parameters
    search_query = request.GET.get('search', '').strip()
    gender_filter = request.GET.get('gender', '').strip()
    blood_group_filter = request.GET.get('blood_group', '').strip()
    age_filter = request.GET.get('age', '').strip()

    # Sorting parameters (NEW)
    sort_by = request.GET.get('sort_by', 'created_at')  # Default sorting field
    order = request.GET.get('order', 'desc')  # Default order is descending

    tpa_list = Tpa.objects.all()  # Fetch all TPA records
    # Start with a base queryset
    patients = PatientDetails.objects.all()

    # Apply search filter
    if search_query:
        patients = patients.filter(
            Q(name__icontains=search_query) |
            Q(guardian_name__icontains=search_query) |
            Q(phone_number__icontains=search_query) |
            Q(address__icontains=search_query)
        )

    # Apply additional filters
    if gender_filter:
        patients = patients.filter(gender=gender_filter)
    if blood_group_filter:
        patients = patients.filter(blood_group=blood_group_filter)
    if age_filter.isdigit():
        patients = patients.filter(age=age_filter)

    # **Allowed fields for sorting** to prevent security risks (SQL injection prevention)
    allowed_sort_fields = ['name', 'age', 'gender', 'phone_number', 'guardian_name', 'address', 'dead', 'created_at']
    if sort_by not in allowed_sort_fields:
        sort_by = 'created_at'  # Default sorting

    # Apply sorting
    if order == 'desc':
        sort_by = f'-{sort_by}'  # Add '-' for descending order

    patients = patients.order_by(sort_by)

    # Pagination
    paginator = Paginator(patients, 10)
    page_number = request.GET.get('page', '1')

    try:
        page_obj = paginator.get_page(int(page_number))
    except (ValueError, TypeError):
        page_obj = paginator.get_page(1)

    # Handle selected patient for modal view (AJAX)
    patient_id = request.GET.get('patient_id')
    patient_to_edit = None

    if patient_id and patient_id.isdigit():
        patient_to_edit = PatientDetails.objects.filter(id=int(patient_id)).first()

        if patient_to_edit:
            # Return patient details as JSON if it's an AJAX request
            patient_data = {
                'id': patient_to_edit.id,
                'name': patient_to_edit.name,
                'guardian_name': patient_to_edit.guardian_name,
                'gender': patient_to_edit.gender,
                'blood_group': patient_to_edit.blood_group,
                'age': patient_to_edit.age,
                'phone_number': patient_to_edit.phone_number,
                'email': patient_to_edit.email,
                'address': patient_to_edit.address,
                'barcode': patient_to_edit.barcode,
                'allergies': patient_to_edit.allergies,
                'remarks': patient_to_edit.remarks,
                'tpa': patient_to_edit.tpa,
                'tpa_id': patient_to_edit.tpa_id,
                'tpa_validity': patient_to_edit.tpa_validity,
                'national_id': patient_to_edit.national_id,
                'alternative_number': patient_to_edit.alternative_number,
                'photo': patient_to_edit.photo.url if patient_to_edit.photo else None,
            }
            return JsonResponse({'patient': patient_data})

    # Fetch all records from the Opd and IPD tables
    visit_records = Opd.objects.all()
    ipd_records = IPD.objects.all()

    # Fetch Pharmacy, Pathology, and Radiology records
    pharmacy_records = OPD_Prescription_Medicines.objects.all()  # Assuming this is the pharmacy model
    pathology_records = PathologyTestBill.objects.all()
    radiology_records = RadiologyTestBill.objects.all()

    # Default case for rendering the patient list page
    context = {
        'patients': page_obj.object_list,
        'page_obj': page_obj,
        'search_query': search_query,
        'gender_filter': gender_filter,
        'blood_group_filter': blood_group_filter,
        'age_filter': age_filter,
        'sort_by': sort_by,
        'order': order,
        'base_template': base_template,
        'tpa_list': tpa_list,  # Pass the TPA list to the template
        'visit_records': visit_records,  # Pass all Opd records to the template
        'ipd_records': ipd_records,
        'pharmacy_records': pharmacy_records,  # Pass pharmacy records
        'pathology_records': pathology_records,  # Pass pathology records
        'radiology_records': radiology_records,  # Pass radiology records
    }
    return render(request, "patient.html", context)


def import_patient_data(request):
    if request.method == 'POST':
        try:
            # Parse the incoming JSON data
            data = json.loads(request.body)

            # Ensure data is a list of patient records
            if not isinstance(data, list):
                return JsonResponse({'error': 'Invalid data format, expected a list of patients.'}, status=400)

            # Iterate over the imported patient data and save to the database
            for patient in data:
                # Ensure each patient has the required fields
                required_fields = ['name', 'age', 'gender', 'guardian_name', 'blood_group', 'marital_status',
                                    'phone_number', 'email', 'address', 'allergies', 'remarks', 'dead']

                for field in required_fields:
                    if field not in patient:
                        return JsonResponse({'error': f'Missing required field: {field}'}, status=400)

                # Create or update patient record in the database
                PatientDetails.objects.create(
                    name=patient['name'],
                    age=patient['age'],
                    gender=patient['gender'],
                    guardian_name=patient['guardian_name'],
                    blood_group=patient['blood_group'],
                    marital_status=patient['marital_status'],
                    phone_number=patient['phone_number'],
                    email=patient['email'],
                    address=patient['address'],
                    allergies=patient['allergies'],
                    remarks=patient['remarks'],
                    dead=patient['dead']
                )

            # Return a success message
            return JsonResponse({'message': 'Patients imported successfully'}, status=200)

        except json.JSONDecodeError:
            # Handle JSON parsing error
            return JsonResponse({'error': 'Invalid JSON format'}, status=400)

        except Exception as e:
            # Catch any other exceptions
            return JsonResponse({'error': str(e)}, status=500)
    
def add_patient(request):
    if request.method == "POST":
        try:
            print("Received POST data:", request.POST)

            name = request.POST.get("name", "").strip()
            phone_number = request.POST.get("phone_number", "").strip()
            email = request.POST.get("email", "").strip() or None
            date_of_birth = request.POST.get("date_of_birth", "").strip()

            # Check if username already exists
            if Patient.objects.filter(username=name).exists():
                messages.error(request, "Username already exists. Please choose a different name.")
                return redirect("add_patient")

            # Check if email already exists (if provided)
            if email and Patient.objects.filter(email=email).exists():
                messages.error(request, "Email already exists. Please use a different email.")
                return redirect("add_patient")
            
            if date_of_birth:
                try:
                    date_of_birth = datetime.strptime(date_of_birth, "%Y-%m-%d").date()
                    today = date.today()
                    years = today.year - date_of_birth.year - ((today.month, today.day) < (date_of_birth.month, date_of_birth.day))
                    months = today.month - date_of_birth.month - (today.day < date_of_birth.day)
                    if months < 0:
                        months += 12
                    days = (today - date_of_birth.replace(year=today.year)).days
                    if days < 0:
                        days += (date(today.year, today.month, 1) - date(today.year - 1, today.month, 1)).days
                    age = f"{years} Years, {months} Months, {days} Days"
                except ValueError:
                    messages.error(request, "Invalid Date of Birth format. Use YYYY-MM-DD.")
                    return redirect("add_patient")
            else:
                date_of_birth = None
                age = None

            gender = request.POST.get("gender", "").strip()
            address = request.POST.get("address", "").strip()
            guardian_name = request.POST.get("guardian_name", "").strip()
            blood_group = request.POST.get("blood_group", "").strip()
            marital_status = request.POST.get("marital_status", "").strip()
            barcode = request.POST.get("barcode", "").strip()
            remarks = request.POST.get("remarks", "").strip()
            allergies = request.POST.get("allergies", "").strip()
            tpa_id = request.POST.get("tpa", "").strip()
            tpa_other = request.POST.get("tpa_other", "").strip()
            tpa_validity = request.POST.get("tpa_validity", "").strip()
            national_id = request.POST.get("national_id", "").strip()
            alternative_number = request.POST.get("alternative_number", "").strip()
            photo = request.FILES.get("photo", None)

            if tpa_id and tpa_id != "Others":
                try:
                    tpa_obj = Tpa.objects.get(id=tpa_id)
                    tpa = tpa_obj.name
                except Tpa.DoesNotExist:
                    messages.error(request, "Selected TPA does not exist.")
                    return redirect("add_patient")
            else:
                tpa = tpa_other

            if not name or not phone_number or not date_of_birth or not gender:
                messages.error(request, "Name, Phone Number, Date of Birth, and Gender are required.")
                return redirect("add_patient")

            patient_role = Role.objects.get(name="Patient")

            patient = Patient.objects.create(
                username=name,
                phone_number=phone_number,
                email=email,
                role=patient_role
            )

            # Generate a unique custom_patient_id
            custom_patient_id = generate_add_patient_id()

            PatientDetails.objects.create(
                patient=patient,
                name=name,
                guardian_name=guardian_name,
                gender=gender,
                date_of_birth=date_of_birth,  
                age=age,  
                blood_group=blood_group,
                marital_status=marital_status,
                phone_number=phone_number,
                email=email,
                address=address,
                barcode=barcode,
                remarks=remarks,
                allergies=allergies,
                tpa=tpa,
                tpa_id=tpa_id if tpa_id != "Others" else None,
                tpa_validity=tpa_validity,
                national_id=national_id,
                alternative_number=alternative_number,
                photo=photo,
                custom_patient_id=custom_patient_id  # Assigning generated ID
                )

            messages.success(request, f"Patient added successfully! Patient ID: {custom_patient_id}")
            return redirect("patient")

        except Exception as e:
            print(f"Unexpected error: {str(e)}")
            messages.error(request, f"An unexpected error occurred: {str(e)}")
            return redirect("add_patient")

    roles = Role.objects.all()
    return redirect("patient")

def generate_add_patient_id():
    """Generate a unique patient ID in the format PA0001, PA0002..."""
    last_patient = PatientDetails.objects.aggregate(last_id=Max('custom_patient_id'))
    last_id = last_patient['last_id']

    if last_id:
        # Validate the last_id format (ensure it starts with 'PA' followed by numbers)
        match = re.match(r'^PA(\d+)$', last_id)
        if match:
            last_number = int(match.group(1))  # Extract numeric part
            new_number = last_number + 1
        else:
            # If last_id is corrupted, start fresh
            new_number = 1
    else:
        new_number = 1  # Start from PA0001 if no patients exist

    return f"PA{new_number:04d}"  # Format as PA0001, PA0002...
    
def validate_field(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        field = data.get('field')
        value = data.get('value')

        if field == 'name':
            # Example: Check if name is empty
            if not value.strip():
                return JsonResponse({'is_valid': False, 'error_message': 'Name is required.'})
            return JsonResponse({'is_valid': True, 'error_message': ''})

        elif field == 'phone_number':
            # Example: Check if phone number is valid
            if not value.isdigit() or len(value) != 10:
                return JsonResponse({'is_valid': False, 'error_message': 'Invalid phone number.'})
            return JsonResponse({'is_valid': True, 'error_message': ''})

        elif field == 'national_id':
            # Example: Check if national ID is empty
            if not value.strip():
                return JsonResponse({'is_valid': False, 'error_message': 'National ID is required.'})
            return JsonResponse({'is_valid': True, 'error_message': ''})

        # Add more validations as needed for other fields
        return JsonResponse({'is_valid': True, 'error_message': ''})
    

def disabled_patient_list(request):
    user_role = request.session.get('role', None)  # Adjust this if roles are stored differently
    
    # Determine the base template based on the user's role
    role_templates = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Admin': 'dashboard_admin.html',
        'Doctor': 'dashboard_doctor.html',
        'Accountant': 'dashboard_accountant.html'
    }
    base_template = role_templates.get(user_role, 'index.html')
    
    # Fetch all patients where `is_active` is False
    disabled_patients = PatientDetails.objects.filter(is_active=False)
    tpa_list = Tpa.objects.all()  # Fetch all TPA records
    # Pagination setup
    paginator = Paginator(disabled_patients, 10)  # Show 10 patients per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Handle selected patient for modal view (for AJAX)
    patient_id = request.GET.get('patient_id')
    patient_to_edit = None

    if patient_id and patient_id.isdigit():
        patient_to_edit = PatientDetails.objects.filter(id=int(patient_id)).first()

        if patient_to_edit:
            # Return patient details as JSON if it's an AJAX request
            patient_data = {
                'id': patient_to_edit.id,
                'name': patient_to_edit.name,
                'guardian_name': patient_to_edit.guardian_name,
                'gender': patient_to_edit.gender,
                'blood_group': patient_to_edit.blood_group,
                'age': patient_to_edit.age,
                'phone_number': patient_to_edit.phone_number,
                'email': patient_to_edit.email,
                'address': patient_to_edit.address,
                'barcode': patient_to_edit.barcode,
                'allergies': patient_to_edit.allergies,
                'remarks': patient_to_edit.remarks,
                'tpa': patient_to_edit.tpa,
                'tpa_id': patient_to_edit.tpa_id,
                'tpa_validity': patient_to_edit.tpa_validity,
                'national_id': patient_to_edit.national_id,
                'alternative_number': patient_to_edit.alternative_number,
                'photo': patient_to_edit.photo.url if patient_to_edit.photo else None,
                
            }
            return JsonResponse({'patient': patient_data})
    
    context = {
        'page_obj': page_obj,  # Pass the paginated object
        'base_template': base_template,
        'tpa_list': tpa_list,  # Pass the TPA list to the template
    }
    return render(request, 'disabled_patient_list.html', context)


@csrf_exempt
def disable_patient(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            patient_id = data.get("patient_id")

            # Validate patient_id
            if not patient_id or not str(patient_id).isdigit():
                return JsonResponse({"status": "error", "message": "Invalid patient ID."})

            # Fetch the patient using the patient_id
            patient = PatientDetails.objects.filter(id=int(patient_id)).first()
            if patient:
                patient.is_active = False  # Set is_active to False
                patient.save()
                return JsonResponse({"status": "success", "message": "Patient disabled successfully."})
            else:
                return JsonResponse({"status": "error", "message": "Patient not found."})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})

    return JsonResponse({"status": "error", "message": "Invalid request."})

@csrf_exempt
def enable_patient(request):
    if request.method == "POST":
        patient = PatientDetails.objects.filter(is_active=False).first()  # Get the first inactive patient
        if patient:
            patient.is_active = True
            patient.save()
    return redirect('patient')

def view_patient_details(request, patient_id):
    patient = PatientDetails.objects.get(id=patient_id)
    

    context = {
        'patient': patient,
        
    }
    return render(request, 'patient_details.html', context)


def edit_patientdetails(request):
    if request.method == "POST":
        try:
            patient_id = request.POST.get("edit_patient_id")
            if not patient_id:
                return JsonResponse({"success": False, "error": "Patient ID is missing."}, status=400)

            try:
                patient = PatientDetails.objects.get(id=patient_id)
            except PatientDetails.DoesNotExist:
                return JsonResponse({"success": False, "error": "Patient not found."}, status=404)

            # Update patient details
            patient.name = request.POST.get("edit_name", patient.name)
            patient.guardian_name = request.POST.get("edit_guardian_name", patient.guardian_name)
            patient.gender = request.POST.get("edit_gender", patient.gender)

           # Handle Date of Birth and Calculate Age
            date_of_birth = request.POST.get("edit_date_of_birth", "").strip()
            if date_of_birth:
                try:
                    date_of_birth = datetime.datetime.strptime(date_of_birth, "%Y-%m-%d").date()
                    today = datetime.date.today()

                    # Calculate age in years, months, and days
                    years = today.year - date_of_birth.year - ((today.month, today.day) < (date_of_birth.month, date_of_birth.day))
                    months = today.month - date_of_birth.month - (today.day < date_of_birth.day)
                    if months < 0:
                        months += 12

                    days = (today - date_of_birth.replace(year=today.year)).days
                    if days < 0:
                        days += (datetime.date(today.year, today.month, 1) - datetime.date(today.year - 1, today.month, 1)).days

                    patient.date_of_birth = date_of_birth
                    patient.age = f"{years} Years, {months} Months, {days} Days"

                except ValueError:
                    return JsonResponse({"success": False, "error": "Invalid Date of Birth format."}, status=400)
                
            patient.blood_group = request.POST.get("edit_blood_group", patient.blood_group)
            patient.marital_status = request.POST.get("edit_marital_status", patient.marital_status)
            patient.phone_number = request.POST.get("edit_phone_number", patient.phone_number)
            patient.email = request.POST.get("edit_email", patient.email)
            patient.address = request.POST.get("edit_address", patient.address)
            patient.remarks = request.POST.get("edit_remarks", patient.remarks)
            patient.allergies = request.POST.get("edit_allergies", patient.allergies)

            # Handle TPA Selection
            tpa_name = request.POST.get("edit_tpa", "").strip()
            if tpa_name:
                try:
                    tpa_obj = Tpa.objects.get(name=tpa_name)
                    patient.tpa = tpa_obj.name  # Store as name
                    patient.tpa_id = str(tpa_obj.id)  # Store ID as a string
                except Tpa.DoesNotExist:
                    return JsonResponse({"success": False, "error": "Selected TPA does not exist."}, status=400)
            else:
                patient.tpa = ""  # Ensure empty string if no TPA is selected
                patient.tpa_id = ""

            # Handle TPA Validity
            tpa_validity = request.POST.get("edit_tpa_validity", "").strip()
            if tpa_validity:
                try:
                    patient.tpa_validity = datetime.datetime.strptime(tpa_validity, "%Y-%m-%d").date()
                except ValueError:
                    return JsonResponse({"success": False, "error": "Invalid TPA Validity format."}, status=400)

            patient.national_id = request.POST.get("edit_national_id", patient.national_id)
            patient.alternative_number = request.POST.get("edit_alternativenumber", patient.alternative_number)

            # Handle Photo Upload or Removal
            if request.POST.get("remove_photo") == "1":
                if patient.photo:
                    patient.photo.delete()
                patient.photo = None

            elif "photo" in request.FILES:
                uploaded_photo = request.FILES["photo"]
                if uploaded_photo.content_type.startswith("image"):
                    patient.photo = uploaded_photo
                else:
                    return JsonResponse({"success": False, "error": "Invalid file type. Upload an image."}, status=400)

            patient.save()
            return JsonResponse({"success": True, "message": "Patient details updated successfully!"})

        except Exception as e:
            logger.error(f"Error editing patient: {str(e)}")
            return JsonResponse({"success": False, "error": "An error occurred while updating patient details."}, status=500)

    return JsonResponse({"success": False, "error": "Invalid request method."}, status=405)


def get_patient_details(request, patient_id):
    try:
        patient = PatientDetails.objects.get(id=patient_id)

        data = {
            "edit_id": patient.id,
            "edit_name": patient.name,
            "edit_guardian_name": patient.guardian_name,
            "edit_gender": patient.gender,
            "edit_date_of_birth": patient.date_of_birth.strftime("%Y-%m-%d") if patient.date_of_birth else "",
            "edit_age": patient.age,
            "edit_blood_group": patient.blood_group,
            "edit_marital_status": patient.marital_status,
            "edit_phone_number": patient.phone_number,
            "edit_email": patient.email,
            "edit_address": patient.address,
            "edit_remarks": patient.remarks,
            "edit_allergies": patient.allergies,
            "edit_tpa": patient.tpa,  # ✅ Stored as name
            "edit_tpa_id": patient.tpa_id,  # ✅ Stored as ID
            "edit_tpa_validity": patient.tpa_validity.strftime("%Y-%m-%d") if patient.tpa_validity else "",
            "edit_national_id": patient.national_id,
            "edit_alternativenumber": patient.alternative_number,
            "edit_photo": patient.photo.url if patient.photo and hasattr(patient.photo, 'url') else "",
        }

        print("Debug - Patient Data Sent to Frontend:", data)  # ✅ Debugging
        return JsonResponse(data)

    except PatientDetails.DoesNotExist:
        return JsonResponse({"error": "Patient not found"}, status=404)
    
    
def delete_selected_patients(request):
    if request.method == 'POST':
        patient_detail_ids = request.POST.getlist('patient_ids')

        if not patient_detail_ids:
            messages.error(request, 'No patients selected.')
            return redirect('patient')  # Replace with the correct view name

        # Get patient IDs from PatientDetails
        patient_ids = PatientDetails.objects.filter(id__in=patient_detail_ids).values_list('patient_id', flat=True)

        # Delete PatientDetails first to avoid foreign key constraint issues
        deleted_count, _ = PatientDetails.objects.filter(id__in=patient_detail_ids).delete()

        # Delete corresponding Patient records if they no longer have related PatientDetails
        Patient.objects.filter(id__in=patient_ids).delete()

        if deleted_count > 0:
            messages.success(request, 'Selected patients deleted successfully.')
        else:
            messages.error(request, 'No valid patients found to delete.')

        return redirect('patient')  # Redirect back to the patient list

    return redirect('patient')  # Default redirect if method is not POST

def disable_patient_detail(request, patient_id):
    patient = get_object_or_404(PatientDetails, id=patient_id)

    data = {
        "success": True,
        "patient": {
            "name": patient.name,
            "phone_number": patient.phone_number,
            "email": patient.email,
            "date_of_birth": patient.date_of_birth.strftime("%Y-%m-%d"),
            "gender": patient.gender,
            "address": patient.address,
            "guardian_name": patient.guardian_name,
            "blood_group": patient.blood_group,
            "marital_status": patient.marital_status,
            "barcode": patient.barcode,
            "remarks": patient.remarks,
            "allergies": patient.allergies,
            "tpa": patient.tpa,
            "tpa_id": patient.tpa_id,
            "tpa_validity": patient.tpa_validity,
            "national_id": patient.national_id,
            "alternative_number": patient.alternative_number,
            "dead": patient.dead,
            "age": patient.age,
            "photo": patient.photo.url if patient.photo else None
        }
    }
    return JsonResponse(data)


def disable_edit_patient(request, patient_id):
    patient = get_object_or_404(PatientDetails, id=patient_id)
    
    if request.method == "POST":
        # Handle POST request for editing patient details
        # Example: Update patient fields directly
        patient.name = request.POST.get('name')
        patient.age = request.POST.get('age')
        # Add other fields as needed
        patient.save()
        return redirect("patient_list")  # Redirect after successful edit

    # If not a POST request, redirect to the patient list or another page
    return redirect("patient_list")


def disable_edit_patientdetails(request):
    if request.method == "POST":
        patient_id = request.POST.get("edit_patient_id")
        
        try:
            patient = PatientDetails.objects.get(id=patient_id)
        except PatientDetails.DoesNotExist:
            messages.error(request, "Patient not found.")
            return redirect("patient")

        # ✅ Update patient details
        patient.name = request.POST.get("edit_name", patient.name)
        patient.guardian_name = request.POST.get("edit_guardian_name", patient.guardian_name)
        patient.gender = request.POST.get("edit_gender", patient.gender)
        patient.date_of_birth = request.POST.get("edit_date_of_birth", patient.date_of_birth)
        patient.age = request.POST.get("edit_age", patient.age)
        patient.blood_group = request.POST.get("edit_blood_group", patient.blood_group)
        patient.marital_status = request.POST.get("edit_marital_status", patient.marital_status)
        patient.phone_number = request.POST.get("edit_phone_number", patient.phone_number)
        patient.email = request.POST.get("edit_email", patient.email)
        patient.address = request.POST.get("edit_address", patient.address)
        patient.barcode = request.POST.get("edit_barcode", patient.barcode)
        patient.remarks = request.POST.get("edit_remarks", patient.remarks)
        patient.allergies = request.POST.get("edit_allergies", patient.allergies)
        patient.tpa = request.POST.get("edit_tpa", patient.tpa)
        patient.tpa_id = request.POST.get("edit_tpa_id", patient.tpa_id)
        patient.tpa_validity = request.POST.get("edit_tpa_validity", patient.tpa_validity)
        patient.national_id = request.POST.get("edit_national_id", patient.national_id)
        
        # ✅ Handle photo upload
        if "edit_photo" in request.FILES:
            patient.photo = request.FILES["edit_photo"]

        patient.save()
        messages.success(request, "Patient details updated successfully!")
        return redirect("patient")  # Adjust this to the appropriate view
    
    messages.error(request, "Invalid request.")
    return redirect("patient")

def disable_get_patient_details(request, patient_id):
    try:
        patient = PatientDetails.objects.get(id=patient_id)

        data = {
            "edit_id": patient.id,
            "edit_name": patient.name,           
            "edit_guardian_name": patient.guardian_name,
            "edit_gender": patient.gender,
            "edit_date_of_birth": patient.date_of_birth.strftime("%Y-%m-%d") if patient.date_of_birth else "",
            "edit_age": patient.age,
            "edit_blood_group": patient.blood_group,
            "edit_marital_status": patient.marital_status,
            "edit_phone_number": patient.phone_number,
            "edit_email": patient.email,
            "edit_address": patient.address,
            "edit_barcode": patient.barcode,
            "edit_remarks": patient.remarks,
            "edit_allergies": patient.allergies,
            "edit_tpa": patient.tpa,
            "edit_tpa_id": patient.tpa_id,
            "edit_tpa_validity": patient.tpa_validity.strftime("%Y-%m-%d") if patient.tpa_validity else "",
            "edit_national_id": patient.national_id,
        }
        return JsonResponse(data)
    except PatientDetails.DoesNotExist:
        return JsonResponse({"error": "Patient not found"}, status=404)
    

@csrf_exempt  # Only for testing, use proper CSRF handling in production
def delete_patient(request, patient_id):
    if request.method == "DELETE":
        try:
            patient = PatientDetails.objects.get(id=patient_id)
            patient.is_active = True  # Deactivate instead of deleting
            patient.save()
            return JsonResponse({"success": True})
        except PatientDetails.DoesNotExist:
            return JsonResponse({"success": False, "error": "Patient not found"}, status=404)
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=500)

    # Always return JSON even for invalid request methods
    return JsonResponse({"success": False, "error": "Invalid request method"}, status=400)


def opd(request):
    per_page = request.GET.get('per_page', 5)  # Default to 50 if not provided
    try:
        per_page = int(per_page) if per_page != "all" else Opd.objects.count()
    except ValueError:
        per_page = 5 # Fallback if an invalid value is received

    opd_list = Opd.objects.all().order_by('-id')  # Get all OPD records
    paginator = Paginator(opd_list, per_page)  # Dynamic per_page pagination
    page_number = request.GET.get('page')
    opd = paginator.get_page(page_number)

    prescription = printOPDprescription.objects.last()
    user_role = request.session.get('role', '')
    
    role_templates = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Admin': 'dashboard_admin.html',
        'Doctor': 'dashboard_doctor.html',
        'Head Nurse': 'dashboard_headnurse.html',
        'Nurse': 'dashboard_nurse.html',
        'Receptionist': 'dashboard_receptionist.html',
        'Billing': 'dashboard_billing.html'
    }
    
    base_template = role_templates.get(user_role, 'index.html')

    return render(request, 'opd.html', {
        'base_template': base_template,
        'opd': opd,
        'prescription': prescription,
        'per_page': per_page,
    })

def get_decimal(value):
    try:
        return Decimal(value) if value else None
    except (TypeError, ValueError):
        return None  # Returns None if conversion fails

def opd_addpatient(request):
    if request.method == "POST":
        
        patient_id = request.POST.get('patient')
        appointment_date = request.POST.get('appointmentDate')
        case_details = request.POST.get('case') or get_next_case_id()  
        casualty = request.POST.get('casualty', 'no')  == "yes"
        old_patient = request.POST.get('oldPatient', 'no')  == "yes"
        reference = request.POST.get('reference')
        consultant_doctor_id = request.POST.get('consultantDoctor')

        # Extract symptom & medical details
        symptom_type_id = request.POST.get('symptomType')
        symptom_title_id = request.POST.get('symptomTitle')
        note = request.POST.get('note')
        allergies = request.POST.get('allergies')
        previous_medical_issues = request.POST.get('previous_medical_issues')

        # Extract charge & billing details
        apply_tpa_value = request.POST.get('applyTPA')  
        apply_tpa = apply_tpa_value == "on"
        charge_category_id = request.POST.get('charge_category')
        charge_id = request.POST.get('charge')
        standard_charge = get_decimal(request.POST.get('standardCharge'))
        applied_charge = get_decimal(request.POST.get('appliedCharge'))
        discount = get_decimal(request.POST.get('discount'))
        tax = get_decimal(request.POST.get('tax'))
        amount = get_decimal(request.POST.get('amount'))

        # Extract payment details
        payment_mode = request.POST.get('paymentMode')
        paid_amount = get_decimal(request.POST.get('paidAmount'))
        live_consultation = request.POST.get('liveConsultation', 'no') == "yes"

        # Initialize additional payment fields
        cheque_number = cheque_date = cheque_file = None
        account_number = ifsc_code = None
        upi_number = None
        other_payment = None

        # Handle different payment modes
        if payment_mode == "cheque":
            cheque_number = request.POST.get('chequeNumber')
            cheque_date = request.POST.get('chequeDate')
            cheque_file = request.FILES.get('chequeFile')
            if cheque_file:
                fs = FileSystemStorage()
                cheque_file = fs.save(cheque_file.name, cheque_file)

        elif payment_mode == "bank_transfer":
            account_number = request.POST.get('accountNumber')
            ifsc_code = request.POST.get('ifscCode')

        elif payment_mode == "upi":
            upi_number = request.POST.get('upiNumber')
        
        elif payment_mode == "other":
            other_payment = request.POST.get('otherPaymentMode')

   
        patient = PatientDetails.objects.filter(custom_patient_id=patient_id).first()
        if not patient:
            messages.error(request, f"Patient with ID {patient_id} does not exist.")
            return redirect('opd_addpatient')
        sympt_type = sym_type.objects.get(symtype=symptom_type_id)
        sympt_title = sym_head.objects.get(sym_head=symptom_title_id)
        doctor = Staff.objects.get(id = consultant_doctor_id)
        charge_category = ChargeCategory.objects.filter(id=charge_category_id).first()
        charge = Charges.objects.filter(id=charge_id).first()
       
        opd = Opd.objects.create(
            patient=patient,
            appointment_date=appointment_date,
            case_details=case_details,
            casualty=casualty,
            old_patient=old_patient,
            reference=reference,
            consultant_doctor=doctor,
            apply_tpa=apply_tpa,
            charge_category=charge_category,
            charge=charge,
            standard_charge=standard_charge,
            applied_charge=applied_charge,
            discount=discount,
            tax=tax,
            amount=amount,
            payment_mode=payment_mode,
            paid_amount=paid_amount,
            live_consultation=live_consultation,
            cheque_number=cheque_number,
            cheque_date=cheque_date,
            cheque_file=cheque_file,
            account_number=account_number,
            ifsc_code=ifsc_code,
            upi_number=upi_number,
            other_payment=other_payment,
            symptom_type=sympt_type,
            symptom_title=sympt_title,
            note=note,
            allergies=allergies,
            previous_medical_issues=previous_medical_issues,
        )
        

        # messages.success(request, "OPD Patient Added successfully!")
        return redirect('opd')  

  
    patients = PatientDetails.objects.all()
    doctors = Staff.objects.filter(role__icontains="doctor")
    tpa_list = Tpa.objects.all()
    symptom_types = sym_type.objects.all()
    symtitle = sym_head.objects.all()
    charge_categories = ChargeCategory.objects.filter(charge_type__opd=1)
    charges = Charges.objects.all()
    opd_bill = printOPDbill.objects.last()  # Adjust query as per your logic
    header_image_url = opd_bill.header_image.url if opd_bill and opd_bill.header_image else None
    next_case_id = get_next_case_id()
    return render(request, 'opd_addpatient.html', {
        'patients': patients,
        'doctors':doctors,
        'tpa_list': tpa_list,
        'symptom_types': symptom_types,
        'sym': symtitle,
        'charge_categories': charge_categories,
        'charges': charges,
        'header_image_url':header_image_url,
        'next_case_id': next_case_id,  
    })

from datetime import datetime 

def add_newpatient(request):
    if request.method == 'POST':
        data = request.POST
        errors = {}
        # Validate DOB
        dob_str = data.get('dob', '').strip()
        dob = None
        age_formatted = None
        if dob_str:
            try:
                dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
                
                # **Check if DOB is in the future**
                today = now().date()
                if dob > today:
                    errors['dob'] = "Date of birth cannot be in the future."

                # Get both numeric and formatted age
                age_in_years, age_formatted = calculate_age(dob)

                # Validate age in years
                if age_in_years < 0 or age_in_years > 150:  # Assuming 150 is the maximum valid age
                    errors['dob'] = "Invalid date of birth."

            except ValueError:
                errors['dob'] = "Invalid date format. Use YYYY-MM-DD."
        else:
            dob = None  # Allow empty DOB

        if PatientDetails.objects.filter(national_id=data.get('nationalID')).exists():
            errors['nationalID'] = "A patient with this national ID already exists. Try Again!"

        if errors:
            for error in errors.values():
                messages.error(request, error)  # Add errors to Django messages
            return redirect('opd_addpatient')

        patient_id = generate_next_patient_id()

        patient_details = PatientDetails(
            custom_patient_id=patient_id,
            name=data['patientName'],
            guardian_name=data['guardianName'],
            gender=data['gender'],
            date_of_birth=dob,
            age=age_formatted,
            blood_group=data['bloodGroup'],
            marital_status=data['maritalStatus'],
            phone_number=data['phone'],
            email=data['email'],
            address=data['address'],
            remarks=data['remarks'],
            allergies=data['allergy'],
            tpa=Tpa.objects.filter(name=data['tpa']).first(),
            tpa_id=data['tpaID'],
            tpa_validity=data['TPAValidity'],
            national_id=data['nationalID'],
            alternative_number=data['alternateNumber'],
            photo=request.FILES['patientPic']
        )
        patient_details.save()
        messages.success(request, "New Patient Added successfully!")
        return redirect('opd_addpatient')

    return render(request, 'opd_addpatient.html')

def calculate_age(dob):
    today = now().date()
    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    if days < 0:
        months -= 1
        previous_month_days = (today.replace(day=1) - timedelta(days=1)).day
        days += previous_month_days

    if months < 0:
        years -= 1
        months += 12

    # Return numeric years + formatted age string as 'YY-MM-DD'
    return years, f"{years:02d}-{months:02d}-{days:02d}"

def search_patient(request):
    query = request.GET.get('query', '')
    patients = PatientDetails.objects.filter(name__icontains=query) | PatientDetails.objects.filter(custom_patient_id__icontains=query)
    
    results = [
        {
            "id": patient.custom_patient_id,
            "custom_patient_id": patient.custom_patient_id, 
            "name": patient.name, 
            "guardian_name": patient.guardian_name,
            "gender": patient.gender,
            "age": patient.age,
            "blood_group": patient.blood_group,
            "marital_status": patient.marital_status,
            "phone": patient.phone_number,
            "email": patient.email,
            "address": patient.address,
            "national_id": patient.national_id,
            "alternative_number": patient.alternative_number,
            "allergies": patient.allergies,
            "remarks": patient.remarks,
            "tpa": patient.tpa,
            "tpa_id": patient.tpa_id,
            "tpa_validity": patient.tpa_validity,
            "photo": patient.photo.url if patient.photo else ""
        }
        for patient in patients
    ]

    return JsonResponse(results, safe=False)

def opd_add_prescription(request,patient_id):
    opd = get_object_or_404(Opd, id=patient_id) 
    if request.method == "POST":
        header_note = request.POST.get("header_note",'').strip()
        finding_category = request.POST.get("finding_category")
        finding_list = request.POST.get("finding_list")
        finding_description = request.POST.get("finding_description",'').strip()
        pathology = request.POST.get("pathology",'').strip()
        radiology = request.POST.get("radiology",'').strip()
        footer_note = request.POST.get("footer_note",'').strip()
        attachment = request.FILES.get("attachment")

            # Extract selected notification recipients
        selected_staff = request.POST.getlist("notification_staff")  # List of selected roles

            # Save prescription
        prescription = OPD_Prescription.objects.create(
            opd=opd,
            header_note=header_note,
            finding_category_id=finding_category if finding_category else None,
            finding_list_id=finding_list if finding_list else None,
            finding_description=finding_description,
            pathology=pathology,
            radiology=radiology,
            footer_note=footer_note,
            attachment=attachment,
            notification_recipients=selected_staff
            )
        

            # Handling multiple medicines (extracting lists from form data)
        medicine_categories = request.POST.getlist("medicine_category[]")
        medicines = request.POST.getlist("medicine[]")
        doses = request.POST.getlist("dose[]")
        intervals = request.POST.getlist("interval[]")
        durations = request.POST.getlist("duration[]")
        instructions = request.POST.getlist("instruction[]")

                # Loop through medicines and save them
        for i in range(len(medicines)):
            if medicines[i]:  # Ensure that a medicine is selected before saving
                OPD_Prescription_Medicines.objects.create(
                    opd_prescription=prescription,  # Link to the OPD_Prescription
                    opd=opd,  # Link to OPD record
                    medicine_category_id=medicine_categories[i] if medicine_categories[i] else None,
                    medicine_id=medicines[i],
                    dose_id=doses[i] if doses[i] else None,
                    interval_id=intervals[i] if intervals[i] else None,
                    duration_id=durations[i] if durations[i] else None,
                    instruction=instructions[i] if instructions[i] else ""
                )
                

        # Move the redirect OUTSIDE the loop
        send_notifications(selected_staff, prescription)
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":  
            # AJAX request (Save & Print)
            return JsonResponse({"success": True})  

        #  Normal form submission (Save & Redirect)
        # messages.success(request, "Prescription Added successfully!")
        return redirect('opd') 
        

    categories=Category.objects.all()
    findings = Finding.objects.all()
    medicine_category=MedicineCategory.objects.all()
    medicine=Medicines.objects.all()
    dosages = MedicineDosage.objects.all()
    interval=DosageInterval.objects.all()
    dose_duration=DosageDuration.objects.all()
    unit=UnitName.objects.all(),
    radiology=RadiologyTest.objects.all()
    pathology=PathologyTest.objects.all()

    return render(request,'opd_add_prescription.html',{
                'categories':categories,
                'findings': findings,
                'medicine_category':medicine_category,
                'medicine':medicine,
                'dosages':dosages,
                'interval':interval,
                'duration':dose_duration,
                'unit':unit,
                'radiology':radiology,
                'pathology':pathology,
                'opd':opd
            })
            
DASHBOARD_MAPPING = {
    "admin": "dashboard_admin",
    "accountant": "dashboard_accountant",
    "doctor": "dashboard_doctor",
    "pharmacist": "dashboard_pharmacist",
    "pathologist": "dashboard_pathologist",
    "radiologist": "dashboard_radiologist",
    "superadmin": "dashboard_superadmin",
    "receptionist": "dashboard_receptionist",
    "nurse": "dashboard_nurse",
}

def send_notifications(selected_staff, prescription):
    """
    Sends notifications to selected roles' dashboards.
    """
    for role in selected_staff:
        role_key = role.lower().strip()  # Normalize role key
        dashboard_key = DASHBOARD_MAPPING.get(role_key)

        if dashboard_key:
            # Retrieve existing notifications, if any
            notification = cache.get(dashboard_key, [])

            # Create the notification message
            notification_message = f"New prescription for {prescription.opd.patient.name} on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

            # Append new notification
            notification.append(notification_message)

            # Store updated notifications in cache for 24 hours
            cache.set(dashboard_key, notification, timeout=86400)  

            print(f"Notification sent to {dashboard_key}: {notification_message}")  # Debugging log

def opd_patient_edit(request, opd_id):
    opd = Opd.objects.get( id=opd_id)  # Fetch the existing OPD record

    if request.method == "POST":
        # Extract updated patient & appointment details
        
        opd.appointment_date = request.POST.get('appointmentDate')
        opd.case_details = request.POST.get('case')
        opd.casualty = request.POST.get('casualty', '0') == "1"  # Convert "1" to True
        opd.old_patient = request.POST.get('oldPatient', '0') == "1" 
        opd.reference = request.POST.get('reference')
        opd.consultant_doctor =get_object_or_404(Staff, id=request.POST.get('consultantDoctor'))

        # Extract symptom & medical details
        opd.symptom_type = get_object_or_404(sym_type, id=request.POST.get('symptomType'))
        opd.symptom_title = get_object_or_404(sym_head, id=request.POST.get('symptomTitle'))
        opd.note = request.POST.get('note')
        opd.allergies = request.POST.get('allergies')
        opd.previous_medical_issues = request.POST.get('previous_medical_issues')

        # Extract charge & billing details
        apply_tpa_value = request.POST.get('applyTPA')  # Get the raw value
        opd.apply_tpa = apply_tpa_value == "on"
      
        opd.charge_category = ChargeCategory.objects.filter(id=request.POST.get('charge_category')).first()
        opd.charge = Charges.objects.filter(id=request.POST.get('charge')).first()
        opd.standard_charge = get_decimal(request.POST.get('standardCharge'))
        opd.applied_charge = get_decimal(request.POST.get('appliedCharge'))
        opd.discount = get_decimal(request.POST.get('discount'))
        opd.tax = get_decimal(request.POST.get('tax'))
        opd.amount = get_decimal(request.POST.get('amount'))

        # Extract payment details
        opd.payment_mode = request.POST.get('paymentMode')
        opd.paid_amount = get_decimal(request.POST.get('paidAmount'))
        opd.live_consultation = request.POST.get('liveConsultation', '0') == "1"

        # Reset additional payment fields
        opd.cheque_number = None
        opd.cheque_date = None
        opd.cheque_file = None
        opd.account_number = None
        opd.ifsc_code = None
        opd.upi_number = None
        opd.other_payment = None

        # Handle different payment modes
        if opd.payment_mode == "cheque":
            opd.cheque_number = request.POST.get('chequeNumber')
            opd.cheque_date = request.POST.get('chequeDate')
            cheque_file = request.FILES.get('chequeFile')
            if cheque_file:
                fs = FileSystemStorage()
                opd.cheque_file = fs.save(cheque_file.name, cheque_file)

        elif opd.payment_mode == "bank_transfer":
            opd.account_number = request.POST.get('accountNumber')
            opd.ifsc_code = request.POST.get('ifscCode')

        elif opd.payment_mode == "upi":
            opd.upi_number = request.POST.get('upiNumber')
        elif opd.payment_mode == "other":
            opd.other_payment = request.POST.get('otherPaymentMode')

        # Save updated OPD instance
        opd.save()
        messages.success(request, "OPD Patient details updated successfully!")
        return redirect('opd')  # Redirect to OPD list page

    # Fetch dropdown data for rendering form
    patients = PatientDetails.objects.all()
    tpa_list = Tpa.objects.all()
    symptom_types = sym_type.objects.all()
    symptom_titles = sym_head.objects.all()
    doctors = Staff.objects.filter(role__icontains="doctor")
    charge_categories = ChargeCategory.objects.filter(charge_type__opd=1)
    charges = Charges.objects.all()

    return render(request, 'opd_patient_edit.html', {
        'opd': opd,  # Pass the existing OPD data
        'patients': patients,
        'tpa_list': tpa_list,
        'symptom_types': symptom_types,
        'symptom_titles': symptom_titles,
        'doctors':doctors,
        'charge_categories': charge_categories,
        'charges': charges
    })


def get_symptom_titles(request):
    symptom_type_id = request.GET.get("symptom_type_id")

    if not symptom_type_id:
        return JsonResponse({"symptom_titles": []})  # Return empty list if no ID is provided
    
    try:
        symptom_titles = sym_head.objects.filter(symtype_id=symptom_type_id).values("id", "sym_head")  

        # Convert to correct JSON format
        formatted_titles = [{"id": t["id"], "title": t["sym_head"]} for t in symptom_titles]

        return JsonResponse({"symptom_titles": formatted_titles})
    
    except Exception as e:
        return JsonResponse({"error": str(e)})

def get_symptom_description(request):
    symptom_title_id = request.GET.get("symptom_title_id")
    symptom = sym_head.objects.filter(id=symptom_title_id).first()
    return JsonResponse({"description": symptom.description if symptom else ""})
    
@csrf_exempt
def get_charges(request):
    category_id = request.GET.get('category_id')
    if not category_id:
        return JsonResponse({'error': 'Category ID is required'}, status=400)

    charges = list(Charges.objects.filter(charge_category_id=category_id).values('id', 'charge_name'))
    
    if not charges:
        return JsonResponse({'error': 'No charges found'}, status=404)

    return JsonResponse(charges, safe=False)
    
@csrf_exempt
def delete_opd_patient(request, opd_id):
    if request.method == "POST":
        try:
            opd_patient = Opd.objects.get(id=opd_id)
            opd_patient.delete()
            return JsonResponse({"success": True})
        except Opd.DoesNotExist:
            return JsonResponse({"success": False, "error": "Patient not found"})
    return JsonResponse({"success": False, "error": "Invalid request method"})

def opd_to_ipd(request, opd_id):
    opd = Opd.objects.get( id=opd_id)

    # Step 2: Check if patient is already admitted to IPD
    if IPD.objects.filter(patient=opd.patient, is_discharged=False).exists():
        messages.warning(request, "Patient is already admitted in IPD.")
        return redirect('opd')
    
    # Ensure consultant doctor exists
    consultant_doctor = Staff.objects.filter(id=opd.consultant_doctor_id).first()

    if not consultant_doctor:
        messages.error(request, "The assigned consultant doctor does not exist. Please update OPD details first.")
        return redirect('opd_to_ipd', opd_id=opd.id)
    
    if request.method == "POST":
        with transaction.atomic():
            ipd_patient = IPD.objects.create(
                patient=opd.patient,
                admission_date=timezone.now(),
                case=opd.case_details,
                tpa="Yes" if opd.apply_tpa else "No",
                casualty=opd.casualty,
                old_patient=opd.old_patient,
                credit_limit=opd.amount,
                reference=opd.reference,
                consultant_doctor=opd.consultant_doctor,
                live_consultation=opd.live_consultation,
                symptoms_description=opd.allergies,
                note=opd.note,
                previous_medical_issue=opd.previous_medical_issues,
                is_discharged=False
            )
            
            # ✅ Step 2: Add ManyToManyField separately
            if opd.symptom_type:
                ipd_patient.symptoms_type.add(opd.symptom_type)  # Use .add() for single object

            if opd.symptom_title:
                ipd_patient.symptoms_title.add(opd.symptom_title)

            # ✅ Ensure all changes are saved
            ipd_patient.save()

        opd.delete()

        # Step 6: Confirm deletion
        if not Opd.objects.filter(id=opd_id).exists():
            print("OPD record successfully deleted!")  # Confirmation message
        else:
            print("OPD record deletion failed!")  # Error message

        messages.success(request, f"Patient {opd.patient.name} moved to IPD successfully!")
        return redirect('opd')
    # Fetch dropdown data for rendering form
    patients = PatientDetails.objects.all()
    tpa_list = Tpa.objects.all()
    symptom_types = sym_type.objects.all()
    symptom_titles = sym_head.objects.all()
    doctors = Staff.objects.filter(role__icontains="doctor")
    charge_categories = ChargeCategory.objects.filter(charge_type__opd=1)
    charges = Charges.objects.all()
    return render(request,'opd_to_ipd.html',{
        'opd':opd,
        'patients': patients,
        'tpa_list': tpa_list,
        'symptom_types': symptom_types,
        'symptom_titles': symptom_titles,
        'doctors': doctors,
        'charge_categories': charge_categories,
        'charges': charges
        })


@csrf_exempt
def save_categories(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            category_names = [cat.strip().lower() for cat in data.get("categories", [])]  # Normalize case

            # Check if any duplicates exist in the current form input
            if len(category_names) != len(set(category_names)):
                return JsonResponse({"success": False, "error": ["Duplicate category names detected in the form."]})

            # Check if these categories already exist in the database
            existing_categories = Category.objects.filter(name__in=category_names).values_list("name", flat=True)
            duplicate_categories = list(set(existing_categories))  # Ensure unique duplicates
            
            if duplicate_categories:
                return JsonResponse({"success": False, "error": [f"{cat} already exists" for cat in duplicate_categories]})

            # Save only new categories
            new_categories = [Category(name=cat) for cat in category_names if cat not in existing_categories]
            Category.objects.bulk_create(new_categories)

            return JsonResponse({"success": True, "message": "Categories saved successfully."})

        except Exception as e:
            return JsonResponse({"success": False, "error": [str(e)]})

    return JsonResponse({"success": False, "error": ["Invalid request method."]})


@csrf_exempt
def save_categoriessadmin(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            category_names = [cat.strip().lower() for cat in data.get("categories", [])]  # Normalize case

            # Check if any duplicates exist in the current form input
            if len(category_names) != len(set(category_names)):
                return JsonResponse({"success": False, "error": ["Duplicate category names detected in the form."]})

            # Check if these categories already exist in the database
            existing_categories = Category.objects.filter(name__in=category_names).values_list("name", flat=True)
            duplicate_categories = list(set(existing_categories))  # Ensure unique duplicates
            
            if duplicate_categories:
                return JsonResponse({"success": False, "error": [f"{cat} already exists" for cat in duplicate_categories]})

            # Save only new categories
            new_categories = [Category(name=cat) for cat in category_names if cat not in existing_categories]
            Category.objects.bulk_create(new_categories)

            return JsonResponse({"success": True, "message": "Categories saved successfully."})

        except Exception as e:
            return JsonResponse({"success": False, "error": [str(e)]})

    return JsonResponse({"success": False, "error": ["Invalid request method."]})


@csrf_exempt
def save_categoriesdoctor(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            category_names = [cat.strip().lower() for cat in data.get("categories", [])]  # Normalize case

            # Check if any duplicates exist in the current form input
            if len(category_names) != len(set(category_names)):
                return JsonResponse({"success": False, "error": ["Duplicate category names detected in the form."]})

            # Check if these categories already exist in the database
            existing_categories = Category.objects.filter(name__in=category_names).values_list("name", flat=True)
            duplicate_categories = list(set(existing_categories))  # Ensure unique duplicates
            
            if duplicate_categories:
                return JsonResponse({"success": False, "error": [f"{cat} already exists" for cat in duplicate_categories]})

            # Save only new categories
            new_categories = [Category(name=cat) for cat in category_names if cat not in existing_categories]
            Category.objects.bulk_create(new_categories)

            return JsonResponse({"success": True, "message": "Categories saved successfully."})

        except Exception as e:
            return JsonResponse({"success": False, "error": [str(e)]})

    return JsonResponse({"success": False, "error": ["Invalid request method."]})

@csrf_exempt
def save_categoriesnurse(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            category_names = [cat.strip().lower() for cat in data.get("categories", [])]  # Normalize case

            # Check if any duplicates exist in the current form input
            if len(category_names) != len(set(category_names)):
                return JsonResponse({"success": False, "error": ["Duplicate category names detected in the form."]})

            # Check if these categories already exist in the database
            existing_categories = Category.objects.filter(name__in=category_names).values_list("name", flat=True)
            duplicate_categories = list(set(existing_categories))  # Ensure unique duplicates
            
            if duplicate_categories:
                return JsonResponse({"success": False, "error": [f"{cat} already exists" for cat in duplicate_categories]})

            # Save only new categories
            new_categories = [Category(name=cat) for cat in category_names if cat not in existing_categories]
            Category.objects.bulk_create(new_categories)

            return JsonResponse({"success": True, "message": "Categories saved successfully."})

        except Exception as e:
            return JsonResponse({"success": False, "error": [str(e)]})

    return JsonResponse({"success": False, "error": ["Invalid request method."]})


@csrf_exempt
def save_categorieshnurse(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            category_names = [cat.strip().lower() for cat in data.get("categories", [])]  # Normalize case

            # Check if any duplicates exist in the current form input
            if len(category_names) != len(set(category_names)):
                return JsonResponse({"success": False, "error": ["Duplicate category names detected in the form."]})

            # Check if these categories already exist in the database
            existing_categories = Category.objects.filter(name__in=category_names).values_list("name", flat=True)
            duplicate_categories = list(set(existing_categories))  # Ensure unique duplicates
            
            if duplicate_categories:
                return JsonResponse({"success": False, "error": [f"{cat} already exists" for cat in duplicate_categories]})

            # Save only new categories
            new_categories = [Category(name=cat) for cat in category_names if cat not in existing_categories]
            Category.objects.bulk_create(new_categories)

            return JsonResponse({"success": True, "message": "Categories saved successfully."})

        except Exception as e:
            return JsonResponse({"success": False, "error": [str(e)]})

    return JsonResponse({"success": False, "error": ["Invalid request method."]})

@csrf_exempt
def save_categoriesmanager(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            category_names = [cat.strip().lower() for cat in data.get("categories", [])]  # Normalize case

            # Check if any duplicates exist in the current form input
            if len(category_names) != len(set(category_names)):
                return JsonResponse({"success": False, "error": ["Duplicate category names detected in the form."]})

            # Check if these categories already exist in the database
            existing_categories = Category.objects.filter(name__in=category_names).values_list("name", flat=True)
            duplicate_categories = list(set(existing_categories))  # Ensure unique duplicates
            
            if duplicate_categories:
                return JsonResponse({"success": False, "error": [f"{cat} already exists" for cat in duplicate_categories]})

            # Save only new categories
            new_categories = [Category(name=cat) for cat in category_names if cat not in existing_categories]
            Category.objects.bulk_create(new_categories)

            return JsonResponse({"success": True, "message": "Categories saved successfully."})

        except Exception as e:
            return JsonResponse({"success": False, "error": [str(e)]})

    return JsonResponse({"success": False, "error": ["Invalid request method."]})

    
@csrf_exempt
def save_categoriespathologist(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            category_names = [cat.strip().lower() for cat in data.get("categories", [])]  # Normalize case

            # Check if any duplicates exist in the current form input
            if len(category_names) != len(set(category_names)):
                return JsonResponse({"success": False, "error": ["Duplicate category names detected in the form."]})

            # Check if these categories already exist in the database
            existing_categories = Category.objects.filter(name__in=category_names).values_list("name", flat=True)
            duplicate_categories = list(set(existing_categories))  # Ensure unique duplicates
            
            if duplicate_categories:
                return JsonResponse({"success": False, "error": [f"{cat} already exists" for cat in duplicate_categories]})

            # Save only new categories
            new_categories = [Category(name=cat) for cat in category_names if cat not in existing_categories]
            Category.objects.bulk_create(new_categories)

            return JsonResponse({"success": True, "message": "Categories saved successfully."})

        except Exception as e:
            return JsonResponse({"success": False, "error": [str(e)]})

    return JsonResponse({"success": False, "error": ["Invalid request method."]})

@csrf_exempt
def save_categoriesradiologist(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            category_names = [cat.strip().lower() for cat in data.get("categories", [])]  # Normalize case

            # Check if any duplicates exist in the current form input
            if len(category_names) != len(set(category_names)):
                return JsonResponse({"success": False, "error": ["Duplicate category names detected in the form."]})

            # Check if these categories already exist in the database
            existing_categories = Category.objects.filter(name__in=category_names).values_list("name", flat=True)
            duplicate_categories = list(set(existing_categories))  # Ensure unique duplicates
            
            if duplicate_categories:
                return JsonResponse({"success": False, "error": [f"{cat} already exists" for cat in duplicate_categories]})

            # Save only new categories
            new_categories = [Category(name=cat) for cat in category_names if cat not in existing_categories]
            Category.objects.bulk_create(new_categories)

            return JsonResponse({"success": True, "message": "Categories saved successfully."})

        except Exception as e:
            return JsonResponse({"success": False, "error": [str(e)]})

    return JsonResponse({"success": False, "error": ["Invalid request method."]})


def save_postal_receive(request):
    if request.method == 'POST':
        try:
            # Collecting form data
            from_title = request.POST.get('FromTitle')
            reference_no = request.POST.get('ReferenceNo')
            address = request.POST.get('Address')
            to_title = request.POST.get('ToTitle')
            date = request.POST.get('Dates')
            note = request.POST.get('Notes', '')
            
            # Validate required fields
            if not from_title or not reference_no or not address or not to_title or not date:
                return JsonResponse({'success': False, 'error': 'Missing required fields'})
            
            # Create PostalReceive record
            postal_receive = PostalReceive.objects.create(
                from_title=from_title,
                reference_no=reference_no,
                address=address,
                to_title=to_title,
                date=date,
                note=note,
            )

            # Save the uploaded documents
            for file in request.FILES.getlist('PostalReceivedocuments'):
                PostalReceiveDocument.objects.create(postal_receive=postal_receive, document=file)

            return JsonResponse({'success': True})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def delete_postal_receive(request, postal_receive_id):
    try:
        postal_receive = get_object_or_404(PostalReceive, id=postal_receive_id)
        postal_receive.delete()  # Delete the record
        return JsonResponse({'success': True})
    except PostalReceive.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Postal receive record not found'})

def get_postal_receive(request, id):
    postal_receive = get_object_or_404(PostalReceive, id=id)
    
    # Fetch all documents associated with the postal receive
    documents = postal_receive.documents.all()
    document_info = [{'id': doc.id, 'url': doc.document.url} for doc in documents if doc.document]
    
    data = {
        'success': True,
        'postal_receive': {
            'id': postal_receive.id,
            'from_title': postal_receive.from_title,
            'reference_no': postal_receive.reference_no,
            'to_title': postal_receive.to_title,
            'address': postal_receive.address,
            'note': postal_receive.note,
            'date': postal_receive.date.strftime('%Y-%m-%d'),
            'documents': document_info,
        }
    }
    return JsonResponse(data)

@csrf_exempt
def update_postal_receive(request, id):
    if request.method == 'POST':
        postal_receive = get_object_or_404(PostalReceive, id=id)
        try:
            # Update postal receive details
            postal_receive.from_title = request.POST.get('from_title')
            postal_receive.reference_no = request.POST.get('reference_no')
            postal_receive.to_title = request.POST.get('to_title')
            postal_receive.address = request.POST.get('address')
            postal_receive.note = request.POST.get('note')
            postal_receive.date = request.POST.get('date')
            
            # Save updates to the postal receive record
            removed_documents = request.POST.getlist('removed_documents[]')
            for document_id in removed_documents:
                document = PostalReceiveDocument.objects.filter(id=document_id).first()
                if document:
                    document.delete()  # Delete the document
                else:
                    print(f"Document with ID {document_id} not found")

            # Handle document uploads
            if request.FILES.getlist('new_documents'):
                for document in request.FILES.getlist('new_documents'):
                    PostalReceiveDocument.objects.create(postal_receive=postal_receive, document=document)

            # Save updated postal receive record
            postal_receive.save()

            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def save_postal_dispatch(request):
    if request.method == 'POST':
        try:
            # Collecting form data
            to_title = request.POST.get('ToTitles')
            reference_no = request.POST.get('ReferenceNos')
            address = request.POST.get('Addresss')
            from_title = request.POST.get('FromTitles')
            date = request.POST.get('Datess')
            note = request.POST.get('Notess', '')
            
            # Validate required fields
            if not to_title or not reference_no or not address or not from_title or not date:
                return JsonResponse({'success': False, 'error': 'Missing required fields'})
            
            # Create PostalDispatch record
            postal_dispatch = PostalDispatch.objects.create(
                to_title=to_title,
                reference_no=reference_no,
                address=address,
                from_title=from_title,
                date=date,
                note=note,
            )

            # Save the uploaded documents
            for file in request.FILES.getlist('PostalDispatchdocuments'):
                PostalDispatchDocument.objects.create(postal_dispatch=postal_dispatch, document=file)

            return JsonResponse({'success': True})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

@csrf_exempt
def delete_postal_dispatch(request, dispatch_id):
    if request.method == "DELETE":
        try:
            dispatch = PostalDispatch.objects.get(id=dispatch_id)
            dispatch.delete()
            return JsonResponse({"message": "Dispatch deleted successfully."}, status=200)
        except PostalDispatch.DoesNotExist:
            return JsonResponse({"error": "Dispatch not found."}, status=404)
    return JsonResponse({"error": "Invalid request method."}, status=400)

def get_postal_dispatch(request, id):
    postal_dispatch = get_object_or_404(PostalDispatch, id=id)
    
    # Fetch all documents associated with the postal dispatch
    documents = postal_dispatch.documents.all()
    document_info = [{'id': doc.id, 'url': doc.document.url} for doc in documents if doc.document]
    
    data = {
        'success': True,
        'postal_dispatch': {
            'id': postal_dispatch.id,
            'to_title': postal_dispatch.to_title,
            'reference_no': postal_dispatch.reference_no,
            'address': postal_dispatch.address,
            'note': postal_dispatch.note,
            'from_title': postal_dispatch.from_title,
            'date': postal_dispatch.date.strftime('%Y-%m-%d'),
            'documents': document_info,
        }
    }
    return JsonResponse(data)

@csrf_exempt
def update_postal_dispatch(request, id):
    if request.method == 'POST':
        postal_dispatch = get_object_or_404(PostalDispatch, id=id)
        try:
            # Update postal dispatch details
            postal_dispatch.to_title = request.POST.get('to_titles')
            postal_dispatch.reference_no = request.POST.get('reference_nos')
            postal_dispatch.address = request.POST.get('addresss')
            postal_dispatch.note = request.POST.get('notes')
            postal_dispatch.from_title = request.POST.get('from_titles')
            postal_dispatch.date = request.POST.get('dates')
            
            # Save updates to the postal dispatch record
            removed_documents = request.POST.getlist('removed_documents[]')
            for document_id in removed_documents:
                document = PostalDispatchDocument.objects.filter(id=document_id).first()
                if document:
                    document.delete()  # Delete the document
                else:
                    print(f"Document with ID {document_id} not found")

            # Handle document uploads
            if request.FILES.getlist('new_documents'):
                for document in request.FILES.getlist('new_documents'):
                    PostalDispatchDocument.objects.create(postal_dispatch=postal_dispatch, document=document)

            # Save updated postal dispatch record
            postal_dispatch.save()

            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})


@csrf_exempt
def add_complaint(request):
    if request.method == 'POST':
        try:
            complain_type_name = request.POST.get('ComplaintType')
            source_name = request.POST.get('Source')
            complain_by = request.POST.get('ComplaintBy')
            phone = request.POST.get('Phones')
            date = request.POST.get('Daten')
            description = request.POST.get('Descriptions')
            action_taken = request.POST.get('ActionTaken')
            assigned = request.POST.get('Assigned')
            note = request.POST.get('Noten')

            # Validate required fields
            if not all([complain_type_name, source_name, complain_by, phone, date]):
                return JsonResponse({'success': False, 'error': 'All required fields must be filled'})

            # Fetch ComplaintType and Source instances
            complain_type = ComplaintType.objects.filter(name=complain_type_name).first()
            source = Source.objects.filter(name=source_name).first()

            if not complain_type or not source:
                return JsonResponse({'success': False, 'error': 'Invalid Complaint Type or Source'})

            # Create the Complaint instance (complain_no is auto-generated)
            complaint = Complaint.objects.create(
                complain_type=complain_type.name,
                source=source.name,
                complain_by=complain_by,
                phone=phone,
                date=date,
                description=description,
                action_taken=action_taken,
                assigned=assigned,
                note=note,
            )

            # Save the attached documents
            for file in request.FILES.getlist('Complaintdocuments'):
                ComplaintDocument.objects.create(complaint=complaint, document=file)

            return JsonResponse({'success': True})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def delete_complaint(request, complaint_id):
    if request.method == "POST":
        complaint = get_object_or_404(Complaint, id=complaint_id)
        complaint.delete()

        complaints = Complaint.objects.order_by('complain_no')
        for index, complaint in enumerate(complaints, start=1):
            complaint.complain_no = index
            complaint.save() 

        return JsonResponse({"success": True, "message": "Complaint deleted successfully"})
    return JsonResponse({"success": False, "message": "Invalid request"}, status=400)


def get_complaint(request, id):
    complaint = get_object_or_404(Complaint, id=id)
    
    # Fetch all documents associated with the complaint
    documents = complaint.documents.all()
    document_info = [{'id': doc.id, 'url': doc.document.url} for doc in documents if doc.document]
    
    data = {
        'success': True,
        'complaint': {
            'id': complaint.id,
            'complain_no':complaint.complain_no,
            'complain_type': complaint.complain_type,
            'source': complaint.source,
            'complain_by': complaint.complain_by,
            'phone': complaint.phone,
            'date': complaint.date.strftime('%Y-%m-%d'),
            'description': complaint.description,
            'action_taken': complaint.action_taken,
            'assigned': complaint.assigned,
            'note': complaint.note,
            'documents': document_info,
        }
    }
    return JsonResponse(data)


@csrf_exempt
def update_complaint(request, id):
    if request.method == 'POST':
        complaint = get_object_or_404(Complaint, id=id)
        try:
            # Update complaint details
            complaint.complain_type = request.POST.get('editComplaintType')
            complaint.source = request.POST.get('editSource')
            complaint.complain_by = request.POST.get('editComplaintBy')
            complaint.phone = request.POST.get('editPhones')
            complaint.date = request.POST.get('editDaten')
            complaint.description = request.POST.get('editDescriptions')
            complaint.action_taken = request.POST.get('editActionTaken')
            complaint.assigned = request.POST.get('editAssigned')
            complaint.note = request.POST.get('editNoten')
            
            # Save updates to the complaint record
            removed_documents = request.POST.getlist('removed_documents[]')
            for document_id in removed_documents:
                document = ComplaintDocument.objects.filter(id=document_id).first()
                if document:
                    document.delete()  # Delete the document
                else:
                    print(f"Document with ID {document_id} not found")

            # Handle document uploads
            if request.FILES.getlist('new_documents'):
                for document in request.FILES.getlist('new_documents'):
                    ComplaintDocument.objects.create(complaint=complaint, document=document)

            # Save updated complaint record
            complaint.save()

            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def print_appoinment(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printappoinments(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printappoinments.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_appoinment.html", context)

def print_OPDprescription(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printOPDprescription(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printOPDprescription.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_OPDprescription.html", context)

def print_OPDbill(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printOPDbill(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printOPDbill.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_OPDbill.html", context)


def print_IPDprescription(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printIPDprescription(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printIPDprescription.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_IPDprescription.html", context)


def print_IPDbill(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printIPDbill(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printIPDbill.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_IPDbill.html", context)

def print_billsummary(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printbillsummary(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printbillsummary.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_billsummary.html", context)


def print_pharmacybill(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printpharmacybill(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printpharmacybill.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_pharmacybill.html", context)


def print_payslip(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printpayslip(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printpayslip.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_payslip.html", context)

def print_paymentreciept(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printpaymentreciept(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printpaymentreciept.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_paymentreciept.html", context)

def print_birthrecord(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            appointment = printbirthrecord(
                header_image=header_image,
                footer_text=footer_text
            )
            appointment.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': appointment.header_image.url if appointment.header_image else None,
                'saved_text': appointment.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = printbirthrecord.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "print_birthrecord.html", context)

def get_base_template(request):
    role_template_mapping = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Admin': 'dashboard_admin.html',
        'Doctor': 'dashboard_doctor.html',
        'Nurse': 'dashboard_nurse.html',
        'Head Nurse': 'dashboard_headnurse.html',
        'Receptionist': 'dashboard_receptionist.html',
        'Pharmacist': 'dashboard_pharmacist.html',
        'Pathologist': 'dashboard_pathologist.html',
        'Radiologist': 'dashboard_radiologist.html',
        'Billing': 'dashboard_billing.html',
        'Accountant': 'dashboard_accountant.html',
        'Patient': 'dashboard_patient.html',
    }

    role_name = request.user.role.name
    base_template = role_template_mapping.get(role_name)

    if base_template:
        return base_template
    else:
        return redirect('loginpage')


def ipd_patients_add(request):
    patients = PatientDetails.objects.all()
    bed = BedGroup.objects.all()
    bed_name = BedList.objects.all()
    specialists = Specialist.objects.all()
    symptomshead = sym_head.objects.all()
    symptomstype = sym_type.objects.all()

    return render(request, 'ipd_patient_add.html', {
        'base_template': get_base_template(request),
        'patients':patients,
        'beds':bed,
        'specialists':specialists,
        'symptomshead':symptomshead,
        'symptomstype':symptomstype,
        'bed_name':bed_name
    })

def format_stored_age(stored_age):
    if not stored_age:
        return "N/A"

    stored_age = stored_age.strip()  
    parts = stored_age.split('-')

    if len(parts) != 3 or not all(part.isdigit() for part in parts):
        return "Invalid Age Format"

    years, months, days = map(int, parts)
    return f"{years} Years {months} Months {days} Days"

def ipd_patients_overview(request, pk):
    patient = get_object_or_404(IPD, pk=pk)
    
    symptoms = sym_type.objects.all()
    symptomhead = sym_head.objects.all()
    specialists = Staff.objects.filter(role="doctor")
    
    patient_age = format_stored_age(patient.patient.age)
    credit_limit = float(patient.credit_limit) if patient.credit_limit is not None else 0.0

    available_beds = Bed.objects.filter(not_available=False)

    if patient.bed_number:
        available_beds = available_beds | Bed.objects.filter(id=patient.bed_number.id)  

    beds_by_group = {}
    for bed in available_beds.distinct():  
        bed_group_id = str(bed.bed_group.id)  
        if bed_group_id not in beds_by_group:
            beds_by_group[bed_group_id] = []
        beds_by_group[bed_group_id].append({"id": bed.id, "name": bed.name})

    context = {
        'base_template': get_base_template(request),
        'patient': patient,
        'patient_age': patient_age,  
        'bed_groups': BedGroup.objects.all(), 
        'beds_json': json.dumps(beds_by_group),  
        'symptomstype': symptoms,
        'specialists': specialists,
        'symptomshead': symptomhead,
        'credit_limit': credit_limit,  
    }
    
    return render(request, 'ipd_patient_overview.html', context)
    

def add_new_patients(request):
    if request.method == 'POST':
        dob_input = request.POST.get('dob')
        age = ''  
        
        if dob_input:
            dob_date = date.fromisoformat(dob_input) 
            today = date.today()
            delta = relativedelta(today, dob_date)
            
            age = f"{delta.years}-{delta.months}-{delta.days}"
            
            tpa_instance = get_object_or_404(Tpa, id=request.POST.get('tpa'))
        else:
            dob_date = None
            age = None 
            tpa_instance = None


        unique_id = generate_unique_patient_id()
        while PatientDetails.objects.filter(custom_patient_id=unique_id).exists():
            unique_id = generate_unique_patient_id()

        patient = PatientDetails.objects.create(
            name=request.POST.get('name'),
            guardian_name=request.POST.get('guardian_name'),
            gender=request.POST.get('gender'),
            date_of_birth=dob_date,
            blood_group=request.POST.get('blood_group'),
            marital_status=request.POST.get('marital_status'),
            phone_number=request.POST.get('phone'),
            email=request.POST.get('email'),
            address=request.POST.get('address'),
            allergies=request.POST.get('known_allergies'),
            tpa=tpa_instance,
            tpa_id=request.POST.get('tpa_id'),
            tpa_validity=request.POST.get('tpa_validity'),
            photo=request.FILES.get('patient_photo'), 
            age=age,
            national_id=request.POST.get('national_id'),
            remarks=request.POST.get('alternative_number'),
            custom_patient_id=unique_id
        )

        return JsonResponse({
            'success': True,
            'message': 'Patient added successfully',
            'patient': {
                'id': patient.id,
                'name': patient.name
            },
            'patient_id': patient.id,
            'name': patient.name
        })

    return render(request, 'ipd_patient.html')


def add_ipd_patients(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            bed_group_instance = get_object_or_404(BedGroup, id=request.POST.get('bed_group'))
            bed_number_instance = get_object_or_404(Bed, id=request.POST.get('bed_number'))
            symptoms_type_instances = sym_type.objects.filter(id__in=request.POST.getlist('symptoms_type'))
            symptoms_title_instances = sym_head.objects.filter(id__in=request.POST.getlist('symptoms_title'))
            patient_instance = PatientDetails.objects.filter(id=request.POST.get('patient_id')).first()
            doctor_instance = get_object_or_404(Staff, id=request.POST.get('conseltent_doctor'))
            
            admission_date = request.POST.get("admission_date")
            credit_limit_value = request.POST.get('credit_limit')
            
            try:
                credit_limit = Decimal(credit_limit_value) if credit_limit_value else None
            except InvalidOperation:
                return JsonResponse({"error": "Invalid credit limit. Please enter a valid decimal number."}, status=400)

            ipd_instance = IPD.objects.create(
                note=request.POST.get('note'),
                previous_medical_issue=request.POST.get('previous_medical_issue'),
                admission_date=admission_date,
                case=request.POST.get('case'),
                tpa=request.POST.get('tpa'),
                casualty=request.POST.get('casualty') == 'on',  
                old_patient=request.POST.get('old_patient') == 'on',
                consultant_doctor=doctor_instance,
                bed_group=bed_group_instance,
                bed_number=bed_number_instance,
                patient=patient_instance,  
                credit_limit=credit_limit,  
                reference=request.POST.get('refernces'),
            )
            
            ipd_instance.symptoms_type.set(symptoms_type_instances)
            ipd_instance.symptoms_title.set(symptoms_title_instances)
            
            bed_number_instance.not_available = True
            bed_number_instance.save()
            
            return JsonResponse({"success": "Patient added successfully!"})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    
    patients = PatientDetails.objects.all()
    beds = BedGroup.objects.all()
    bed_numbers = Bed.objects.all()
    symptoms = sym_type.objects.all()
    specialists = Staff.objects.filter(role="doctor")
    symhead = sym_head.objects.all()
    
    return render(
        request,
        'ipd_patient.html',
        {
            'base_template': get_base_template(request),
            'beds': beds,
            'bed_name': bed_numbers,
            'symptomshead': symptoms,
            'patients': patients,
            'specialists': specialists,
            'symhead': symhead
        }
    )

def ipd_patient_delete(request,pk):
    patient = get_object_or_404(IPD,pk=pk)
    patient.delete()
    return redirect('ipd_patients_page')

def ipd_patient_edit(request, pk):
    patient = get_object_or_404(IPD, pk=pk)

    if request.method == 'POST':
        fields = [
            'admission_date', 'case', 'credit_limit',
            'consultant_doctor', 'casualty', 'old_patient',
            'bed_group', 'bed_number', 'reference'
        ]
        updated_data = {}

        for field in fields:
            value = request.POST.get(field, "").strip()
            if value:
                updated_data[field] = strip_tags(value)

        consultant_doctor_id = request.POST.get('conseltent_doctor')
        if consultant_doctor_id:
            updated_data['consultant_doctor'] = get_object_or_404(Staff, pk=consultant_doctor_id)

        bed_group_id = request.POST.get('bed_group')
        if bed_group_id:
            updated_data['bed_group'] = get_object_or_404(BedGroup, pk=bed_group_id)

        bed_number_id = request.POST.get('bed_number')
        if bed_number_id:
            updated_data['bed_number'] = get_object_or_404(Bed, pk=bed_number_id)

        symptoms_type_ids = request.POST.getlist('symptoms_type')
        symptoms_title_ids = request.POST.getlist('symptoms_title')

        if symptoms_type_ids and symptoms_title_ids:
            symptoms_type_instances = sym_type.objects.filter(id__in=symptoms_type_ids)
            symptoms_title_instances = sym_head.objects.filter(id__in=symptoms_title_ids)
            patient.symptoms_type.set(symptoms_type_instances)
            patient.symptoms_title.set(symptoms_title_instances)

        if not updated_data and not (symptoms_type_ids and symptoms_title_ids):
            messages.error(request, "No valid data provided for update.")
            return render(request, "ipd_patient_overview.html", {"patient": patient})

        for key, value in updated_data.items():
            setattr(patient, key, value)

        patient.save()
        messages.success(request, "Patient details updated successfully!")
        return redirect('ipd_patients_overview', pk=patient.pk)

    return render(request, "ipd_patient_overview.html", {"patient": patient})

def get_symptom_titles1(request):
    """Returns symptom titles and descriptions based on selected types"""
    symtype_ids = request.GET.get("symtype_ids")  
    if symtype_ids:
        symtype_ids_list = [int(id) for id in symtype_ids.split(',')]
        
        symptoms = list(sym_head.objects.filter(symtype_id__in=symtype_ids_list).values("id", "sym_head", "description"))
        
        return JsonResponse(symptoms, safe=False)

def get_symptom_description1(request):
    sym_head_id = request.GET.get("sym_head_id")  
    symptom = sym_head.objects.filter(id=sym_head_id).first()
    
    if symptom:
        return JsonResponse({"description": symptom.description})
    else:
        return JsonResponse({"description": "No description available."})
    
def parse_date(date_string, required=False):
    """Parse date string if provided, validate if required."""
    if date_string:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d").date()
        except ValueError:
            raise ValidationError(f"Invalid date format: {date_string}. Use YYYY-MM-DD.")
    elif required:
        raise ValidationError("Discharge date is required.")
    return None  


from datetime import datetime
def ipd_patients_discharge(request, pk):
    patient = get_object_or_404(IPD, pk=pk)

    if request.method == 'POST':
        discharge_date_input = request.POST.get('discharge_date')
        discharge_status = request.POST.get('discharge_status')
        death_date_input = request.POST.get('death_date')
        guardian_name = request.POST.get('guardian_name')
        report = request.POST.get('report')
        attachment = request.FILES.get('attachment')
        referal_hospital = request.POST.get('referal_hospital')
        referal_reason = request.POST.get('referal_reason')
        referal_date_input = request.POST.get('referal_date')
        notes = request.POST.get('notes')
        diagnosis = request.POST.get('diagnosis')
        operation = request.POST.get('operation')
        investigation = request.POST.get('investigation')
        treatment_home = request.POST.get('treatment_home')

        discharge_date = datetime.strptime(discharge_date_input, '%Y-%m-%dT%H:%M') if discharge_date_input else None
        death_date = datetime.strptime(death_date_input, '%Y-%m-%dT%H:%M') if death_date_input else None
        referal_date = datetime.strptime(referal_date_input, '%Y-%m-%dT%H:%M') if referal_date_input else None

        patient_details = patient.patient  
        patient.is_discharged = True
        
        if patient.bed_number:
            Bed.objects.filter(id=patient.bed_number_id).update(not_available=False)

        patient.save()

        if discharge_status == 'death':
            death_report = DeathReport.objects.create(
                patient=patient_details,
                death_date=death_date,
                guardian_name=guardian_name,
                report=report,
                attachment=attachment
            )

            patient_details.dead = death_report  
            patient_details.is_active = False
            patient_details.save()

        DischargedPatients.objects.create(
            discharged_date=discharge_date,
            discharge_status=discharge_status,
            diagnosis=diagnosis,
            notes=notes,
            investigation=investigation,
            operation=operation,
            treatment_home=treatment_home,
            patient=patient_details,
            referal_date=referal_date,
            referal_hospital_name=referal_hospital,
            referal_reason=referal_reason,
            death_date=death_date,
            guardian_name=guardian_name,
            report=report,
            attachment=attachment,
            ipd=patient
        )

        return redirect('ipd_patients_page')

    return render(request, 'ipd_patient_overview.html', {'patient': patient})

def get_patient_profile(request, patient_id):
    try:
        patient = PatientDetails.objects.get(id=patient_id)
        data = {
            "id": patient_id,
            "name": patient.name,
            "age": patient.age,
            "gender": patient.gender,
            "guardian_name": patient.guardian_name,  
            "blood_group": patient.blood_group,
            "phone_number": patient.phone_number,    
            "email": patient.email,                  
            "address": patient.address,  
            "marital_status": patient.marital_status,
            "tpa": patient.tpa,
            "tpa_id" : patient.tpa_id,
            "tpa_validity" : patient.tpa_validity,
            "known_allergies": patient.allergies,
            "photo": request.build_absolute_uri(patient.photo.url) if patient.photo else None
        }
        return JsonResponse(data)
    
    except PatientDetails.DoesNotExist: 
        return JsonResponse({"error": "Patient not found"}, status=404)

def search_patients(request):
    query = request.GET.get('q', '').strip()
    patients = PatientDetails.objects.filter(
        Q(name__icontains=query) | Q(id__icontains=query)
    )[:10]
    results = [{"id": p.id, "text": f"{p.name} ({p.id})"} for p in patients]

    return JsonResponse({"results": results})

def search_specialists(request):
    query = request.GET.get('q', '').strip()
    specialists = Staff.objects.filter(
        Q(role="doctor") & (Q(first_name__icontains=query) | Q(last_name__icontains=query))
    )[:25]
    results = [{"id": p.id, "text": f"{p.first_name} {p.last_name}"} for p in specialists]  
    return JsonResponse({"results": results})

def search_tpa(request):
    query = request.GET.get('q', '')
    tpa = Tpa.objects.filter(name__icontains=query)[:10] 
    results = [{"id": p.id, "text": p.name} for p in tpa]  
    return JsonResponse({"results": results})

def search_symptoms_type(request):
    query = request.GET.get('q','')
    symptoms_type = sym_type.objects.filter(symtype__icontains=query)[:10]
    results = [{"id": s.id, "text":s.symtype} for s in symptoms_type]
    return JsonResponse({"results":results})

def get_symptom_types(request):
    """Returns all symptom types"""
    types = list(sym_type.objects.values("id", "symtype"))
    return JsonResponse(types, safe=False)

def get_symptom_types1(request):
    """Returns all symptom types"""
    types = list(sym_type.objects.values("id", "symtype"))
    return JsonResponse(types, safe=False)
    
def get_symptom_titles2(request):
    symtype_id = request.GET.get("symtype_id")  
    symptom_titles = sym_head.objects.filter(symtype_id=symtype_id).values("id", "sym_head")
    return JsonResponse(list(symptom_titles), safe=False)

def ipd_patients_page(request):
    discharged_patients = DischargedPatients.objects.all().order_by('-created_at')
    patients = IPD.objects.filter(is_discharged=False).order_by('-created_at')

    discharged_rows = request.GET.get('row_numbers', '50') 
    discharged_patient_count = discharged_patients.count()

    if discharged_rows == 'all':
        discharged_rows_count = discharged_patient_count
    else:
        try:
            discharged_rows_count = int(discharged_rows)
        except (TypeError, ValueError):
            discharged_rows_count = 50

    active_rows = request.GET.get('row_numbers1', '50')
    active_patient_count = patients.count()
    
    if active_rows == 'all':
        active_rows_count = active_patient_count
    else:
        try:
            active_rows_count = int(active_rows)
        except (TypeError, ValueError):
            active_rows_count = 50

    
    paginator = Paginator(discharged_patients, discharged_rows_count)
    paginator1 = Paginator(patients, active_rows_count)

    discharged_page = paginator.get_page(request.GET.get('page'))
    patients_page = paginator1.get_page(request.GET.get('page1'))
    
    
    sort_field = request.GET.get('sort_field', '-id')
    sort_order = request.GET.get('sort', 'asc')
    
    if sort_field:
        order_prefix = '-' if sort_order == 'desc' else ''
        patients = patients.order_by(f"{order_prefix}{sort_field}")
        discharged_patients = discharged_patients.order_by(f"{order_prefix}{sort_field}")
    
    
    query = request.GET.get('query', '')

       
    if query:
        patients = patients.filter(
            Q(patient__name__icontains=query) | Q(id__icontains=query)
        )
        discharged_patients = discharged_patients.filter(
            Q(patient__name__icontains=query) | Q(id__icontains=query)
        )

    return render(request, 'ipd_patient.html', {
        'base_template': get_base_template(request),
        'discharged_patients': discharged_page,
        'patients': patients_page,
        'row_numbers': discharged_rows,  
        'row_numbers1': active_rows,     
        'all_count': discharged_patient_count,
        'all_count1':active_patient_count,
        'bed_groups': BedGroup.objects.all(), 
        'beds': Bed.objects.filter(not_available=False),  
        'specialists': Staff.objects.filter(role="doctor"),
        'symptomshead': sym_head.objects.all(),
        'symptomstype': sym_type.objects.all(),
        'bed_name': BedList.objects.all(),
        'tpas':Tpa.objects.all()
    })

def check_patient_ipd_status(request):
    patient_id = request.GET.get('patient_id')
    
    if patient_id:
        is_admitted = IPD.objects.filter(patient_id=patient_id, is_discharged=False).exists()
        return JsonResponse({'is_admitted': is_admitted})

    return JsonResponse({'error': 'Invalid request'}, status=400)

def hr_staff(request):
    query = request.GET.get('query', '')
    sort_field = request.GET.get('sort_field', '-id')
    sort_order = request.GET.get('sort', 'asc')
    page_number = request.GET.get('page', 1)

    staffs = Staff.objects.all()

    # Filtering based on query
    if query:
        staffs = staffs.filter(
            Q(first_name__icontains=query) | 
            Q(last_name__icontains=query) | 
            Q(staff_id__icontains=query) | 
            Q(role__icontains=query) | 
            Q(department__icontains=query)
        )


    # Sorting staff
    if sort_field:
        staffs = staffs.order_by(f"{'-' if sort_order == 'desc' else ''}{sort_field}")

    # Paginate the results
    paginator = Paginator(staffs, 10)  # Show 10 items per page
    page_obj = paginator.get_page(page_number)

    role_name = request.session.get('role', '')

    if role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Pathologist':
        template_name = 'dashboard_pathologist.html'
    elif role_name == 'Radiologist':
        template_name = 'dashboard_radiologist.html'
    elif role_name == 'Receptionist':
        template_name = 'dashboard_receptionist.html'
    elif role_name == 'Nurse':
        template_name = 'dashboard_nurse.html'
    elif role_name == 'Head Nurse':
        template_name = 'dashboard_headnurse.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    else:
        template_name = 'index.html'

    # ** Handle AJAX Request **
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        staff_data = [
            {
                'staff_id': staff.staff_id,
                'first_name': staff.first_name,
                'role': staff.role,
                'department': staff.department.department if staff.department else None,  # ✅ Convert to string
                'designation': staff.designation.name if staff.designation else None,  # ✅ Convert to string
                'phone': staff.phone,
                'id': staff.id
            } for staff in page_obj.object_list
        ]

        return JsonResponse({
            'staffs': staff_data,
            'has_previous': page_obj.has_previous(),
            'has_next': page_obj.has_next(),
            'previous_page': page_obj.previous_page_number() if page_obj.has_previous() else None,
            'next_page': page_obj.next_page_number() if page_obj.has_next() else None,
            'current_page': page_obj.number,
            'total_pages': paginator.num_pages
        })


    return render(
        request,
        'hr_staff.html',
        {
            'staffs': page_obj,
            'page_obj': page_obj,
            'query': query,
            'sort_order': sort_order,
            'sort_field': sort_field,
            'template_name': template_name
        },
    )


def convert_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date() if date_str else None
    except ValueError:
        return None


def add_staff(request):
    query = request.GET.get('query', '')
    sort_field = request.GET.get('sort_field', '-id')
    sort_order = request.GET.get('sort', 'asc')
    departments = Department.objects.all()  
    designations = Designation.objects.all()
    specialists = Specialist.objects.all()


    role_name = request.session.get('role', '')
    leave_types = LeaveType.objects.all()   
    role_templates = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Doctor': 'dashboard_doctor.html',
        'Admin': 'dashboard_admin.html',
        'Pathologist': 'dashboard_pathologist.html',
        'Radiologist': 'dashboard_radiologist.html',
        'Receptionist': 'dashboard_receptionist.html',
        'Nurse': 'dashboard_nurse.html',
        'Head Nurse': 'dashboard_headnurse.html',
        'Accountant': 'dashboard_accountant.html',
    }
    
    template_name = role_templates.get(role_name, 'index.html')

    if request.method == "POST":
        # Required fields
        staff_id = request.POST.get("staff_id")
        role = request.POST.get("role")
        first_name = request.POST.get("first_name")
        gender = request.POST.get("gender")
        dob = request.POST.get("dob")
        email = request.POST.get("email")
        pan_number=request.POST.get("pan_number", "")
        national_id_number=request.POST.get("national_id", "")

        # Convert date fields properly
        dob = convert_date(dob)
        doj = convert_date(request.POST.get("doj", ""))

        work_experience = request.POST.get("work_experience", "0")  # Default to "0"
        work_experience = int(work_experience) if work_experience.isdigit() else 0  # Ensure it's an integer

        # Check for missing required fields
        if not all([staff_id, role, first_name, gender, dob, email]):
            messages.error(request, "Please fill in all required fields.")
            return redirect("add_staff")

        if Staff.objects.filter(staff_id=staff_id).exists():
            messages.error(request, f"Staff ID '{staff_id}' already exists. Please use a different ID.")
            return redirect("add_staff")

        if Staff.objects.filter(email=email).exists():
            messages.error(request, f"Email '{email}' is already in use. Please use a different email.")
            return redirect("add_staff")

        if Staff.objects.filter(pan_number=pan_number).exists():
            messages.error(request, f"pan number '{pan_number}' is already in use. Please use a different pan number.")
            return redirect("add_staff")

        if Staff.objects.filter(national_id_number=national_id_number).exists():
            messages.error(request, f"national id number '{national_id_number}' is already in use. Please use a different national id number.")
            return redirect("add_staff")


        designation_id = request.POST.get("designation", "")
        department_id = request.POST.get("department", "")
        specialist_id = request.POST.get("specialist", "")


        # Create new Staff instance
        staff = Staff(
            staff_id=staff_id,
            role=role,
            doctor_department=request.POST.get("doctor_department", ""),
            first_name=first_name,
            designation=Designation.objects.get(id=designation_id) if designation_id else None,
            department=Department.objects.get(id=department_id) if department_id else None,
            specialist=Specialist.objects.get(id=specialist_id) if specialist_id else None,
            last_name=request.POST.get("last_name", ""),
            father_name=request.POST.get("father_name", ""),
            mother_name=request.POST.get("mother_name", ""),
            gender=gender,
            marital_status=request.POST.get("marital_status", ""),
            blood_group=request.POST.get("blood_group", ""),
            dob=dob, 
            date_of_joining=doj, 
            phone=request.POST.get("phone", ""),
            emergency_contact=request.POST.get("emergency_contact", ""),
            email=email,
            current_address=request.POST.get("current_address", ""),
            permanent_address=request.POST.get("permanent_address", ""),
            qualification=request.POST.get("qualification", ""),
            work_experience=work_experience,
            specialization=request.POST.get("specialization", ""),
            note=request.POST.get("note", ""),
            pan_number= pan_number,
            national_id_number=national_id_number,
            local_id_number=request.POST.get("local_id", ""),
            reference_contact=request.POST.get("reference_contact", ""),
        )

        # Handle Photo Upload
        if "photo" in request.FILES:
            staff.photo = request.FILES["photo"]

        # Save to database
        staff.save()


        StaffDetailsHistory.objects.create(
            staff=staff,
            action="Created",
            done_by=request.user.username,  
        )



        # Get and validate Payroll Details
        epf_no = request.POST.get("epf_no", "").strip()
        basic_salary = request.POST.get("basic_salary", "0").strip()
        contract_type = request.POST.get("contract_type", "").strip()
        work_shift = request.POST.get("work_shift", "").strip()
        work_location = request.POST.get("work_location", "").strip()

        # Convert salary to float safely
        try:
            basic_salary = float(basic_salary)
        except ValueError:
            basic_salary = 0.0  # Default to 0 if invalid

        # Save Payroll Details only if required fields are provided
        if epf_no and basic_salary and contract_type:
            StaffPayroll.objects.create(
                staff=staff,
                epf_no=epf_no,
                basic_salary=basic_salary,
                contract_type=contract_type,
                work_shift=work_shift,
                work_location=work_location,
            )


        # Save Leave Details based on LeaveType model dynamically
        for leave_type in LeaveType.objects.all():
            leave_count = request.POST.get(f"leave_{leave_type.id}", "0").strip()
            leave_count = int(leave_count) if leave_count.isdigit() else 0  

            StaffLeaves.objects.create(
                staff=staff,
                leave_type=leave_type,
                leave_count=leave_count
            )

        account_title = request.POST.get("account_title", "").strip()
        bank_account_no = request.POST.get("bank_account_no", "").strip()
        bank_name = request.POST.get("bank_name", "").strip()
        ifsc_code = request.POST.get("ifsc_code", "").strip()
        bank_branch_name = request.POST.get("bank_branch_name", "").strip()

        # Save Bank Account Details only if essential fields are provided
        if account_title and bank_account_no and bank_name:
            StaffBankAccount.objects.create(
                staff=staff,
                account_title=account_title,
                bank_account_no=bank_account_no,
                bank_name=bank_name,
                ifsc_code=ifsc_code,
                bank_branch_name=bank_branch_name,
            )

        facebook_url = request.POST.get("facebook_url", "").strip()
        twitter_url = request.POST.get("twitter_url", "").strip()
        linkedin_url = request.POST.get("linkedin_url", "").strip()
        instagram_url = request.POST.get("instagram_url", "").strip()

        # Save Social Media Links
        StaffSocialMediaLinks.objects.create(
            staff=staff,
            facebook_url=facebook_url,
            twitter_url=twitter_url,
            linkedin_url=linkedin_url,
            instagram_url=instagram_url,
        )

        # Process Uploaded Documents
        for file_field in ["resume", "joining_letter", "resignation_letter", "other_documents"]:
            uploaded_file = request.FILES.get(file_field)
            if uploaded_file:
                document_title = file_field.replace("_", " ").title()  # Format title
                StaffDocuments.objects.create(
                    staff=staff,
                    title=document_title,
                    document=uploaded_file
                )


        return redirect("hr_staff")

    return render(request, 'add_staff.html', {
        'query': query,
        'sort_field': sort_field,
        'sort_order': sort_order,
        'template_name': template_name,
        'leave_types': leave_types,
        'departments': departments,
        'specialists': specialists,
        'designations': designations,
    })

# Helper functions
def safe_int(value, default=0):
    """Converts a value to an integer if possible; otherwise, returns the default value."""
    return int(value) if value and value.isdigit() else default

def safe_float(value, default=0.0):
    """Converts a value to a float if possible; otherwise, returns the default value."""
    try:
        return float(value) if value else default
    except ValueError:
        return default

def edit_staff(request, staff_id):
    query = request.GET.get('query', '')
    sort_field = request.GET.get('sort_field', '-id')
    sort_order = request.GET.get('sort', 'asc')

    staff = get_object_or_404(Staff, id=staff_id)
    departments = Department.objects.all()  
    designations = Designation.objects.all()
    specialists = Specialist.objects.all()

    role_name = request.session.get('role', '')
    document_titles = ["Resume", "Joining Letter", "Resignation Letter", "Other Documents"]

    role_templates = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Doctor': 'dashboard_doctor.html',
        'Admin': 'dashboard_admin.html',
        'Pathologist': 'dashboard_pathologist.html',
        'Radiologist': 'dashboard_radiologist.html',
        'Receptionist': 'dashboard_receptionist.html',
        'Nurse': 'dashboard_nurse.html',
        'Head Nurse': 'dashboard_headnurse.html',
        'Accountant': 'dashboard_accountant.html',
    }
    
    template_name = role_templates.get(role_name, 'index.html')

    payroll = staff.payrolls.first()
    bank = staff.bank_accounts.first()
    social_links = staff.social_media_links.first()
    leave_types = LeaveType.objects.all()
    staff_leaves = {str(leave.leave_type.id): leave.leave_count for leave in staff.leaves.all()}
    leave_data = [
        {"id": leave.id, "name": leave.leave_type, "count": staff_leaves.get(str(leave.id), 0)}
        for leave in leave_types
    ]

    staff_id = request.POST.get("staff_id")


    if request.method == "POST":
        # Update Staff Basic Details
        staff.staff_id=staff_id
        staff.role = request.POST.get("role", staff.role)
        staff.doctor_department = request.POST.get("doctor_department", staff.doctor_department)
        staff.first_name = request.POST.get("first_name", staff.first_name)
        staff.last_name = request.POST.get("last_name", staff.last_name)
        staff.father_name = request.POST.get("father_name", staff.father_name)
        staff.mother_name = request.POST.get("mother_name", staff.mother_name)
        staff.gender = request.POST.get("gender", staff.gender)
        staff.marital_status = request.POST.get("marital_status", staff.marital_status)
        staff.blood_group = request.POST.get("blood_group", staff.blood_group)
        staff.dob = convert_date(request.POST.get("dob")) or staff.dob
        staff.date_of_joining = convert_date(request.POST.get("doj")) or staff.date_of_joining
        staff.phone = request.POST.get("phone", staff.phone)
        staff.emergency_contact = request.POST.get("emergency_contact", staff.emergency_contact)
        staff.email = request.POST.get("email", staff.email)
        staff.current_address = request.POST.get("current_address", staff.current_address)
        staff.permanent_address = request.POST.get("permanent_address", staff.permanent_address)
        staff.qualification = request.POST.get("qualification", staff.qualification)
        staff.work_experience = safe_int(request.POST.get("work_experience", staff.work_experience))
        staff.specialization = request.POST.get("specialization", staff.specialization)
        staff.note = request.POST.get("note", staff.note)
        staff.pan_number = request.POST.get("pan_number", staff.pan_number)
        staff.national_id_number = request.POST.get("national_id", staff.national_id_number)
        staff.local_id_number = request.POST.get("local_id", staff.local_id_number)
        staff.reference_contact = request.POST.get("reference_contact", staff.reference_contact)

        designation_id = request.POST.get("designation")
        department_id = request.POST.get("department")
        specialist_id = request.POST.get("specialist")

        # Assign ForeignKey fields correctly
        staff.designation = Designation.objects.get(id=designation_id) if designation_id else None
        staff.department = Department.objects.get(id=department_id) if department_id else None
        staff.specialist = Specialist.objects.get(id=specialist_id) if specialist_id else None



        # Handle Photo Upload
        if "photo" in request.FILES:
            staff.photo = request.FILES["photo"]
        elif request.POST.get("photo_keep_existing") == "false":
            staff.photo = None  # Only remove if explicitly requested

        staff.save()

        # Save staff history
        StaffDetailsHistory.objects.create(
            staff=staff,
            action="Edited",
            done_by=request.user.username,
        )

        # Update Payroll Details (Prevent duplicate empty entry for `epf_no`)
        epf_no = request.POST.get("epf_no", "").strip()
        if epf_no:  # Ensure epf_no is not empty before updating
            payroll, _ = StaffPayroll.objects.update_or_create(
                staff=staff,
                defaults={
                    "epf_no": epf_no,
                    "basic_salary": safe_float(request.POST.get("basic_salary", staff.staffpayroll.basic_salary if hasattr(staff, 'staffpayroll') else 0.0)),
                    "contract_type": request.POST.get("contract_type", staff.staffpayroll.contract_type if hasattr(staff, 'staffpayroll') else ""),
                    "work_shift": request.POST.get("work_shift", staff.staffpayroll.work_shift if hasattr(staff, 'staffpayroll') else ""),
                    "work_location": request.POST.get("work_location", staff.staffpayroll.work_location if hasattr(staff, 'staffpayroll') else ""),
                }
            )

        # **Update Leave Details Dynamically**
        for leave_type in LeaveType.objects.all():
            leave_count = request.POST.get(f"leave_{leave_type.id}", "0").strip()
            leave_count = int(leave_count) if leave_count.isdigit() else 0  

            StaffLeaves.objects.update_or_create(
                staff=staff,
                leave_type=leave_type,
                defaults={"leave_count": leave_count}
            )




        # Update Bank Account Details
        bank_account_no = request.POST.get("bank_account_no", "").strip()
        if bank_account_no == "":
            bank_account_no = None  # Convert empty string to None to avoid duplicate constraint error

        StaffBankAccount.objects.update_or_create(
            staff=staff,
            defaults={
                "account_title": request.POST.get("account_title", "").strip(),
                "bank_account_no": bank_account_no,
                "bank_name": request.POST.get("bank_name", "").strip(),
                "ifsc_code": request.POST.get("ifsc_code", "").strip(),
                "bank_branch_name": request.POST.get("bank_branch_name", "").strip(),
            }
        )

        # Update Social Media Links
        StaffSocialMediaLinks.objects.update_or_create(
            staff=staff,
            defaults={
                "facebook_url": request.POST.get("facebook_url", ""),
                "twitter_url": request.POST.get("twitter_url", ""),
                "linkedin_url": request.POST.get("linkedin_url", ""),
                "instagram_url": request.POST.get("instagram_url", ""),
            }
        )

        # Process Uploaded Documents
        for file_field in ["resume", "joining_letter", "resignation_letter", "other_documents"]:
            uploaded_file = request.FILES.get(file_field)
            if uploaded_file:
                StaffDocuments.objects.update_or_create(
                    staff=staff,
                    title=file_field.replace("_", " ").title(),
                    defaults={"document": uploaded_file}
                )
            elif request.POST.get(f"{file_field}_keep_existing") == "false":
                StaffDocuments.objects.filter(staff=staff, title=file_field.replace("_", " ").title()).delete()

        return redirect("hr_staff")

    return render(request, 'edit_staff.html', {
        'query': query,
        'sort_field': sort_field,
        'sort_order': sort_order,
        'template_name': template_name,
        "staff": staff,
        "payroll": payroll,
        "bank": bank,
        "social_links": social_links,
        "documents": StaffDocuments.objects.filter(staff=staff),
        "leave_types": leave_types,
        "leave_data": leave_data,
        "document_titles": document_titles,  
        'departments': departments,
        'specialists': specialists,
        'designations': designations,

    })


def staff_profile(request, staff_id):
    query = request.GET.get('query', '')
    sort_field = request.GET.get('sort_field', '-id')
    sort_order = request.GET.get('sort', 'asc')

    staff = get_object_or_404(Staff, id=staff_id)
    
    role_name = request.session.get('role', '')

    role_templates = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Doctor': 'dashboard_doctor.html',
        'Admin': 'dashboard_admin.html',
        'Pathologist': 'dashboard_pathologist.html',
        'Radiologist': 'dashboard_radiologist.html',
        'Receptionist': 'dashboard_receptionist.html',
        'Nurse': 'dashboard_nurse.html',
        'Head Nurse': 'dashboard_headnurse.html',
        'Accountant': 'dashboard_accountant.html',
    }
    
    template_name = role_templates.get(role_name, 'index.html')
    
    # Retrieve related models (Ensure data exists)
    payroll = staff.payrolls.first()
    leaves = staff.leaves.first()
    bank = staff.bank_accounts.first()
    social_links = staff.social_media_links.first()
    documents = StaffDocuments.objects.filter(staff=staff)

    return render(request, "staff_profile.html", {
        'query': query,
        'sort_field': sort_field,
        'sort_order': sort_order,
        'template_name': template_name,
        "staff": staff,
        "payroll": payroll,
        "leaves": leaves,
        "bank": bank,
        "social_links": social_links,
        "documents": documents,
    })


def staff_attendance(request):
    query = request.GET.get('query', '')
    role_filter = request.GET.get('role', '')  
    sort_field = request.GET.get('sort_field', '-id')  
    sort_order = request.GET.get('sort', 'asc')
    attendance_date = request.GET.get('attendance_date', datetime.today().strftime('%Y-%m-%d'))  
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        # Handle AJAX request for filtering
        role_filter = request.GET.get('role', '')
        attendance_date = request.GET.get('attendance_date', datetime.today().strftime('%Y-%m-%d'))

        try:
            attendance_date = datetime.strptime(attendance_date, "%Y-%m-%d").date()
        except ValueError:
            attendance_date = datetime.today().date()

        # Filter staff by role
        staff_queryset = Staff.objects.all()
        if role_filter:
            staff_queryset = staff_queryset.filter(role__iexact=role_filter)

        # Fetch attendance records for the selected date
        attendance_records = {
            att.staff_id: {
                'status': att.status,
                'entry_time': att.entry_time.strftime('%H:%M') if att.entry_time else None,
                'exit_time': att.exit_time.strftime('%H:%M') if att.exit_time else None,
                'reason': att.reason
            }
            for att in StaffAttendance.objects.filter(date=attendance_date)
        }
        # Prepare staff data
        staff_data = []
        for staff in staff_queryset:
            staff_data.append({
                'id': staff.id,
                'staff_id': staff.staff_id,
                'name': f"{staff.first_name} {staff.last_name}",
                'role': staff.role,
                'attendance': attendance_records.get(staff.id, {})
            })

        return JsonResponse({'staff_data': staff_data})



    # Determine the template based on session role
    role_name = request.session.get('role', '')

    template_mapping = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Doctor': 'dashboard_doctor.html',
        'Admin': 'dashboard_admin.html',
        'Pathologist': 'dashboard_pathologist.html',
        'Radiologist': 'dashboard_radiologist.html',
        'Receptionist': 'dashboard_receptionist.html',
        'Nurse': 'dashboard_nurse.html',
        'Head Nurse': 'dashboard_headnurse.html',
        'Patient': 'dashboard_patient.html',
        'Accountant': 'dashboard_accountant.html',
    }
    template_name = template_mapping.get(role_name, 'index.html')

    # Get staff filtered by role if provided
    staff_queryset = Staff.objects.all()
    if role_filter:
        staff_queryset = staff_queryset.filter(role__iexact=role_filter)

    # Convert date to proper format
    try:
        attendance_date = datetime.strptime(attendance_date, "%Y-%m-%d").date()
    except ValueError:
        attendance_date = datetime.today().date()

    # Fetch attendance records for the selected date
    attendance_records = {att.staff_id: att for att in StaffAttendance.objects.filter(date=attendance_date)}

    if request.method == 'POST':
        attendance_date = request.POST.get('attendance_date')

        if not attendance_date:
            messages.error(request, "Please select an attendance date.")
            return redirect('staff_attendance')

        attendance_date = datetime.strptime(attendance_date, "%Y-%m-%d").date()

        for staff in staff_queryset:
            attendance_status = request.POST.get(f'attendance_{staff.id}')
            entry_time = request.POST.get(f'entry_time_{staff.id}')
            exit_time = request.POST.get(f'exit_time_{staff.id}')
            reason = request.POST.get(f'reason_{staff.id}', '')

            entry_time = datetime.strptime(entry_time, "%H:%M").time() if entry_time else None
            exit_time = datetime.strptime(exit_time, "%H:%M").time() if exit_time else None

            if attendance_status:
                existing_attendance = StaffAttendance.objects.filter(staff=staff, date=attendance_date).first()

                if existing_attendance:
                    existing_attendance.status = attendance_status
                    existing_attendance.entry_time = entry_time
                    existing_attendance.exit_time = exit_time
                    existing_attendance.reason = reason
                    existing_attendance.save()
                else:
                    StaffAttendance.objects.create(
                        staff=staff,
                        date=attendance_date,
                        status=attendance_status,
                        entry_time=entry_time,
                        exit_time=exit_time,
                        reason=reason
                    )

        request.session['success_message'] = "Attendance records have been saved successfully."
        return redirect('staff_attendance')

    # Retrieve success message from session and clear it
    success_message = request.session.pop('success_message', '')


    context = {
        'query': query,
        'sort_field': sort_field,
        'sort_order': sort_order,
        'template_name': template_name,
        'staff_list': staff_queryset,  
        'selected_role': role_filter,  
        'attendance_date': attendance_date, 
        'attendance_records': attendance_records,
        'success_message': success_message,  
    }

    return render(request, 'staff_attendance.html', context)

@csrf_exempt
def delete_staff(request, staff_id):
    if request.method == "POST":
        staff = get_object_or_404(Staff, id=staff_id)

        # Log deletion history
        StaffDetailsHistory.objects.create(
            staff=staff,
            action="Deleted",
            done_by=request.user.username,
            timestamp=timezone.now(),
        )

        # Delete related records before deleting the staff to maintain integrity
        StaffPayroll.objects.filter(staff=staff).delete()
        StaffLeaves.objects.filter(staff=staff).delete()
        StaffBankAccount.objects.filter(staff=staff).delete()
        StaffSocialMediaLinks.objects.filter(staff=staff).delete()
        StaffDocuments.objects.filter(staff=staff).delete()

        # Finally delete the staff record
        staff.delete()

        return JsonResponse({"success": True})

    return JsonResponse({"success": False, "error": "Invalid request method"}, status=400)

@csrf_exempt
def save_consultation_details(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            doctor_name = data.get("doctor_name")
            shift_id = data.get("shift_id")
            consultation_duration = data.get("consultation_duration")
            charge_category_id = data.get("charge_category")
            charge_id = data.get("charge")
            amount = data.get("amount")

            print("Received Consultation Data:", data)

            doctor_shift = DoctorShift.objects.get(name=doctor_name)
            shift = Shift.objects.get(id=shift_id)

            details, created = DoctorShiftDetails.objects.get_or_create(
                doctor_shift=doctor_shift, shift=shift
            )
            details.consultation_duration = consultation_duration
            details.charge_category_id = charge_category_id
            details.charge_id = charge_id
            details.amount = amount
            details.save()

            return JsonResponse({"success": True, "message": "Consultation details saved successfully!"})

        except (DoctorShift.DoesNotExist, Shift.DoesNotExist):
            return JsonResponse({"success": False, "message": "DoctorShift or Shift not found."})
        except Exception as e:
            return JsonResponse({"success": False, "message": str(e)})

    return JsonResponse({"success": False, "message": "Invalid request method."})

def get_consultation_details(request):
    doctor_name = request.GET.get("doctor_name")
    shift_id = request.GET.get("shift_id")

    if not doctor_name or not shift_id:
        return JsonResponse({"success": False, "message": "Missing parameters."})

    try:
        doctor_shift = DoctorShift.objects.get(name=doctor_name)
        shift = Shift.objects.get(id=shift_id)

        details = DoctorShiftDetails.objects.filter(doctor_shift=doctor_shift, shift=shift).first()
        if not details:
            return JsonResponse({"success": False, "message": "No consultation details found."})

        return JsonResponse({
            "success": True,
            "consultation_duration": details.consultation_duration,
            "charge_category_id": details.charge_category.id if details.charge_category else None,
            "charge_id": details.charge.id if details.charge else None,
            "charge_name": details.charge.charge_name if details.charge else None,
            "amount": details.amount
        })

    except (DoctorShift.DoesNotExist, Shift.DoesNotExist):
        return JsonResponse({"success": False, "message": "DoctorShift or Shift not found."})

def generate_unique_patient_id():
    last_patient_id = PatientDetails.objects.aggregate(Max('id'))['id__max']
    
    if last_patient_id:
        new_id = last_patient_id + 1
        return f"PA{new_id:04d}"
    
    return "PA0001" 
    
def get_assign_roster_details(request, id):
    assign_roster = get_object_or_404(AssignRoster, id=id)

    data = {
        "success": True,
        "roster": assign_roster.roster.id,  # Shift ID for radio selection
        "roster_id": assign_roster.roster.id,  # Selected Shift Date ID
        "staff": assign_roster.staff.id,
        "floor": assign_roster.floor.id,
        "department": assign_roster.department.id,
    }
    
    return JsonResponse(data)
    
def referral(request):
    categories = ReferralCategory.objects.all().order_by("-id")  
    referral_commissions = ReferralCommission.objects.all().order_by("-id")

    role_name = request.session.get('role', 'Guest')  # Default to 'Guest' if role is not set
    base_templates = {
        'Admin': 'dashboard_admin.html',
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Billing': 'dashboard_billing.html',
        'Receptionist': 'dashboard_receptionist.html',
        'Doctor':'dashboard_doctor.html'
    }
    base_templates = base_templates.get(role_name, 'index.html')

    return render(request, 'referral.html',{
        'categories': categories,
        'referral_commissions': referral_commissions,
        'base_templates': base_templates,
    
    })

@csrf_exempt
def add_referral_category(request):
    if request.method == "POST":
        try:
            category_names = request.POST.getlist('name[]')  # Get multiple category names
            
            # Remove empty values and trim spaces
            category_names = [name.strip() for name in category_names if name.strip()]
            
            if not category_names:
                return JsonResponse({"success": False, "error": "No valid category names provided"})

            # Bulk create categories
            new_categories = [ReferralCategory(name=name) for name in category_names]
            ReferralCategory.objects.bulk_create(new_categories, ignore_conflicts=True)

            return JsonResponse({"success": True})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})

    return JsonResponse({"success": False, "error": "Invalid request method"})

def get_referral_category(request, category_id):
    category = get_object_or_404(ReferralCategory, id=category_id)
    data = {
        'id': category.id,
        'name': category.name,
    }
    return JsonResponse(data)

@csrf_exempt
def update_referral_category(request, category_id):
    if request.method == 'POST':
        category = get_object_or_404(ReferralCategory, id=category_id)
        new_name = request.POST.get('editname')

        if not new_name:
            return JsonResponse({'success': False, 'error': 'Category name is required.'})

        # Check if the new category name already exists (excluding the current one)
        if ReferralCategory.objects.exclude(id=category_id).filter(name=new_name).exists():
            return JsonResponse({'success': False, 'error': 'This category already exists.'})

        try:
            # Update the ReferralCategory table
            old_name = category.name
            category.name = new_name
            category.save()

            # Update the ReferralCommission table
            ReferralCommission.objects.filter(category=old_name).update(category=new_name)

            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def delete_referral_category(request, category_id):
    if request.method == "POST":
        category = get_object_or_404(ReferralCategory, id=category_id)
        category.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)

@csrf_exempt
def add_referral_commission(request):
    if request.method == "POST":
        try:
            category = request.POST.get("Category")
            standard_commission = request.POST.get("StandardCommission")
            opd = request.POST.get("OPD", 0)
            ipd = request.POST.get("IPD", 0)
            pharmacy = request.POST.get("Pharmacy", 0)
            pathology = request.POST.get("Pathology", 0)
            radiology = request.POST.get("Radiology", 0)
            blood_bank = request.POST.get("BloodBank", 0)
            ambulance = request.POST.get("Ambulance", 0)

            if not category:
                return JsonResponse({"success": False, "error": "Category is required."})

            # Convert commission values to decimals
            standard_commission = float(standard_commission) if standard_commission else None
            opd = float(opd)
            ipd = float(ipd)
            pharmacy = float(pharmacy)
            pathology = float(pathology)
            radiology = float(radiology)
            blood_bank = float(blood_bank)
            ambulance = float(ambulance)

            # Save the referral commission entry
            commission = ReferralCommission.objects.create(
                category=category,
                standard_commission=standard_commission,
                commission_for_modules=True,  # Assuming default is True
                opd=opd,
                ipd=ipd,
                pharmacy=pharmacy,
                pathology=pathology,
                radiology=radiology,
                blood_bank=blood_bank,
                ambulance=ambulance
            )

            return JsonResponse({"success": True, "message": "Referral commission added successfully."})

        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})

    return JsonResponse({"success": False, "error": "Invalid request method."})

@csrf_exempt
def delete_referral_commission(request, commission_id):
    if request.method == "POST":
        commission = get_object_or_404(ReferralCommission, id=commission_id)
        commission.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)

def get_all_referral_commissions(request):
    commissions = ReferralCommission.objects.all().values()
    return JsonResponse(list(commissions), safe=False)


def get_referral_commission(request, commission_id):
    try:
        commission = get_object_or_404(ReferralCommission, id=commission_id)
        data = {
            "success": True,
            "category": commission.category,
            "standard_commission": float(commission.standard_commission) if commission.standard_commission else None,
            "opd": float(commission.opd) if commission.opd else 0,
            "ipd": float(commission.ipd) if commission.ipd else 0,
            "pharmacy": float(commission.pharmacy) if commission.pharmacy else 0,
            "pathology": float(commission.pathology) if commission.pathology else 0,
            "radiology": float(commission.radiology) if commission.radiology else 0,
            "blood_bank": float(commission.blood_bank) if commission.blood_bank else 0,
            "ambulance": float(commission.ambulance) if commission.ambulance else 0,
        }
        return JsonResponse(data)
    except Http404:
        return JsonResponse({"success": False, "error": "Referral commission not found."}, status=404)
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)

@csrf_exempt
def update_referral_commission(request, commission_id):
    if request.method == 'POST':
        commission = get_object_or_404(ReferralCommission, id=commission_id)
        try:
            commission.category = request.POST.get('editCategory')

            standard_commission = request.POST.get('editStandardCommission')
            commission.standard_commission = float(standard_commission) if standard_commission.strip() else None

            commission.opd = float(request.POST.get('editOPD', 0))
            commission.ipd = float(request.POST.get('editIPD', 0))
            commission.pharmacy = float(request.POST.get('editPharmacy', 0))
            commission.pathology = float(request.POST.get('editPathology', 0))
            commission.radiology = float(request.POST.get('editRadiology', 0))
            commission.blood_bank = float(request.POST.get('editBloodBank', 0))
            commission.ambulance = float(request.POST.get('editAmbulance', 0))

            commission.save()
            return JsonResponse({'success': True})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=500)

    return JsonResponse({'success': False, 'error': 'Unexpected error occurred.'}, status=500)


def inventory(request):
    item_categories = ItemCategory.objects.all().order_by("-id")
    item_stores = ItemStore.objects.all().order_by("-id")  
    item_suppliers = ItemSupplier.objects.all().order_by("-id")  

    role_name = request.session.get('role', 'Guest')  # Default to 'Guest' if role is not set
    base_templates = {
        'Admin': 'dashboard_admin.html',
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Accountant' : 'dashboard_accountant.html',
        'Pharmacist' : 'dashboard_pharmacist.html',
        
    }
    base_templates = base_templates.get(role_name, 'index.html') 

    return render(request, 'inventory.html', {
        'item_categories': item_categories,
        'item_stores': item_stores,  
        'item_suppliers': item_suppliers,  
        'base_templates': base_templates,
    })

@csrf_exempt
def add_item_category(request):
    if request.method == "POST":
        try:
            category_names = request.POST.getlist('ItemCategoryname[]')  
            descriptions = request.POST.getlist('Description[]')  

            category_data = []
            for i in range(len(category_names)):
                if category_names[i].strip():  # Ensure category name is not empty
                    category_data.append(ItemCategory(item_category=category_names[i].strip(), description=descriptions[i].strip() if i < len(descriptions) else ""))

            if not category_data:
                return JsonResponse({"success": False, "error": "No valid category names provided"})

            ItemCategory.objects.bulk_create(category_data)

            return JsonResponse({"success": True})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})

    return JsonResponse({"success": False, "error": "Invalid request method"})

def get_item_category(request, id):
    category = get_object_or_404(ItemCategory, id=id)
    data = {
        'success': True,
        'category': {
            'id': category.id,
            'item_category': category.item_category,
            'description': category.description,
        }
    }
    return JsonResponse(data)

@csrf_exempt
def update_item_category(request, id):
    if request.method == 'POST':
        category = get_object_or_404(ItemCategory, id=id)
        try:
            # Update category details
            category.item_category = request.POST.get('editItemCategoryname')
            category.description = request.POST.get('editDescription')
            category.save()
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


@csrf_exempt  
def delete_item_category(request, category_id):
    if request.method == "POST":
        category = get_object_or_404(ItemCategory, id=category_id)
        category.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)

@csrf_exempt
def add_item_store(request):
    if request.method == 'POST':
        try:
            item_store_name = request.POST.get('ItemStoreName')
            item_stock_code = request.POST.get('ItemStockCode')
            description = request.POST.get('Description')

            # Validate required fields
            if not item_store_name or not item_stock_code:
                return JsonResponse({'success': False, 'error': 'Item Store Name and Item Stock Code are required'})

            # Create the ItemStore instance
            ItemStore.objects.create(
                item_store_name=item_store_name,
                item_stock_code=item_stock_code,
                description=description
            )

            return JsonResponse({'success': True})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def get_item_store(request, id):
    store = get_object_or_404(ItemStore, id=id)
    
    data = {
        'success': True,
        'store': {
            'id': store.id,
            'item_store_name': store.item_store_name,
            'item_stock_code': store.item_stock_code,
            'description': store.description
        }
    }
    return JsonResponse(data)


@csrf_exempt  # Consider removing in production, use CSRF token instead
def update_item_store(request, id):  # FIXED: Accept 'id' parameter in function
    if request.method == 'POST':
        store_name = request.POST.get('item_store_name')
        stock_code = request.POST.get('item_stock_code')
        description = request.POST.get('description', '')

        if not store_name or not stock_code:
            return JsonResponse({'success': False, 'error': 'Required fields are missing'}, status=400)

        store = get_object_or_404(ItemStore, id=id)  # FIXED: Get store by 'id' from URL
        store.item_store_name = store_name
        store.item_stock_code = stock_code
        store.description = description
        store.save()

        return JsonResponse({'success': True, 'message': 'Item updated successfully'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)

def delete_item_store(request, store_id):
    if request.method == "POST":
        store = get_object_or_404(ItemStore, id=store_id)
        store.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)


@csrf_exempt
def add_item_supplier(request):
    if request.method == 'POST':
        try:
            name = request.POST.get('name')
            phone = request.POST.get('phone')
            email = request.POST.get('email')
            contact_person_name = request.POST.get('ContactPersonName')
            contact_person_phone = request.POST.get('ContactPersonPhone')
            contact_person_email = request.POST.get('ContactPersonEmail')
            address = request.POST.get('address')
            description = request.POST.get('description')

            # Server-side validation
            if not name or not phone or not email or not contact_person_name or not contact_person_phone or not contact_person_email:
                return JsonResponse({'success': False, 'error': 'All required fields must be filled'})

           

            if len(phone) != 10 or not phone.isdigit() or len(contact_person_phone) != 10 or not contact_person_phone.isdigit():
                return JsonResponse({'success': False, 'error': 'Phone numbers must be exactly 10 digits'})

            if '@' not in email or '.' not in email or '@' not in contact_person_email or '.' not in contact_person_email:
                return JsonResponse({'success': False, 'error': 'Invalid email format'})

            # Save to database
            ItemSupplier.objects.create(
                name=name,
                phone=phone,
                email=email,
                contact_person_name=contact_person_name,
                contact_person_phone=contact_person_phone,
                contact_person_email=contact_person_email,
                address=address,
                description=description
            )

            return JsonResponse({'success': True})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def get_item_supplier(request, id):
    supplier = get_object_or_404(ItemSupplier, id=id)
    
    data = {
        'success': True,
        'supplier': {
            'id': supplier.id,
            'name': supplier.name,
            'phone': supplier.phone,
            'email': supplier.email,
            'contact_person_name': supplier.contact_person_name,
            'address': supplier.address,
            'contact_person_phone': supplier.contact_person_phone,
            'contact_person_email': supplier.contact_person_email,
            'description': supplier.description
        }
    }
    return JsonResponse(data)

@csrf_exempt  # Consider using CSRF protection in production
def update_item_supplier(request, id):
    if request.method == 'POST':
        supplier = get_object_or_404(ItemSupplier, id=id)

        supplier.name = request.POST.get('editname')
        supplier.phone = request.POST.get('editphone')
        supplier.email = request.POST.get('editemail')
        supplier.contact_person_name = request.POST.get('editContactPersonName')
        supplier.address = request.POST.get('editaddress')
        supplier.contact_person_phone = request.POST.get('editContactPersonPhone')
        supplier.contact_person_email = request.POST.get('editContactPersonEmail')
        supplier.description = request.POST.get('editdescription', '')

        supplier.save()

        return JsonResponse({'success': True, 'message': 'Supplier updated successfully'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)


def delete_item_supplier(request, supplier_id):
    if request.method == "POST":
        supplier = get_object_or_404(ItemSupplier, id=supplier_id)
        supplier.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)


def get_all_item_suppliers(request):
    suppliers = ItemSupplier.objects.values(
        "name", "phone", "email",
        "contact_person_name", "contact_person_phone", "contact_person_email",
        "address"
    )
    return JsonResponse(list(suppliers), safe=False)

@csrf_exempt
def get_charges_opd(request, category_id):
    charges = list(Charges.objects.filter(charge_category_id=category_id).values('id', 'charge_name', 'standard_charge', 'tax_percentage'))

    if not charges:
        return JsonResponse({'error': 'No charges found'}, status=404)

    return JsonResponse({'charges': charges}, safe=False)
    
def validate_staff_id(request):
    staff_id = request.GET.get("staff_id", "").strip()
    current_staff_id = request.GET.get("current_staff_id", None)  # Get current staff ID from request
    query = Staff.objects.filter(staff_id=staff_id)

    if current_staff_id:  # Exclude the current staff from validation
        query = query.exclude(id=current_staff_id)

    exists = query.exists()
    return JsonResponse({"exists": exists})


def validate_email(request):
    email = request.GET.get("email", "").strip()
    current_staff_id = request.GET.get("current_staff_id", None)
    query = Staff.objects.filter(email=email)

    if current_staff_id:
        query = query.exclude(id=current_staff_id)

    exists = query.exists()
    return JsonResponse({"exists": exists})


def validate_pan_number(request):
    pan_number = request.GET.get("pan_number", "").strip()
    current_staff_id = request.GET.get("current_staff_id", None)
    query = Staff.objects.filter(pan_number=pan_number)

    if current_staff_id:
        query = query.exclude(id=current_staff_id)

    exists = query.exists()
    return JsonResponse({"exists": exists})


def validate_national_id(request):
    national_id = request.GET.get("national_id", "").strip()
    current_staff_id = request.GET.get("current_staff_id", None)
    query = Staff.objects.filter(national_id_number=national_id)

    if current_staff_id:
        query = query.exclude(id=current_staff_id)

    exists = query.exists()
    return JsonResponse({"exists": exists})


def items(request):
    user_role = request.session.get('role', None)
    base_templates = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Admin': 'dashboard_admin.html',
        'Accountant': 'dashboard_accountant.html',
        'Pharmacist': 'dashboard_pharmacist.html'
    }
    base_template = base_templates.get(user_role, None)
    
    if not base_template:
        return redirect('loginpage')

    item_category = ItemCategory.objects.all().order_by("-id")
    items = item.objects.all().order_by("-id")

    if request.method == "POST":
        item_name = request.POST.get("item")
        item_cat_id = request.POST.get("itemCategory")
        unit = request.POST.get("unit")
        desc = request.POST.get("desc")

        slt_itemCat = ItemCategory.objects.get(id=item_cat_id)
        new_item = item.objects.create(
            item=item_name, 
            item_category=slt_itemCat.item_category, 
            unit=unit, 
            description=desc
        )

        return JsonResponse({
            "id": new_item.id,
            "item": new_item.item,
            "item_category": new_item.item_category,
            "unit": new_item.unit,
            "available_quantity": new_item.available_quantity,
            "description": new_item.description
        })

    paginator = Paginator(items, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request, "items.html", {
        "item_category": item_category,
        'items': items,
        "item": page_obj,
        "base_template": base_template
    })

def delete_item(request, i):
    try:
        itm = item.objects.get(id=i)
        itm.delete()
        return JsonResponse({"status": "success"})
    except item.DoesNotExist:
        return JsonResponse({"status": "error", "message": "Item not found"}, status=404)

def edit_item(request, i):
    try:
        itm = item.objects.get(id=i)
        if request.method == "POST":
            item_name = request.POST.get("item")
            item_cat_id = request.POST.get("itemCategory")
            unit = request.POST.get("unit")
            desc = request.POST.get("desc")

            slt_itemCat = ItemCategory.objects.get(id=item_cat_id)
            itm.item = item_name
            itm.item_category = slt_itemCat.item_category
            itm.unit = unit
            itm.description = desc
            itm.save()

            return JsonResponse({
                "status": "success",
                "id": itm.id,
                "item": itm.item,
                "item_category": itm.item_category,
                "unit": itm.unit,
                "available_quantity": itm.available_quantity,
                "description": itm.description
            })

    except item.DoesNotExist:
        return JsonResponse({"status": "error", "message": "Item not found"}, status=404)
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=500)

def check_item(request):
    name = request.GET.get('name', '').strip()
    category = request.GET.get('category', '').strip()
    unit = request.GET.get('unit', '').strip()

    if not name or not category or not unit:
        return JsonResponse({'error': "Missing required fields."})
    
    itm_cat = ItemCategory.objects.get(id=category)
    exists = item.objects.filter(item__iexact=name, item_category__iexact=itm_cat.item_category, unit__iexact=unit).exists()
    
    if exists:
        return JsonResponse({'error': "Item with the same name, category, and unit already exists."})
    
    return JsonResponse({'success': True})


def validate_item(request):
    item_name = request.GET.get('item', '').strip()
    category = request.GET.get('itemCategory', '').strip()
    unit = request.GET.get('unit', '').strip()
    exclude_id = request.GET.get('exclude_id')

    item_category = ItemCategory.objects.get(id=category) 
    if item.objects.filter(item=item_name, item_category=item_category.item_category, unit=unit).exclude(id=exclude_id).exists():
        return JsonResponse({'error': 'An item with the same name, category, and unit already exists.'})

    return JsonResponse({'success': True})


def item_stock(request):

    user_role = request.session.get('role', None)
    if user_role == 'Manager':
        base_template = 'dashboard_manager.html'
    elif user_role == 'Super Admin':
        base_template = 'dashboard_superadmin.html'
    elif user_role == 'Admin':
        base_template = 'dashboard_admin.html'
    elif user_role == 'Accountant':
        base_template = 'dashboard_accountant.html'
    elif user_role == 'Pharmacist':
        base_template = 'dashboard_pharmacist.html'
    else:
        return redirect('loginpage')

    item_category = ItemCategory.objects.all().order_by("-id")
    items = item.objects.all().order_by("-id")
    item_store = ItemStore.objects.all().order_by("-id")
    item_supplier = ItemSupplier.objects.all().order_by("-id")
    item_stock = ItemStockList.objects.all().order_by("-id")

    paginator = Paginator(item_stock, 10)

    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    if request.method == "POST":
        slt_item_cat = request.POST.get("itemCategory")
        slt_item = request.POST.get("item")
        slt_Supplier = request.POST.get("Supplier")
        slt_store = request.POST.get("store")
        slt_qnty = request.POST.get("qty")
        slt_price = request.POST.get("price")
        slt_date = request.POST.get("date")
        slt_desc = request.POST.get("desc")
        slt_doc = request.FILES.get("document")
        slt_item1 = item.objects.get(id=slt_item)
        if slt_item1.available_quantity != 0:
            slt_item1.available_quantity = slt_item1.available_quantity + int(slt_qnty)
        else:
            slt_item1.available_quantity = int(slt_qnty)
        slt_item1.save()
        if IssueItem.objects.filter(item=slt_item1).exists():
            issue = IssueItem.objects.filter(item=slt_item1)
            for i in issue:
                i.available_quantity = slt_item1.available_quantity
                i.save()
        stock = ItemStockList(item_category=slt_item_cat,item=slt_item1,supplier=slt_Supplier,store=slt_store,quantity=slt_qnty,purchase_price=slt_price,date=slt_date,description=slt_desc,document=slt_doc)
        stock.save()
        return redirect("item_stock")
    return render(request,"item_stock.html",{"item_category" :item_category, "items" :items, "item_store": item_store, "item_supplier": item_supplier, "item_stock": page_obj, "base_template":base_template})


def delete_item_stock(request, i):
    itm = ItemStockList.objects.get(id=i)
    itm.delete()
    return redirect('item_stock')


def edit_item_stock(request, i):
    itm = ItemStockList.objects.get(id=i)
    if request.method == "POST":
        itm.item_category = request.POST.get("itemCategory")
        slt_item = request.POST.get("item")
        slt_item1 = item.objects.get(id=slt_item)
        qty = request.POST.get("qty")
        if slt_item1.available_quantity != 0:
            if itm.quantity > int(qty):
                slt_item1.available_quantity = slt_item1.available_quantity - itm.quantity + int(qty)
            else:
                slt_item1.available_quantity = slt_item1.available_quantity + int(qty) - itm.quantity
            if IssueItem.objects.filter(item=slt_item1).exists():
                issue = IssueItem.objects.filter(item=slt_item1)
                for i in issue:
                    i.available_quantity = slt_item1.available_quantity
                    i.save()
        else:
            slt_item1.available_quantity = int(qty)
        itm.supplier = request.POST.get("Supplier")
        itm.store = request.POST.get("store")
        itm.quantity = qty
        itm.purchase_price = request.POST.get("price")
        itm.date = request.POST.get("date")
        desc = request.POST.get("desc")
        if desc:
            itm.description = desc
        file = request.FILES.get("document")
        if file:
            itm.document = file
        itm.item = slt_item1
        
        slt_item1.available_quantity = qty
        itm.save()
        slt_item1.save()
    return redirect("item_stock")


def check_item_stock(request):
    if request.method == "GET":
        item_id = request.GET.get("item")
        store = request.GET.get("store")
        supplier = request.GET.get("supplier")

        exists = ItemStockList.objects.filter(item_id=item_id, store=store, supplier=supplier).exists()
        return JsonResponse({"exists": exists})
    

def issue_item(request):
    user_role = request.session.get("role", None)
    if not user_role:
        return redirect("loginpage")

    base_templates = {
        "Manager": "dashboard_manager.html",
        "Super Admin": "dashboard_superadmin.html",
        "Admin": "dashboard_admin.html",
        "Accountant": "dashboard_accountant.html",
        "Pharmacist": "dashboard_pharmacist.html",
    }
    
    base_template = base_templates.get(user_role, None)
    if not base_template:
        return redirect("loginpage")

    item_category = ItemCategory.objects.all().order_by("-id")
    items = item.objects.all().order_by("-id")

    if request.method == "POST":
        user_type = request.POST.get("user_type")
        issued_by = request.POST.get("issued_by")
        issued_to = request.POST.get("issued_to")
        issue_date = request.POST.get("issue_date")
        return_date = request.POST.get("return_date")
        note = request.POST.get("note")
        item_cat = request.POST.get("itemCategory")
        itm = get_object_or_404(item, id=request.POST.get("item"))
        qty = int(request.POST.get("qty"))

        itm.available_quantity = itm.available_quantity - qty
        issue_item = IssueItem(
            user_type=user_type,
            issue_to=issued_to,
            issue_by=issued_by,
            issue_date=issue_date,
            return_date=return_date,
            note=note,
            item_category=item_cat,
            item=itm,
            quantity=qty,
            available_quantity=itm.available_quantity - qty,
        )
        issue_item.save()
        itm.save()

        return JsonResponse({
            "id": issue_item.id,
            "item": itm.item,
            "item_category": item_cat,
            "issue_date": issue_item.issue_date,
            "return_date": issue_item.return_date,
            "issue_to": f"{user_type} {issued_to}",
            "issue_by": issued_by,
            "quantity": qty,
            "note": note,
            "status": issue_item.status,
        })

    issue_items = IssueItem.objects.all().order_by("-id")
    paginator = Paginator(issue_items, 10)
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "issue_item.html",
        {"item_category": item_category, "items": items, "issue_items": page_obj, "base_template": base_template},
    )

def get_staff_by_role(request):
    user_type = request.GET.get("user_type", None)
    if user_type:
        staff_members = Staff.objects.filter(role=user_type).values("id", "first_name", "last_name")
        staff_list = [{"id": s["id"], "name": f"{s['first_name']} {s['last_name']}".strip()} for s in staff_members]
        return JsonResponse({"staff": staff_list}, safe=False)
    return JsonResponse({"staff": []}, safe=False)

def get_items_by_category(request):
    category = request.GET.get('category')
    print(f"Received Category: {category}")
    if category:

        items = item.objects.filter(item_category=category).values('id', 'item', 'available_quantity')
        return JsonResponse({"items": list(items)})
    return JsonResponse({"items": []}, safe=False)

def return_item(request, i):
    issue_item = get_object_or_404(IssueItem, id=i)
    issue_item.status = 1
    issue_item.save()

    return JsonResponse({"success": True, "id": i})

def delete_issue_item(request, i):
    if request.method == "POST":
        issue_item = get_object_or_404(IssueItem, id=i)
        issue_item.delete()
        return JsonResponse({"success": True, "item_id": i})
    
    return JsonResponse({"success": False, "error": "Invalid request"}, status=400)

def edit_issue_item(request, i):
    issue_item = get_object_or_404(IssueItem, id=i)

    if request.method == "POST":
        try:
            issue_item.user_type = request.POST.get("user_type")
            issue_item.issue_by = request.POST.get("issued_by")
            issue_item.issue_to = request.POST.get("issued_to")
            issue_item.issue_date = datetime.strptime(request.POST.get("issue_date"), "%Y-%m-%d")
            issue_item.return_date = datetime.strptime(request.POST.get("return_date"), "%Y-%m-%d")
            issue_item.note = request.POST.get("note", "")
            issue_item.item_category = request.POST.get("itemCategory")

            itm = request.POST.get("item")
            itm1 = item.objects.get(id=itm)  # Ensure correct model reference

            qty = int(request.POST.get("qty"))
            previous_qty = issue_item.quantity  # Store previous quantity

            # Adjust available quantity in item model
            if previous_qty > qty:
                itm1.available_quantity += (previous_qty - qty)
            elif previous_qty < qty:
                itm1.available_quantity -= (qty - previous_qty)

            issue_item.item = itm1
            issue_item.quantity = qty
            issue_item.available_quantity = itm1.available_quantity  # Update available_quantity

            itm1.save()  # Save updated available quantity in item model
            issue_item.save()  # Save updated issue item

            return JsonResponse({
                "success": True,
                "id": issue_item.id,
                "item": issue_item.item.item,
                "item_category": issue_item.item_category,
                "issue_date": issue_item.issue_date.strftime("%d/%m/%Y"),
                "return_date": issue_item.return_date.strftime("%d/%m/%Y"),
                "user_type": issue_item.user_type,
                "issue_to": issue_item.issue_to,
                "issue_by": issue_item.issue_by,
                "quantity": issue_item.quantity,
                "note": issue_item.note,
                "status": issue_item.status
            })
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})

    return JsonResponse({"success": False, "error": "Invalid request"})

def get_staff_by_role1(request):
    user_type = request.GET.get("user_type")
    staff = Staff.objects.filter(role=user_type).values("id", "first_name", "last_name")
    return JsonResponse({"staff": list(staff)})

def get_items_by_category1(request):
    category = request.GET.get('category')
    items = item.objects.filter(item_category=category).values('id', 'item', 'available_quantity')
    return JsonResponse({"items": list(items)})

def check_referral_category_exists(request):
    if request.method == "POST":
        data = json.loads(request.body)
        categories = data.get("categories", [])
        existing_categories = list(ReferralCategory.objects.filter(name__in=categories).values_list("name", flat=True))

        if existing_categories:
            return JsonResponse({"exists": True, "duplicate_categories": existing_categories})

    return JsonResponse({"exists": False})

def process_row(row):
    parts = row.split(",")  # Split by commas
    if len(parts) > 6:  # Ensure there are enough columns
        first_three = parts[:3]  # First 3 columns
        last_three = parts[-3:]  # Last 3 columns
        address_field = ",".join(parts[3:-3])  # Join everything in between (Address)
        return first_three + [address_field] + last_three  # Merge back
    return parts  # Return as-is if not enough columns


def get_next_case_id():
    """Fetch the last case ID and generate the next incremented value."""
    last_opd = Opd.objects.order_by('-id').first()
    if last_opd and last_opd.case_details:
        try:
            next_id = int(last_opd.case_details) + 1
        except ValueError:
            next_id = 1  # Reset if case_details is not a number
    else:
        next_id = 1  # Default starting value

    return f"{next_id:03d}"  # Format as "001", "002", etc.

def parse_sorted_data(sorted_data):
    rows = []
    if sorted_data:
        for row in sorted_data.split("|"):  # Each row is separated by "|"
            # 🔹 Split only at the first three commas
            first_three_parts = row.split(",", 3)  
            
            if len(first_three_parts) == 4:
                date_part = first_three_parts[0] + "," + first_three_parts[1]  # "Jan. 23, 2025"
                category = first_three_parts[2]  # "Activity"
                remaining_part = first_three_parts[3]  # Everything after the third comma
                
                # 🔹 Find the last two commas
                match = re.match(r"^(.*),([^,]+),([^,]+)$", remaining_part)
                if match:
                    description = match.group(1)  # Everything between 3rd and last two commas
                    last_two_fields = [match.group(2), match.group(3)]  # Last two fields
                    full_row = [date_part, category, description] + last_two_fields
                else:
                    full_row = [date_part, category] + remaining_part.split(",")  # Fallback split
                
                rows.append(full_row)
    
    return rows
    
def get_shifts1(request):
    shifts = Shift.objects.values("id", "name", "timefrom", "timeto")
    return JsonResponse(list(shifts), safe=False)
    
def get_disabled_patient(request, patient_id):
    print(f"🟢 Fetching patient details for ID: {patient_id}")  # Debug print
    
    try:
        patient = PatientDetails.objects.get(id=patient_id)
        
        data = {
            "disable_edit_id": patient.id,
            "disable_edit_name": patient.name,
            "disable_edit_guardian_name": patient.guardian_name,
            "disable_edit_gender": patient.gender,
            "disable_edit_date_of_birth": patient.date_of_birth.strftime("%Y-%m-%d") if patient.date_of_birth else "",
            "disable_edit_age": patient.age,
            "disable_edit_blood_group": patient.blood_group,
            "disable_edit_marital_status": patient.marital_status,
            "disable_edit_phone_number": patient.phone_number,
            "disable_edit_email": patient.email,
            "disable_edit_address": patient.address,
            "disable_edit_remarks": patient.remarks,
            "disable_edit_allergies": patient.allergies,
            "disable_edit_tpa": patient.tpa,  # ✅ Stored as name
            "disable_edit_tpa_id": patient.tpa_id,  # ✅ Stored as ID
            "disable_edit_tpa_validity": patient.tpa_validity.strftime("%Y-%m-%d") if patient.tpa_validity else "",
            "disable_edit_national_id": patient.national_id,
            
        }
        
        print(f"✅ Patient data fetched successfully: {data}")  # Debug print
        return JsonResponse(data)
    
    except PatientDetails.DoesNotExist:
        print("❌ Patient not found.")  # Debug print
        return JsonResponse({"error": "Patient not found"}, status=404)

@csrf_exempt
def update_disabled_patient(request):
    if request.method == "POST":
        try:
            data = request.POST
            print(f"🟢 Received form data: {data}")  # Debug print
            
            patient_id = data.get("disable_edit_patient_id")
            print(f"🔍 Looking for patient with ID: {patient_id}")  # Debug print

            patient = PatientDetails.objects.get(id=patient_id)

            # Print before update
            print(f"📌 Existing patient data before update: {patient.__dict__}")

            # Update fields
            patient.name = data.get("disable_edit_name")
            patient.guardian_name = data.get("disable_edit_guardian_name")
            patient.gender = data.get("disable_edit_gender")
            patient.date_of_birth = data.get("disable_edit_date_of_birth")
            patient.age = data.get("disable_edit_age")
            patient.blood_group = data.get("disable_edit_blood_group")
            patient.marital_status = data.get("disable_edit_marital_status")
            patient.phone_number = data.get("disable_edit_phone_number")
            patient.email = data.get("disable_edit_email")
            patient.address = data.get("disable_edit_address")
            patient.remarks = data.get("disable_edit_remarks")
            patient.allergies = data.get("disable_edit_allergies")
            patient.tpa = data.get("disable_edit_tpa")
            patient.tpa_id = data.get("disable_edit_tpa_id")
            patient.tpa_validity = data.get("disable_edit_tpa_validity")
            patient.national_id = data.get("disable_edit_national_id")
            tpa_name = request.POST.get("edit_tpa", "").strip()
            if tpa_name:
                try:
                    tpa_obj = Tpa.objects.get(name=tpa_name)
                    patient.tpa = tpa_obj.name  
                    patient.tpa_id = str(tpa_obj.id)  
                except Tpa.DoesNotExist:
                    return JsonResponse({"success": False, "error": "Selected TPA does not exist."}, status=400)
            else:
                patient.tpa = ""  # Ensure empty string if no TPA is selected
                patient.tpa_id = ""


            # Save changes
            patient.save()
            print(f"✅ Patient details updated successfully for ID: {patient_id}")  # Debug print
            
            return JsonResponse({"success": True})
        
        except PatientDetails.DoesNotExist:
            print("❌ Error: Patient not found.")  # Debug print
            return JsonResponse({"success": False, "error": "Patient not found"})
        
        except Exception as e:
            print(f"❌ Exception occurred: {e}")  # Debug print
            return JsonResponse({"success": False, "error": str(e)})

    print("❌ Invalid request method. Expected POST.")  # Debug print
    return JsonResponse({"success": False, "error": "Invalid request"})
  
def enable_patient_status(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            patient_id = data.get("patient_id")

            # Validate patient_id
            if not patient_id or not str(patient_id).isdigit():
                return JsonResponse({"status": "error", "message": "Invalid patient ID."})

            # Fetch the patient using the patient_id
            patient = PatientDetails.objects.filter(id=int(patient_id)).first()
            if patient:
                patient.is_active = True  # Set is_active to True
                patient.save()
                return JsonResponse({"status": "success", "message": "Patient enabled successfully."})
            else:
                return JsonResponse({"status": "error", "message": "Patient not found."})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})

    return JsonResponse({"status": "error", "message": "Invalid request."})
    
def generate_next_patient_id():
    """Generate the next unique sequential patient ID in the format PA0001, PA0002, ..."""
    last_valid_patient = PatientDetails.objects.filter(custom_patient_id__regex=r"PA\d{4}$") \
        .aggregate(Max('custom_patient_id'))['custom_patient_id__max']

    if last_valid_patient:
        next_id = int(last_valid_patient[2:]) + 1  # Extract numeric part and increment
    else:
        next_id = 1  # Start from PA0001 if no valid ID exists

    new_patient_id = f"PA{next_id:04d}"

    # Ensure uniqueness by checking existence in DB
    while PatientDetails.objects.filter(custom_patient_id=new_patient_id).exists():
        next_id += 1
        new_patient_id = f"PA{next_id:04d}"

    return new_patient_id
    
def get_last_case(request):
    last_case = IPD.objects.aggregate(Max('case'))['case__max']
    try:
        # Convert to int if possible; if not, default to 0.
        last_case = int(last_case) if last_case is not None else 0
    except ValueError:
        last_case = 0
    return JsonResponse({'last_case': last_case})
    

def get_prescription_details(request, case_details):
    try:
        # Fetch OPD record based on case_details
        opd_record = Opd.objects.filter(case_details=case_details).first()
        
        if not opd_record:
            return JsonResponse({"status": "error", "message": "OPD record not found"}, status=404)

        
        prescription = OPD_Prescription.objects.filter(opd=opd_record).order_by('-id').first()

        if not prescription:
            return JsonResponse({"status": "error", "message": "Prescription not found"}, status=404)

        
        medicines = OPD_Prescription_Medicines.objects.filter(opd_prescription=prescription)

      
        pathology_tests = PathologyTest.objects.filter(id__in=prescription.pathology.split(',')) if prescription.pathology else []
        pathology_names = [test.test_name for test in pathology_tests]

        
        radiology_tests = RadiologyTest.objects.filter(id__in=prescription.radiology.split(',')) if prescription.radiology else []
        radiology_names = [test.test_name for test in radiology_tests]

        
        prescription_data = {
            "header_note": prescription.header_note or "",
            "finding_category": prescription.finding_category.name if prescription.finding_category else "N/A",
            "finding_list": prescription.finding_list.name if prescription.finding_list else "N/A",
            "finding_description": prescription.finding_description or "",
            "pathology": ", ".join(pathology_names),  
            "radiology": ", ".join(radiology_names),  
            "footer_note": prescription.footer_note or "",
            "medicines": [
                {
                    "medicine": med.medicine.medicine_name if med.medicine else "N/A",
                    "dose": f"{med.dose.dose} {med.dose.unit.unit_name}" if med.dose and hasattr(med.dose, "unit") else str(med.dose.dose) if med.dose else "N/A",
                    "interval": getattr(med.interval, "interval", "N/A"),
                    "duration": getattr(med.duration, "duration", "N/A"),
                    "instruction": med.instruction or "",
                }
                for med in medicines
            ],
        }

        return JsonResponse({"status": "success", "data": prescription_data})

    except ObjectDoesNotExist:
        return JsonResponse({"status": "error", "message": "Prescription not found"}, status=404)

    except Exception as e:
        return JsonResponse({"status": "error", "message": f"An unexpected error occurred: {str(e)}"}, status=500)
        
def get_doctor_department(request):
    doctor_full_name = request.GET.get("doctor_name", "").strip()
    
    if not doctor_full_name:
        return JsonResponse({"department": "N/A"})

    # Split full name into first and last name
    name_parts = doctor_full_name.split()
    first_name = name_parts[0]
    last_name = " ".join(name_parts[1:]) if len(name_parts) > 1 else ""

    # Search using both first and last name
    staff = Staff.objects.filter(first_name=first_name, last_name=last_name).first()

    if staff:
        return JsonResponse({"department": staff.department.department or "N/A"})
    else:
        return JsonResponse({"department": "N/A"})        
        
def validate_bank_account(request):
    bank_account_no = request.GET.get("bank_account_no", "").strip()
    current_staff_id = request.GET.get("current_staff_id", None)  

    query = StaffBankAccount.objects.filter(bank_account_no=bank_account_no)

    if current_staff_id:  # Exclude the current staff's bank account
        query = query.exclude(staff__id=current_staff_id)  # Fixed filter condition

    exists = query.exists()
    return JsonResponse({"exists": exists})


def get_opd_print_data(request):
    try:
        doctor_full_name = request.GET.get("doctor_name", "").strip()
    
        if not doctor_full_name:
            return JsonResponse({"department": "N/A"})

        # Split full name into first and last name
        name_parts = doctor_full_name.split()
        first_name = name_parts[0]
        last_name = " ".join(name_parts[1:]) if len(name_parts) > 1 else ""

        # Search using both first and last name
        staff = Staff.objects.filter(first_name=first_name, last_name=last_name).first()

        if staff and staff.department:
            department = staff.department.department
        else:
            department = "Not Assigned"

        print("Department:", department)  # Debugging print

    except Exception as e:
        print("Error fetching department:", e)
        department = "Not Assigned"

    # Fetch the latest header image
    header = printOPDbill.objects.last()
    header_image_url = header.header_image.url if header and header.header_image else ""

    return JsonResponse({"department": department, "header_image": header_image_url})
    
# Abhinav M

def header_footer_death_record(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin','Doctor','Accountant','Receptionist','Billing Executive','Pharmacist','Radiologist','Pathologist','Nurse','Head Nurse']:
        return redirect('loginpage')
        
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            death = DeathFooterContent(
                header_image=header_image,
                footer_text=footer_text
            )
            death.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': death.header_image.url if death.header_image else None,
                'saved_text': death.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = DeathFooterContent.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "header_footer_death_record.html", context)

def header_footer_pathology(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin', 'Doctor', 'Accountant', 'Receptionist', 'Billing Executive', 'Pharmacist', 'Radiologist', 'Pathologist', 'Nurse', 'Head Nurse']:
        return redirect('loginpage')
    
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            pathology = PathologyFooterContent(
                header_image=header_image,
                footer_text=footer_text
            )
            pathology.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': pathology.header_image.url if pathology.header_image else None,
                'saved_text': pathology.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = PathologyFooterContent.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "header_footer_pathology.html", context)

def header_footer_radiology(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin', 'Doctor', 'Accountant', 'Receptionist', 'Billing Executive', 'Pharmacist', 'Radiologist', 'Pathologist', 'Nurse', 'Head Nurse']:
        return redirect('loginpage')
    
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            radiology = RadiologyFooterContent(
                header_image=header_image,
                footer_text=footer_text
            )
            radiology.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': radiology.header_image.url if radiology.header_image else None,
                'saved_text': radiology.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = RadiologyFooterContent.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "header_footer_radiology.html", context)

def header_footer_blood_bank(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin', 'Doctor', 'Accountant', 'Receptionist', 'Billing Executive', 'Pharmacist', 'Radiologist', 'Pathologist', 'Nurse', 'Head Nurse']:
        return redirect('loginpage')
    
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            blood_bank = BloodBankFooterContent(
                header_image=header_image,
                footer_text=footer_text
            )
            blood_bank.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': blood_bank.header_image.url if blood_bank.header_image else None,
                'saved_text': blood_bank.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = BloodBankFooterContent.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "header_footer_blood_bank.html", context)

def header_footer_ambulance(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin', 'Doctor', 'Accountant', 'Receptionist', 'Billing Executive', 'Pharmacist', 'Radiologist', 'Pathologist', 'Nurse', 'Head Nurse']:
        return redirect('loginpage')
    
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            ambulance = AmbulanceFooterContent(
                header_image=header_image,
                footer_text=footer_text
            )
            ambulance.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': ambulance.header_image.url if ambulance.header_image else None,
                'saved_text': ambulance.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = AmbulanceFooterContent.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "header_footer_ambulance.html", context)

def header_footer_discharge_card(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin', 'Doctor', 'Accountant', 'Receptionist', 'Billing Executive', 'Pharmacist', 'Radiologist', 'Pathologist', 'Nurse', 'Head Nurse']:
        return redirect('loginpage')
    
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            discharge_card = DischargeCardFooterContent(
                header_image=header_image,
                footer_text=footer_text
            )
            discharge_card.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': discharge_card.header_image.url if discharge_card.header_image else None,
                'saved_text': discharge_card.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = DischargeCardFooterContent.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "header_footer_discharge_card.html", context)

def header_footer_opd_antenatal_finding(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin', 'Doctor', 'Accountant', 'Receptionist', 'Billing Executive', 'Pharmacist', 'Radiologist', 'Pathologist', 'Nurse', 'Head Nurse']:
        return redirect('loginpage')
    
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            opd_antenatal_finding = OPDAntenatalFindingFooterContent(
                header_image=header_image,
                footer_text=footer_text
            )
            opd_antenatal_finding.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': opd_antenatal_finding.header_image.url if opd_antenatal_finding.header_image else None,
                'saved_text': opd_antenatal_finding.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = OPDAntenatalFindingFooterContent.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "header_footer_opd_antenatal_finding.html", context)

def header_footer_obstetric_history(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin', 'Doctor', 'Accountant', 'Receptionist', 'Billing Executive', 'Pharmacist', 'Radiologist', 'Pathologist', 'Nurse', 'Head Nurse']:
        return redirect('loginpage')
    
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            obstetric_history = ObstetricHistoryFooterContent(
                header_image=header_image,
                footer_text=footer_text
            )
            obstetric_history.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': obstetric_history.header_image.url if obstetric_history.header_image else None,
                'saved_text': obstetric_history.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = ObstetricHistoryFooterContent.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "header_footer_obstetric_history.html", context)

def header_footer_ipd_antenatal_finding(request):
    user_role = request.session.get('role')
    if user_role not in ['Manager', 'Super Admin', 'Admin', 'Doctor', 'Accountant', 'Receptionist', 'Billing Executive', 'Pharmacist', 'Radiologist', 'Pathologist', 'Nurse', 'Head Nurse']:
        return redirect('loginpage')
    
    base_template = f'dashboard_{user_role.lower().replace(" ", "")}.html'
    
    if request.method == "POST":
        try:
            # Get the image and text from the form
            header_image = request.FILES.get('image1')
            footer_text = request.POST.get('text1')
            
            # Save to the database
            ipd_antenatal_finding = IPDAntenatalFindingFooterContent(
                header_image=header_image,
                footer_text=footer_text
            )
            ipd_antenatal_finding.save()
            
            return JsonResponse({
                'success': True,
                'saved_image_url': ipd_antenatal_finding.header_image.url if ipd_antenatal_finding.header_image else None,
                'saved_text': ipd_antenatal_finding.footer_text
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Fetch the latest entry
    latest = IPDAntenatalFindingFooterContent.objects.last()
    context = {
        'base_template': base_template,
        'saved_image_url': latest.header_image.url if latest and latest.header_image else None,
        'saved_text': latest.footer_text if latest else '',
    }
    return render(request, "header_footer_ipd_antenatal_finding.html", context)    
    
#End

# Radiology Bill Part
def radiology_bills(request):
    query = request.GET.get('query', '')
    tpa=Tpa.objects.all()
    patient=PatientDetails.objects.all()
    test=RadiologyTest.objects.all()
    staff=Staff.objects.filter(role='doctor')
    testbill=RadiologyTestBill.objects.all().prefetch_related('radiologytestbill').order_by('-id')
    transactions = RadiologyTestTransactions.objects.filter(radiology_test_bill__in=testbill).order_by('-id') # Only transactions related to testbill
    today=date.today()
    first_transaction=RadiologyTestTransactions.objects.filter(radiology_test_bill__in=testbill).order_by('-id').first()
    paymentreceipt=printpaymentreciept.objects.last()

    for bill in testbill:
        bill.balance = bill.net_amount - bill.cash_amount
        bill.first_transaction = RadiologyTestTransactions.objects.filter(radiology_test_bill=bill).first()

    

     # Get the selected records per page from request (default to 10)
    records_per_page = request.GET.get('records_per_page', 5)
    
    # Handle "All" case
    if records_per_page == "all":
        records_per_page = RadiologyTestBill.objects.count()
    else:
        records_per_page = int(records_per_page)

    if query:
        testbill = testbill.filter(
            Q(test_name__icontains=query) | 
            Q(test_type__icontains=query) | 
            Q(category_name__icontains=query) | 
            Q(sub_category__icontains=query)
        )

    # Paginate the results
    paginator = Paginator(testbill, records_per_page)  # Show 10 items per page
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)


    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Radiologist':
        template_name = 'dashboard_radiologist.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Nurse':
        template_name = 'dashboard_nurse.html'
    elif role_name == 'Head Nurse':
        template_name = 'dashboard_headnurse.html'
    else:
        template_name = 'index.html'
    
    return render(request,'radiology_bills.html',{'testbill':page_obj,'tpa':tpa,'patient':patient,'rtest':test,
                                                  'template_name':template_name,'staff':staff,'query': query,'page_object':page_obj,
                                                  'records_per_page': records_per_page,'transactions':transactions,'today':today,
                                                  'firsttrans':first_transaction,'Receipt':paymentreceipt})



# def generate_patient_id():
#     last_patient = PatientDetails.objects.aggregate(Max('custom_patient_id'))
#     last_id = last_patient['custom_patient_id__max']

#     if last_id and isinstance(last_id, str):
#         match = re.search(r'PA(\d+)', last_id)  # Extract numeric part
#         if match:
#             numeric_part = int(match.group(1))  # Convert extracted number to int
#             new_id = f"PA{numeric_part + 1:04d}"  # Increment and format with leading zeros
#         else:
#             new_id = "PA0001"  # Fallback if extraction fails
#     else:
#         new_id = "PA0001"  # First patient

#     return new_id

def generate_patient_id():
    last_patient = PatientDetails.objects.aggregate(Max('custom_patient_id'))
    last_id = last_patient['custom_patient_id__max']

    if last_id and isinstance(last_id, str):
        match = re.search(r'PA(\d+)', last_id)  # Extract numeric part
        if match:
            numeric_part = int(match.group(1))  # Convert extracted number to int
            new_id = f"PA{numeric_part + 1:04d}"  # Increment and format with leading zeros
        else:
            new_id = "PA0001"  # Fallback if extraction fails
    else:
        new_id = "PA0001"  # First patient

    return new_id

def add_patient_details(request):
    if request.method=='POST':
        name=request.POST.get('name')
        guardian_name=request.POST.get('gname')
        gender=request.POST.get('gender')
        date_of_birth=request.POST.get("dob")
        years, months, days = calculate_dob(date_of_birth)
        blood_group=request.POST.get('blood')
        marital_status=request.POST.get('mstatus')
        photo=request.FILES.get('img')
        phone_number=request.POST.get('contact')
        email=request.POST.get('email')
        address=request.POST.get('address')
        remarks=request.POST.get('remarks')
        allergies=request.POST.get('allergy')
        tpa=request.POST.get('tpa')
        tpa_id=request.POST.get('tpaid')
        tpa_validity=request.POST.get('validity')
        national_id=request.POST.get('idno')
        alternative_number=request.POST.get('altno')

        custompatientid=generate_patient_id()

        if len(phone_number)<10 or not phone_number.isdigit():
            messages.error(request, "Phone number must contain 10 digits or only digits are allowed")
            return redirect('radiology_bills')
        
         # Validate email using regex
        if email and not is_valid_email(email):
            messages.error(request, "Invalid email format")
            return redirect('radiology_bills')

        patient=PatientDetails(name=name,guardian_name=guardian_name,gender=gender,
                               date_of_birth=date_of_birth,age=f"{years}",blood_group=blood_group,
                               marital_status=marital_status,photo=photo,phone_number=phone_number,email=email,address=address,
                               remarks=remarks,allergies=allergies,tpa=tpa,tpa_id=tpa_id,tpa_validity=tpa_validity,
                               national_id=national_id,alternative_number=alternative_number,custom_patient_id=custompatientid)
        patient.save()
        messages.success(request,'Patient Details Added Sucessfully')
        return redirect('radiology_bills')

    return render(request,'radiology_bills.html')

def is_valid_email(email):
    """Check if email format is valid using regex"""
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(email_regex, email)
        
def calculate_dob(dob):
    today = date.today()
    dob = datetime.strptime(dob, "%Y-%m-%d").date()
    
    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    if days < 0:
        months -= 1
        days += 30  # Approximate days in a month
    if months < 0:
        years -= 1
        months += 12

    return years, months, days
    
def get_next_bill_number(request):
    last_bill = RadiologyTestBill.objects.order_by('-id').first()
    next_bill_no = f"RADIO{(last_bill.id + 1) if last_bill else 1:04d}"
    return JsonResponse({"bill_no": next_bill_no})

def add_radiology_test_bill(request):
    if request.method == 'POST':
        try:
            patient_id = request.POST.get('patientid')
            test_name = request.POST.get('test_name[]')
            report_days = request.POST.get('report_days[]')
            report_date = date.today()
            tax = request.POST.get('tax[]')
            amount = request.POST.get('amount[]')
            referral_doctor = request.POST.get('referral_doctor')
            # doctor_id = request.POST.get('doctor_id')
            note = request.POST.get('note')
            previous_report_value = request.POST.get('previous_report_value')
            total = request.POST.get('total')
            discount = request.POST.get('discount')
            tax_amount = request.POST.get('tax_Amount')
            net_amount = request.POST.get('netAmount')
            payment_mode = request.POST.get('paymentMode')
            payment_amount = request.POST.get('paymentAmount')

            # Get related objects
            patient = PatientDetails.objects.get(id=patient_id)

            # doctor = Doctor.objects.get(id=doctor_id) if doctor_id else None

            # Generate Bill Number
            last_bill = RadiologyTestBill.objects.order_by('-id').first()
            bill_no = f"RADIO{(last_bill.id + 1) if last_bill else 1:04d}"

            test = RadiologyTest.objects.get(test_name=test_name)

            radiology_test_bill=RadiologyTestBill.objects.create(
                    bill_no=bill_no,
                    case_id=patient.opd_set.first().case_details if patient.opd_set.first() else patient.ipd_set.first().case if patient.ipd_set.first() else "N/A",
                    test_name=test_name,
                    report_days=int(report_days) if report_days else 0,
                    report_date=report_date,
                    tax=float(tax) if tax else 0.00,
                    amount=float(amount) if amount else 0.00,
                    referral_doctor=referral_doctor,
                    # doctor=doctor,
                    note=note,
                    previous_report_value=previous_report_value,
                    total=float(total) if total else 0.00,
                    discount=float(discount) if discount else 0.00,
                    tax_amount=float(tax_amount) if tax_amount else 0.00,
                    net_amount=float(net_amount) if net_amount else 0.00,
                    payment_mode=payment_mode,
                    cash_amount=float(payment_amount) if payment_amount else 0.00,
                    radiology_test=test,
                    patient=patient
                )
            radiology_test_bill.save()

            # Radiology Test Payments

            # Get multiple test entries
            test_names = request.POST.getlist('test_name[]')
            report_days = request.POST.getlist('report_days[]')
            report_dates = request.POST.getlist('report_date[]')
            taxes = request.POST.getlist('tax[]')
            amounts = request.POST.getlist('amount[]')

            # Save each test entry as a single record
            for i in range(len(test_names)):
                test_name = test_names[i]
                report_day = report_days[i]
                report_date = report_dates[i]
                tax = taxes[i]
                amount = amounts[i]

                test = RadiologyTest.objects.get(test_name=test_name)


                # Save the bill
                radiology_bill = RadiologyTestPayment.objects.create(
                    bill_no=bill_no,
                    case_id=patient.opd_set.first().case_details if patient.opd_set.first() else patient.ipd_set.first().case if patient.ipd_set.first() else "N/A",
                    test_name=test_name,
                    report_days=int(report_day) if report_day else 0,
                    report_date=report_date,
                    tax=float(tax) if tax else 0.00,
                    amount=float(amount) if amount else 0.00,
                    # doctor=doctor,
                    note=note,
                    total=float(total) if total else 0.00,
                    total_discount=float(discount) if discount else 0.00,
                    total_tax=float(tax_amount) if tax_amount else 0.00,
                    net_amount=float(net_amount) if net_amount else 0.00,
                    payment_mode=payment_mode,
                    paid_amount=float(payment_amount) if payment_amount else 0.00,
                    date=date.today(),
                    radiology_test=test,
                    patient=patient,
                    radiology_test_bill=radiology_test_bill
                )

                radiology_bill.save()

            # RadiologyTestTransactions
            transaction_id=generate_transaction_id()
            chequeno=request.POST.get('chequeno')
            chequedate=request.POST.get('chequedate')
            chequeimage=request.FILES.get('chequeimg')
            accno=request.POST.get('accno')
            ifsccode=request.POST.get('ifsc')
            bankname=request.POST.get('bank')
            upi=request.POST.get('upi')
            others=request.POST.get('others')
            current_date=date.today()

            transactions=RadiologyTestTransactions(transaction_id=transaction_id,date=current_date,mode=payment_mode,note=note,amount=payment_amount,
                                                   chequeno=chequeno,chequedate=chequedate,chequeimage=chequeimage,accno=accno,
                                                   ifsccode=ifsccode,bankname=bankname,upi=upi,others=others,radiology_test_bill=radiology_test_bill,
                                                   patient=patient)
            transactions.save()

            messages.success(request, "Radiology Test Bill added successfully!")

            # Check which button was clicked
            if 'save_and_print' in request.POST:
                return redirect('print_radiology_bill', bill_id=radiology_test_bill.id)
            else:
                return redirect('radiology_bills')

            # return redirect('radiology_bills') 
        
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return redirect('radiology_bills')

    return render(request, 'radiology_bills.html')

def print_radiology_bill(request, bill_id):
    # Get the saved bill details
    # bill = get_object_or_404(RadiologyTestBill, id=bill_id)
    bill=RadiologyTestBill.objects.get(id=bill_id)

    total_paid = RadiologyTestPayment.objects.filter(radiology_test_bill=bill).aggregate(total_paid_amount=models.Sum('paid_amount'))['total_paid_amount'] or 0.00

    total_net = RadiologyTestPayment.objects.filter(radiology_test_bill=bill).aggregate(total_net_amount=models.Sum('net_amount'))['total_net_amount'] or 0.00
    # Calculate balance
    # balance = bill.net_amount - total_paid
    balance=total_net-total_paid

    context = {
        'bill': bill,
        'total_paid': total_paid,
        'balance': balance
    }
    return render(request, 'print_radiology_bill.html', context)

def generate_transaction_id():
    last_transaction = RadiologyTestTransactions.objects.order_by('-id').first()
    if last_transaction and last_transaction.transaction_id.startswith("Trans"):
        last_number = int(last_transaction.transaction_id.replace("Trans", ""))
        new_number = last_number + 1
    else:
        new_number = 1
    return f"Trans{new_number:04d}"  # Ensures format like trans0001, trans0002, etc.

def save_transactions(request,id):
    if request.method=='POST':
        testbill=RadiologyTestBill.objects.get(id=id)
        patient=request.POST.get('patientid')
        patientid=PatientDetails.objects.get(id=patient)
        date=request.POST.get('date')
        amount=request.POST.get('amount')
        mode=request.POST.get('paymentMode')
        note=request.POST.get('note')
        chequeno=request.POST.get('chequeno')
        chequedate=request.POST.get('chequedate')
        chequeimage=request.FILES.get('chequeimg')
        accno=request.POST.get('accno')
        ifsccode=request.POST.get('ifsc')
        bankname=request.POST.get('bank')
        upi=request.POST.get('upi')
        others=request.POST.get('others')
        transaction_id=generate_transaction_id()

        transaction=RadiologyTestTransactions(transaction_id=transaction_id,date=date,mode=mode,note=note,amount=amount,
                                              radiology_test_bill=testbill,patient=patientid,chequeno=chequeno,chequedate=chequedate,
                                              chequeimage=chequeimage,accno=accno,ifsccode=ifsccode,bankname=bankname,
                                              upi=upi,others=others)
        transaction.save()
        return redirect('radiology_bills')
    return render(request,'radiology_bills.html')

def edit_radiology_test_bill(request, id):
    radiology_test_bill = get_object_or_404(RadiologyTestBill, id=id)

    if request.method == "POST":
        try:
            # Get form data
            patient_id = request.POST.get("editpatientid")
            print(patient_id)
            referral_doctor = request.POST.get("referral_doctor")
            note = request.POST.get("note")
            previous_report_value = request.POST.get("previous_report_value")
            total = request.POST.get("total")
            discount = request.POST.get("discount")
            tax_amount = request.POST.get("tax_Amount")
            net_amount = request.POST.get("netAmount")
            payment_mode = request.POST.get("paymentMode")
            payment_amount = request.POST.get("paymentAmount")

            # Get related patient object
            patient = get_object_or_404(PatientDetails, id=patient_id)

            # Determine case ID
            if str(patient_id) == str(radiology_test_bill.patient.id):
                case_id = radiology_test_bill.case_id  # Keep the existing case ID
            else:
                case_id = (
                    patient.opd_set.first().case_details if patient.opd_set.first()
                    else patient.ipd_set.first().case if patient.ipd_set.first()
                    else "N/A"
                )  # Fetch new case ID


            # Update RadiologyTestBill object
            radiology_test_bill.patient = patient
            radiology_test_bill.case_id=case_id
            radiology_test_bill.referral_doctor = referral_doctor
            radiology_test_bill.note = note
            radiology_test_bill.previous_report_value = previous_report_value
            radiology_test_bill.total = float(total) if total else 0.00
            radiology_test_bill.discount = float(discount) if discount else 0.00
            radiology_test_bill.tax_amount = float(tax_amount) if tax_amount else 0.00
            radiology_test_bill.net_amount = float(net_amount) if net_amount else 0.00
            radiology_test_bill.payment_mode = payment_mode
            radiology_test_bill.cash_amount = float(payment_amount) if payment_amount else 0.00
            radiology_test_bill.save()

            # Update test details
            # test_ids = request.POST.getlist("test_id[]")
            # test_names = request.POST.getlist("test_name[]")
            # report_days = request.POST.getlist("report_days[]")
            # report_dates = request.POST.getlist("report_date[]")
            # taxes = request.POST.getlist("tax_amount[]")
            # amounts = request.POST.getlist("amount[]")

            # for i, test_id in enumerate(test_ids):
            #     test = get_object_or_404(RadiologyTestPayment, id=test_id)
            #     test_name = test_names[i]
            #     test_model = get_object_or_404(RadiologyTest, test_name=test_name)

            #     test.test_name = test_name
            #     test.report_days = int(report_days[i]) if report_days[i] else 0
            #     test.report_date = report_dates[i]
            #     test.tax = float(taxes[i]) if taxes[i] else 0.00
            #     test.amount = float(amounts[i]) if amounts[i] else 0.00
            #     test.radiology_test = test_model
            #     test.note=note
            #     test.case_id=case_id
            #     test.save()

            # Get updated test details
            test_ids = request.POST.getlist("test_id[]")
            test_names = request.POST.getlist("test_name[]")
            report_days = request.POST.getlist("report_days[]")
            report_dates = request.POST.getlist("report_date[]")
            taxes = request.POST.getlist("tax_amount[]")
            amounts = request.POST.getlist("amount[]")
            billno = request.POST.get('billno')

            # Delete existing test details for the specific bill
            RadiologyTestPayment.objects.filter(radiology_test_bill=id).delete()

            # Recreate test details for the specific bill
            for i in range(len(test_names)):
                test_name = test_names[i]
                test_model = get_object_or_404(RadiologyTest, test_name=test_name)

                RadiologyTestPayment.objects.create(
                    bill_no=billno,
                    test_name=test_name,
                    report_days=int(report_days[i]) if report_days[i] else 0,
                    report_date=report_dates[i],
                    tax=float(taxes[i]) if taxes[i] else 0.00,
                    amount=float(amounts[i]) if amounts[i] else 0.00,
                    radiology_test=test_model,
                    note=note,
                    case_id=case_id,
                    total=float(total) if total else 0.00,
                    total_discount=float(discount) if discount else 0.00,
                    total_tax=float(tax_amount) if tax_amount else 0.00,
                    net_amount=float(net_amount) if net_amount else 0.00,
                    payment_mode=payment_mode,
                    paid_amount=float(payment_amount) if payment_amount else 0.00,
                    date=date.today(),
                    patient=patient,
                    radiology_test_bill=radiology_test_bill
                )


            # Update payment transaction
            transaction = RadiologyTestTransactions.objects.filter(radiology_test_bill=radiology_test_bill).first()
            chequeno=request.POST.get('chequeno')
            chequedate=request.POST.get('chequedate')
            chequeimage=request.FILES.get('chequeimg')
            accno=request.POST.get('accno')
            ifsccode=request.POST.get('ifsc')
            bankname=request.POST.get('bank')
            upi=request.POST.get('upi')
            others=request.POST.get('others')

            if transaction:
                transaction.mode = payment_mode
                transaction.amount = float(payment_amount) if payment_amount else 0.00
                transaction.note = note
                transaction.chequeno=chequeno
                transaction.chequedate=chequedate
                transaction.chequeimage=chequeimage
                transaction.accno=accno
                transaction.ifsccode=ifsccode
                transaction.bankname=bankname
                transaction.upi=upi
                transaction.others=others
                transaction.save()

            messages.success(request, "Radiology Test Bill updated successfully!")
            return redirect("radiology_bills")

        except Exception as e:
            messages.error(request, f"Error updating bill: {str(e)}")
            return redirect("radiology_bills")

    return render(request, "radiology_bills.html", {"radiology_test_bill": radiology_test_bill})


def delete_test_bill(request,id):
    test_bill_id=RadiologyTestPayment.objects.filter(radiology_test_bill=id)
    test_bill_id.delete()

    test_id=RadiologyTestBill.objects.get(id=id)
    test_id.delete()

    return redirect('radiology_bills')
    

def OT(request):
    operation_categories = OperationCategory.objects.all().order_by("-id")   
    operation_names = OperationName.objects.all().order_by("-id")  

    role_name = request.session.get('role', 'Guest')  # Default to 'Guest' if role is not set
    base_templates = {
        'Admin': 'dashboard_admin.html',
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Head Nurse': 'dashboard_headnurse.html',
        'Doctor':'dashboard_doctor.html'
    }
    base_templates = base_templates.get(role_name, 'index.html')

    return render(request, 'OT.html', {
        'operation_categories': operation_categories,
        'operation_names': operation_names,
        'base_templates': base_templates,
    })


@csrf_exempt
def add_operation_category(request):
    if request.method == 'POST':
        category_name = request.POST.get('Category', '').strip()

        # Check if category is empty
        if not category_name:
            return JsonResponse({'success': False, 'error': 'Operation Category is required'})

        # Check if category already exists
        if OperationCategory.objects.filter(operation_category__iexact=category_name).exists():
            return JsonResponse({'success': False, 'error': 'This category already exists'})

        # Save the category
        OperationCategory.objects.create(operation_category=category_name)
        return JsonResponse({'success': True})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def get_operation_category(request, id):
    category = get_object_or_404(OperationCategory, id=id)
    data = {
        'success': True,
        'category': {
            'id': category.id,
            'name': category.operation_category
        }
    }
    return JsonResponse(data)


@csrf_exempt
def update_operation_category(request, id):
    if request.method == 'POST':
        data = json.loads(request.body)
        new_category_name = data.get('operation_category', '').strip()

        if not new_category_name:
            return JsonResponse({'success': False, 'error': 'Required fields are missing'}, status=400)

        # Fetch the existing category
        category = get_object_or_404(OperationCategory, id=id)
        old_category_name = category.operation_category  # Store old category name

        # Check for duplicate category (excluding the current category)
        if OperationCategory.objects.exclude(id=id).filter(operation_category=new_category_name).exists():
            return JsonResponse({'success': False, 'error': 'Category already exists'}, status=400)

        # Update the category name in OperationCategory table
        category.operation_category = new_category_name
        category.save()

        # Update all matching operation categories in OperationName table
        OperationName.objects.filter(operation_category=old_category_name).update(operation_category=new_category_name)

        return JsonResponse({'success': True, 'message': 'Operation category updated successfully'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)


@csrf_exempt  
def delete_operation_category(request, category_id):
    if request.method == "POST":
        category = get_object_or_404(OperationCategory, id=category_id)
        category.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)


@csrf_exempt
def add_operation_name(request):
    if request.method == 'POST':
        operation_category_id = request.POST.get('operation_category')
        operation_name = request.POST.get('operation_name').strip()

        if not operation_category_id or not operation_name:
            return JsonResponse({'success': False, 'error': 'All fields are required'})

        try:
            # Fetch the category name using the provided category ID
            category = OperationCategory.objects.get(id=operation_category_id)
            category_name = category.operation_category  # Getting category name

            # Check for duplicate operation name under the same category
            if OperationName.objects.filter(operation_name=operation_name, operation_category=category_name).exists():
                return JsonResponse({'success': False, 'duplicate': True, 'error': 'Operation Name already exists in this category'})

            # Save to database
            OperationName.objects.create(operation_name=operation_name, operation_category=category_name)

            return JsonResponse({'success': True})

        except OperationCategory.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid Operation Category'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def get_operation_name(request, id):
    operation = get_object_or_404(OperationName, id=id)

    # Find the category object by name (assuming it's stored as a string)
    try:
        category = OperationCategory.objects.get(operation_category=operation.operation_category)
        category_id = category.id
    except OperationCategory.DoesNotExist:
        category_id = None  # Handle missing category

    data = {
        'success': True,
        'operation': {
            'id': operation.id,
            'operation_name': operation.operation_name,
            'operation_category_id': category_id,  # Send ID for the dropdown
            'operation_category_name': operation.operation_category  # Send Name for display
        }
    }
    return JsonResponse(data)

@csrf_exempt
def update_operation_name(request, id):
    if request.method == 'POST':
        category_id = request.POST.get('operation_category')  # Get category ID from the form
        name = request.POST.get('operation_name')

        if not category_id or not name:
            return JsonResponse({'success': False, 'error': 'Required fields are missing'}, status=400)

        # Fetch the category name from the OperationCategory model
        try:
            category = OperationCategory.objects.get(id=category_id).operation_category
        except OperationCategory.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Invalid category selected'}, status=400)

        # Check if the operation name already exists under the same category
        if OperationName.objects.filter(operation_category=category, operation_name=name).exclude(id=id).exists():
            return JsonResponse({'success': False, 'error': 'Operation name for this category already exists'}, status=400)

        operation = get_object_or_404(OperationName, id=id)
        operation.operation_category = category  # Assign category name instead of ID
        operation.operation_name = name
        operation.save()

        return JsonResponse({'success': True, 'message': 'Operation updated successfully'})

    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)

def delete_operation_name(request, operation_id):
    if request.method == "POST":
        operation = get_object_or_404(OperationName, id=operation_id)
        operation.delete()
        return JsonResponse({'success': True})
    
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)


def adminpathology_view(request):
    user_role = request.session.get('role', '')

    role_templates = {
        'Manager': 'dashboard_manager.html',
        'Super Admin': 'dashboard_superadmin.html',
        'Admin': 'dashboard_admin.html',
        'Doctor': 'dashboard_doctor.html',
        'Radiologist': 'dashboard_radiologist.html',
        'Pathologist': 'dashboard_pathologist.html',
        'Nurse': 'dashboard_nurse.html',
        'Head Nurse': 'dashboard_headnurse.html',
    }

    base_template = role_templates.get(user_role)

    if not base_template:
        return redirect('loginpage')

    
    categories = PathologyCategory.objects.all()
    charge_categories = ChargeCategory.objects.all()
    test_parameters = Parameter.objects.all()
    charges = Charges.objects.all()


    pathology_tests = PathologyTest.objects.all().order_by('-id')  # Sort by newest first

    
    records_per_page = request.GET.get('records_per_page', '10')  # Default 10
    page_number = request.GET.get('page', '1')  # Default 1

    try:
        if records_per_page == "all":
            records_per_page = None  # Show all records
        else:
            records_per_page = int(records_per_page)  # Convert to integer
        
        page_number = int(page_number)  # Convert page number to integer

    except ValueError:
        return redirect('adminpathology')  # Redirect if invalid input

   
    if records_per_page:
        paginator = Paginator(pathology_tests, records_per_page)
        try:
            pathology_tests_page = paginator.page(page_number)
        except PageNotAnInteger:
            pathology_tests_page = paginator.page(1)
        except EmptyPage:
            pathology_tests_page = paginator.page(paginator.num_pages)
    else:
        pathology_tests_page = pathology_tests  # Show all records if "all" is selected

    return render(request, 'admin_pathology.html', {
        'base_template': base_template,
        'categoryname': categories,
        'chargecategories': charge_categories,
        'testparameter': test_parameters,
        'pathologytest': pathology_tests_page, 
        'charges': charges,
        'page_object': pathology_tests_page, 
        'records_per_page': request.GET.get('records_per_page', '10'), 
    })


def add_pathology_test(request):
    categories = PathologyCategory.objects.all()
    charge_categories = ChargeCategory.objects.all()
    test_parameters = Parameter.objects.all()

    if request.method == "POST":
        test_name = request.POST.get('pname')
        short_name = request.POST.get('sname')
        test_type = request.POST.get('ptype')
        category_id = request.POST.get('cname')
        sub_category = request.POST.get('subcategory')
        method = request.POST.get('method')
        report_days = request.POST.get('days')
        charge_category_id = request.POST.get('ccategory')
        charge_name_id = request.POST.get('chargename')
        tax = request.POST.get('tax') or 0
        standard_charge = request.POST.get('scharge') or 0
        amount = request.POST.get('amt') or 0

        category = PathologyCategory.objects.filter(id=category_id).first()
        charge_category = ChargeCategory.objects.filter(id=charge_category_id).first()
        charge_name = Charges.objects.filter(id=charge_name_id).first()

        if not category or not charge_category or not charge_name:
            messages.error(request, "Invalid selections. Please check again.")
            return render(request, 'admin_pathology.html', {
                'categoryname': categories,
                'chargecategories': charge_categories,
                'testparameter': test_parameters
            })

        
        pathology_test = PathologyTest.objects.create(
            test_name=test_name,
            short_name=short_name,
            test_type=test_type,
            category_name=category.name,
            sub_category=sub_category,
            method=method,
            report_days=report_days,
            charge_category=charge_category.name,
            charge_name=charge_name.charge_name,
            tax=float(tax),
            standard_charge=float(standard_charge),
            amount=float(amount)
        )

       
        test_para_names = request.POST.getlist('testpara[]')
        reference_ranges = request.POST.getlist('range[]')
        report_values = request.POST.getlist('unit[]')

     
        for i in range(len(test_para_names)):
            param = Parameter.objects.filter(name=test_para_names[i]).first()

            if param:
                param.pathology_test = pathology_test  
                param.save()
            else:
              
                unit_instance = Unit.objects.filter(name=report_values[i]).first()
                range_values = reference_ranges[i].split(" - ") if " - " in reference_ranges[i] else [0, 0]

                Parameter.objects.create(
                    pathology_test=pathology_test,
                    name=test_para_names[i],
                    reference_range_from=float(range_values[0]) if range_values[0] else 0,
                    reference_range_to=float(range_values[1]) if range_values[1] else 0,
                    unit=unit_instance,
                )

        messages.success(request, "Pathology test and parameters added successfully.")
        return redirect(request.META.get('HTTP_REFERER', "adminpathology_view"))

    return render(request, 'admin_pathology.html', {
        'categoryname': categories,
        'chargecategories': charge_categories,
        'testparameter': test_parameters
    })


def get_test_parameter(request):
    test_name = request.GET.get('Id')  # Change 'Id' to 'name' if needed

    if test_name:
        parameter = Parameter.objects.filter(name=test_name).select_related('unit').first()
        
        if parameter:
            data = {
                "reference_range": f"{parameter.reference_range_from} - {parameter.reference_range_to}",
                "unit_name": parameter.unit.name if parameter.unit else "N/A"
            }
            return JsonResponse(data)
    
    return JsonResponse({"error": "Parameter not found"}, status=400)


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import PathologyTest, ChargeCategory, Charges, Parameter

def edit_test_detail(request, test_id):
    test = get_object_or_404(PathologyTest, id=test_id)
    chargecategories = ChargeCategory.objects.all()
    charges = Charges.objects.all()
    all_parameters = Parameter.objects.all()  
    selected_parameters = Parameter.objects.filter(pathology_test=test) 

    if request.method == "POST":
        test.test_name = request.POST.get("tname", "").strip()
        test.short_name = request.POST.get("sname", "").strip()
        test.test_type = request.POST.get("ttype", "").strip()
        test.category_name = request.POST.get("cname", "").strip()
        test.sub_category = request.POST.get("subcategory", "").strip()
        test.report_days = request.POST.get("days", "").strip()

       
        charge_category_id = request.POST.get("ccategory")
        charge_name_id = request.POST.get("chargename")

        if charge_category_id and charge_category_id.isnumeric():
            charge_category = ChargeCategory.objects.filter(id=int(charge_category_id)).first()
            if charge_category:
                test.charge_category = charge_category.name  

        if charge_name_id and charge_name_id.isnumeric():
            charge_name_obj = Charges.objects.filter(id=int(charge_name_id)).first()
            if charge_name_obj:
                test.charge_name = charge_name_obj.charge_name  

        test.tax = request.POST.get("tax", "").strip()
        test.standard_charge = request.POST.get("scharge", "").strip()
        test.amount = request.POST.get("amt", "").strip()
        test.save()

      
        selected_parameter_ids = request.POST.getlist("testpara[]")  # List of selected parameter IDs

      
        Parameter.objects.filter(pathology_test=test).exclude(id__in=selected_parameter_ids).update(pathology_test=None)

      
        for param_id in selected_parameter_ids:
            param = Parameter.objects.filter(id=param_id).first()
            if param:
                param.pathology_test = test  
                param.save()

        messages.success(request, "Test details updated successfully.")
        return redirect(request.META.get('HTTP_REFERER', "adminpathology_view"))

    return render(request, "admin_pathology.html", {
        "test": test,
        "chargecategories": chargecategories,
        "charges": charges,
        "all_parameters": all_parameters,  
        "selected_parameters": selected_parameters, 
    })

def delete_pathologytest_details(request, test_id):
    test = get_object_or_404(PathologyTest, id=test_id)
    test.delete()
    messages.success(request, "Test deleted successfully.")
    return redirect(request.META.get('HTTP_REFERER', "adminpathology_view"))# Ensure proper indentation

def single_module_billing(request):
    role_name = request.session.get('role', '')
    if role_name == 'Pathologist':
        template_name = 'dashboard_pathologist.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Billing':
        template_name = 'dashboard_billing.html'
    else:
        template_name = 'index.html'

    return render(request,
                  'single_module_billing.html',
                  {'template_name':template_name}
                  )


def pathology_billing(request):
    role_name = request.session.get('role', '')
    if role_name == 'Pathologist':
        template_name = 'dashboard_pathologist.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Billing':
        template_name = 'dashboard_billing.html'
    else:
        template_name = 'index.html'
   # Subquery to get the earliest report_date for each bill_no
    min_report_date_subquery = (
        PathologyTestBill.objects
        .filter(bill_no=OuterRef('bill_no'))
        .values('bill_no')
        .annotate(min_report_date=Min('report_date'))
        .values('min_report_date')[:1]
    )

    # Subquery to get the single record with min report_date and latest 'date' per bill_no
    selected_id_subquery = (
        PathologyTestBill.objects
        .filter(bill_no=OuterRef('bill_no'), report_date=Subquery(min_report_date_subquery))
        .order_by('-date')  # Pick the latest 'date' if multiple exist
        .values('id')[:1]  # Pick only one record per bill_no
    )
    # Fetch only the final records per bill_no
    pathologyTestBillObj = PathologyTestBill.objects.filter(id=Subquery(selected_id_subquery)).order_by('-id') 
    # Get total count
    total_records = pathologyTestBillObj.count()
    # Get the selected records per page from request (default to 50)
    records_per_page = request.GET.get('records_per_page', '50')
    # Ensure records_per_page is not zero
    if records_per_page.lower() == "all":
        records_per_page = total_records if total_records > 0 else 1  # Ensure at least 1

    else:
        records_per_page = int(records_per_page) if records_per_page.isdigit() else 50
        records_per_page = max(1, records_per_page)  # Ensure at least 1
    # Pagination
    paginator = Paginator(pathologyTestBillObj, records_per_page)
    page_number = request.GET.get('page', 1)
    page_object = paginator.get_page(page_number)
    return render(request,
                  'pathology_billing.html',
                  {'template_name': template_name, 'records_per_page': records_per_page, 'pathologyTest': page_object, 'page_object': page_object}
                )


def pathology_billing_add_patient(request):
    role_name = request.session.get('role', '')
    username = request.session.get('username', '')
    if role_name in ['Pathologist', 'Manager', 'Super Admin', 'Accountant', 'Admin', 'Billing']:
        tpaObj = Tpa.objects.all()
        pathologyTestObj = PathologyTest.objects.all()
        staffObj = Staff.objects.filter(role='doctor')
        case_id = generate_case_id()
        transactionId = generateTransactionId()
        printObj= PathologyFooterContent.objects.last()
        if request.method == 'POST':
            bill_no = generate_bill_number()  # Generate a unique bill number
            selectedPatientId = request.POST.get('selectedPatientId')
            patient_details_obj = PatientDetails.objects.get(id=selectedPatientId)
            test_id = request.POST.getlist("test_id[]")  # Get IDs in order from form  
            test_obj = list(PathologyTest.objects.filter(id__in=test_id))  # Convert to list  
            # Sort test_obj based on the order of test_id
            test_obj.sort(key=lambda x: test_id.index(str(x.id)))  
            report_days = request.POST.getlist("report_days[]")
            report_date = request.POST.getlist("report_date[]")
            tax = request.POST.getlist("tax[]")
            amount = request.POST.getlist("amount[]")
            doctor_id = request.POST.get('doctor_id')
            doctorObj = Staff.objects.get(id=doctor_id)
            doctor_name =  request.POST.get('doctor_name')
            total = request.POST.get('total')
            tax_amount = request.POST.get('tax_amount')
            net_amount = request.POST.get('net_amount')
            payment_mode = request.POST.get('payment_mode')
            total_amount = request.POST.get('total_amount') or "0"
            due_amount = Decimal(net_amount) - Decimal(total_amount)
            if role_name == 'Manager':
                managerObj = Manager.objects.get(username=username)
                generated_by = managerObj.full_name
            if role_name == 'Super Admin':
                superAdminObj = SuperAdmin.objects.get(username=username)
                generated_by = superAdminObj.full_name
            if role_name == 'Admin':
                adminObj = Admin.objects.get(username=username)
                generated_by = adminObj.full_name
            if role_name == 'Accountant':
                accountantObj = Accountant.objects.get(username=username)
                generated_by = f"{accountantObj.first_name or ''} {accountantObj.last_name or ''}".strip()
            if role_name == 'Billing':
                billingObj = Billing.objects.get(username=username)
                generated_by = f"{billingObj.first_name or ''} {billingObj.last_name or ''}".strip()
            if role_name == 'Pathologist':
                pathologistObj = Pathologist.objects.get(username=username)
                generated_by = f"{pathologistObj.first_name or ''} {pathologistObj.last_name or ''}".strip()
            try:
                note =  request.POST.get('note')
                previous_report_value =  request.POST.get('previous_report_value')
                discount = request.POST.get('discount') or "0"
                discount_amount = request.POST.get('discount_amount')
                cheque_no = request.POST.get('cheque_no')
                cheque_date = request.POST.get("cheque_date") if request.POST.get("cheque_date") else None
                cheque_file = request.FILES.get('cheque_file')
                bank_account_no = request.POST.get('bank_account_no')
                ifsc_code = request.POST.get('ifsc_code')
                branch_name = request.POST.get('branch_name')
                upi_id = request.POST.get('upi_id')
                other_payment_mode = request.POST.get('other_payment_mode')
                # Insert each test row as a new database entry
                for o in range(len(test_obj)):
                    if test_obj[o]:  # Avoid saving empty rows
                        PathologyTestBill.objects.create(bill_no=bill_no,
                            case_id=case_id,
                            pathology_test=test_obj[o],
                            test_name=test_obj[o].test_name,
                            report_days=int(report_days[o]),
                            report_date=report_date[o],
                            tax=Decimal(tax[o]),
                            amount=Decimal(amount[o]),
                            doctor_name=doctor_name,
                            doctor=doctorObj,
                            note=note,
                            previous_report_value=previous_report_value,
                            total=total,
                            discount=Decimal(discount),
                            discount_amount=discount_amount,
                            tax_amount=tax_amount,
                            net_amount=net_amount,
                            payment_mode=payment_mode,
                            total_amount=total_amount,
                            due_amount=due_amount,
                            patient_details=patient_details_obj,
                            generated_by=generated_by,
                            cheque_no=cheque_no,
                            cheque_date=cheque_date,
                            cheque_file=cheque_file,
                            bank_account_no=bank_account_no,
                            ifsc_code=ifsc_code,
                            branch_name=branch_name,
                            upi_id=upi_id,
                            other_payment_mode=other_payment_mode
                        )
                PathologyTestTransactions.objects.create(
                    transaction_id=transactionId,
                    mode=payment_mode,
                    note=note,
                    amount=total_amount,
                    bill_no=bill_no,
                    patient_details=patient_details_obj,
                    cheque_no=cheque_no,
                    cheque_date=cheque_date,
                    cheque_file=cheque_file,
                    bank_account_no=bank_account_no,
                    ifsc_code=ifsc_code,
                    branch_name=branch_name,
                    upi_id=upi_id,
                    other_payment_mode=other_payment_mode
                )
            finally:
                return redirect('pathology_billing')
        return render(request, 'pathology_billing_add_patient.html', {'tpa': tpaObj, 'pathology_test': pathologyTestObj, 'doctor': staffObj, 'case_id': case_id, 'print': printObj})
    else:
        return redirect('pathology_billing')


def pathlogy_billing_add_patient_check_national_id(request):
    if request.method == "POST":
        national_id = request.POST.get('national_id')
        exists = PatientDetails.objects.filter(national_id=national_id).exists()
        return JsonResponse({'exists': exists})  # Return JSON response
    return JsonResponse({'error': 'Invalid request'}, status=400)


def pathology_billing_new_patient(request):
    role_name = request.session.get('role', '')
    if role_name in ['Pathologist', 'Manager', 'Super Admin', 'Accountant', 'Admin', 'Billing']:
        if request.method == "POST":
            name = request.POST.get('name')
            gender = request.POST.get('gender')
            dob = request.POST.get('dob')
            blood_group = request.POST.get('blood_group')
            marital_status = request.POST.get('marital_status')
            phoneNumber=request.POST.get('phone')
            email=request.POST.get('email')
            address=request.POST.get('address')
            tpa = request.POST.get('tpa')
            national_id = request.POST.get('national_id')
            unique_id = generate_patient_id_for_pathology_billing()
            while PatientDetails.objects.filter(custom_patient_id=unique_id).exists():
                unique_id = generate_patient_id_for_pathology_billing()
            patientDetailsObj = PatientDetails(name=name, gender=gender, date_of_birth=dob, blood_group=blood_group, marital_status=marital_status, phone_number=phoneNumber, email=email, address=address, tpa=tpa, national_id=national_id, custom_patient_id=unique_id)
            patientDetailsObj.save()
            if dob:
                dob_date = date.fromisoformat(dob)
                today = date.today()
                delta = relativedelta(today, dob_date)
                age = f"{delta.years}-{delta.months:02d}-{delta.days:02d}"
                patientDetailsObj.age = age
                patientDetailsObj.save()
            try:
                patientDetailsObj.guardian_name = request.POST.get('guardian_name')
                patientDetailsObj.save()
                patientDetailsObj.photo = request.FILES.get('patient_photo')
                patientDetailsObj.save()
                patientDetailsObj.allergies = request.POST.get('known_allergies')
                patientDetailsObj.save()
                patientDetailsObj.remarks =  request.POST.get('remarks')
                patientDetailsObj.save()
                patientDetailsObj.tpa_id = request.POST.get('tpa_id')
                patientDetailsObj.save()
                patientDetailsObj.tpa_validity = request.POST.get('tpa_validity')
                patientDetailsObj.save()
                patientDetailsObj.alternative_number = request.POST.get('alternative_number')
                patientDetailsObj.save()
            finally:
                return redirect('pathology_billing_add_patient')
        else:
            return redirect('pathology_billing_add_patient')
    else:
        return redirect('pathology_billing')


def pathlogy_billing_search_patient(request):
    query = request.GET.get('query', '')
    patients = PatientDetails.objects.filter(name__icontains=query) | PatientDetails.objects.filter(id__icontains=query)
    results = [
        {
            "id": patient.id,
            "custom_patient_id": patient.custom_patient_id, 
            "name": patient.name, 
            "guardian_name": patient.guardian_name,
            "gender": patient.gender,
            "age": patient.age,
            "blood_group": patient.blood_group,
            "marital_status": patient.marital_status,
            "phone_number": patient.phone_number,
            "email": patient.email,
            "address": patient.address,
            "national_id": patient.national_id,
            "alternative_number": patient.alternative_number,
            "allergies": patient.allergies,
            "remarks": patient.remarks,
            "tpa": patient.tpa,
            "tpa_id": patient.tpa_id,
            "tpa_validity": patient.tpa_validity,
            "photo": patient.photo.url if patient.photo else ""
        }
        for patient in patients
    ]
    return JsonResponse(results, safe=False)


def pathologyBillReport(request, id):
    role_name = request.session.get('role', '')
    if role_name in ['Pathologist', 'Manager', 'Super Admin', 'Accountant', 'Admin', 'Billing']:
        pathologyTestBillObj = PathologyTestBill.objects.filter(bill_no=id).first()
        if pathologyTestBillObj.patient_details.age:
            years, months, days = pathologyTestBillObj.patient_details.age.split('-')
            pathologyTestBillObj.patient_details.age = f"{years} year {months} month {days} day"
        return render(request, 'pathology_bill_report.html', {'bill': pathologyTestBillObj})
    else:
        return redirect('pathology_billing')


def pathologyBillDelete(request, id):
    role_name = request.session.get('role', '')
    if role_name in ['Pathologist', 'Manager', 'Super Admin', 'Accountant', 'Admin', 'Billing']:
        pathologyTestBillObj = PathologyTestBill.objects.filter(bill_no=id)
        try:
            pathologyTestTransactionsObj = PathologyTestTransactions.objects.get(bill_no=id)
        except:
            pathologyTestTransactionsObj = None
        for b in pathologyTestBillObj:
            if b.cheque_file and os.path.isfile(b.cheque_file.path):
                os.remove(b.cheque_file.path)
        if pathologyTestTransactionsObj:
            if pathologyTestTransactionsObj.cheque_file and hasattr(pathologyTestTransactionsObj.cheque_file, 'path'):
                if os.path.isfile(pathologyTestTransactionsObj.cheque_file.path):
                    os.remove(pathologyTestTransactionsObj.cheque_file.path)
        pathologyTestBillObj.delete()
        if pathologyTestTransactionsObj:
            pathologyTestTransactionsObj.delete()
        return redirect('pathology_billing')
    else:
        return redirect('pathology_billing')


def pathology_bill_edit(request, id):
    role_name = request.session.get('role', '')
    if role_name in ['Pathologist', 'Manager', 'Super Admin', 'Accountant', 'Admin', 'Billing']:
        tpaObj = Tpa.objects.all()
        pathologyTestObj = PathologyTest.objects.all()
        staffObj = Staff.objects.filter(role='doctor')
        bill = PathologyTestBill.objects.filter(bill_no=id)
        # Fetch the first record for the given ID
        first_record = PathologyTestBill.objects.filter(bill_no=id).first()
        chequeFileBackUp = first_record.cheque_file
        bill_no = first_record.bill_no
        case_id = first_record.case_id
        try:
            pathologyTestTransactionsObj = PathologyTestTransactions.objects.get(bill_no=bill_no)
        except:
            pathologyTestTransactionsObj = None
        finally:
            generated_by = first_record.generated_by
        printEditObj= PathologyFooterContent.objects.last()
        if request.method == 'POST':
            selectedPatientId = request.POST.get('selectedPatientId')
            patient_details_obj = PatientDetails.objects.get(id=selectedPatientId)
            test_id = request.POST.getlist("test_id[]")  # Get IDs in order from form  
            test_obj = list(PathologyTest.objects.filter(id__in=test_id))  # Convert to list  
            # Sort test_obj based on the order of test_id
            test_obj.sort(key=lambda x: test_id.index(str(x.id))) 
            report_days = request.POST.getlist("report_days[]")
            report_date = request.POST.getlist("report_date[]")
            tax = request.POST.getlist("tax[]")
            amount = request.POST.getlist("amount[]")
            doctor_id = request.POST.get('doctor_id')
            doctorObj = Staff.objects.get(id=doctor_id)
            doctor_name =  request.POST.get('doctor_name')
            total = request.POST.get('total')
            tax_amount = request.POST.get('tax_amount')
            net_amount = request.POST.get('net_amount')
            payment_mode = request.POST.get('payment_mode')
            total_amount = request.POST.get('total_amount') or "0"
            due_amount = Decimal(net_amount) - Decimal(total_amount)
            try:
                note =  request.POST.get('note')
                previous_report_value =  request.POST.get('previous_report_value')
                discount = request.POST.get('discount') or "0"
                discount_amount = request.POST.get('discount_amount')
                cheque_no = request.POST.get('cheque_no')
                cheque_date = request.POST.get("cheque_date") if request.POST.get("cheque_date") else None
                cheque_file = request.FILES.get('cheque_file')
                bank_account_no = request.POST.get('bank_account_no')
                ifsc_code = request.POST.get('ifsc_code')
                branch_name = request.POST.get('branch_name')
                upi_id = request.POST.get('upi_id')
                other_payment_mode = request.POST.get('other_payment_mode')
                if cheque_file or not cheque_no:
                    for b in bill:
                        if b.cheque_file and os.path.isfile(b.cheque_file.path):
                            os.remove(b.cheque_file.path)
                    if pathologyTestTransactionsObj:
                        if pathologyTestTransactionsObj.cheque_file and hasattr(pathologyTestTransactionsObj.cheque_file, 'path'):
                            if os.path.isfile(pathologyTestTransactionsObj.cheque_file.path):
                                os.remove(pathologyTestTransactionsObj.cheque_file.path)
                bill.delete()
                if cheque_file:
                    # Insert each test row as a new database entry
                    for o in range(len(test_obj)):
                        if test_obj[o]:  # Avoid saving empty rows
                            PathologyTestBill.objects.create(bill_no=bill_no,
                                case_id=case_id,
                                pathology_test=test_obj[o],
                                test_name=test_obj[o].test_name,
                                report_days=int(report_days[o]),
                                report_date=report_date[o],
                                tax=Decimal(tax[o]),
                                amount=Decimal(amount[o]),
                                doctor_name=doctor_name,
                                doctor=doctorObj,
                                note=note,
                                previous_report_value=previous_report_value,
                                total=total,
                                discount=Decimal(discount),
                                discount_amount=discount_amount,
                                tax_amount=tax_amount,
                                net_amount=net_amount,
                                payment_mode=payment_mode,
                                total_amount=total_amount,
                                due_amount=due_amount,
                                patient_details=patient_details_obj,
                                generated_by=generated_by,
                                cheque_no=cheque_no,
                                cheque_date=cheque_date,
                                cheque_file=cheque_file,
                                bank_account_no=bank_account_no,
                                ifsc_code=ifsc_code,
                                branch_name=branch_name,
                                upi_id=upi_id,
                                other_payment_mode=other_payment_mode
                            )
                else:
                    if not cheque_no: chequeFileBackUp = None
                    # Insert each test row as a new database entry
                    for o in range(len(test_obj)):
                        if test_obj[o]:  # Avoid saving empty rows
                            PathologyTestBill.objects.create(bill_no=bill_no,
                                case_id=case_id,
                                pathology_test=test_obj[o],
                                test_name=test_obj[o].test_name,
                                report_days=int(report_days[o]),
                                report_date=report_date[o],
                                tax=Decimal(tax[o]),
                                amount=Decimal(amount[o]),
                                doctor_name=doctor_name,
                                doctor=doctorObj,
                                note=note,
                                previous_report_value=previous_report_value,
                                total=total,
                                discount=Decimal(discount),
                                discount_amount=discount_amount,
                                tax_amount=tax_amount,
                                net_amount=net_amount,
                                payment_mode=payment_mode,
                                total_amount=total_amount,
                                due_amount=due_amount,
                                patient_details=patient_details_obj,
                                generated_by=generated_by,
                                cheque_no=cheque_no,
                                cheque_date=cheque_date,
                                cheque_file=chequeFileBackUp,
                                bank_account_no=bank_account_no,
                                ifsc_code=ifsc_code,
                                branch_name=branch_name,
                                upi_id=upi_id,
                                other_payment_mode=other_payment_mode
                            )
                if pathologyTestTransactionsObj:
                    pathologyTestTransactionsObj.mode = payment_mode
                    pathologyTestTransactionsObj.patient_details = patient_details_obj
                    pathologyTestTransactionsObj.note = note
                    pathologyTestTransactionsObj.amount = total_amount
                    pathologyTestTransactionsObj.cheque_no=cheque_no
                    pathologyTestTransactionsObj.cheque_date=cheque_date
                    if cheque_file:
                        pathologyTestTransactionsObj.cheque_file=cheque_file
                    else:
                        if not cheque_no: pathologyTestTransactionsObj.cheque_file=None
                    pathologyTestTransactionsObj.bank_account_no=bank_account_no
                    pathologyTestTransactionsObj.ifsc_code=ifsc_code
                    pathologyTestTransactionsObj.branch_name=branch_name
                    pathologyTestTransactionsObj.upi_id=upi_id
                    pathologyTestTransactionsObj.other_payment_mode=other_payment_mode
                    pathologyTestTransactionsObj.save()
                else:
                    if not cheque_file and cheque_no: cheque_file = chequeFileBackUp
                    transactionId = generateTransactionId()
                    PathologyTestTransactions.objects.create(
                        transaction_id=transactionId,
                        mode=payment_mode,
                        note=note,
                        amount=total_amount,
                        bill_no=bill_no,
                        patient_details=patient_details_obj,
                        cheque_no=cheque_no,
                        cheque_date=cheque_date,
                        cheque_file=cheque_file,
                        bank_account_no=bank_account_no,
                        ifsc_code=ifsc_code,
                        branch_name=branch_name,
                        upi_id=upi_id,
                        other_payment_mode=other_payment_mode
                    )
            finally:
                return redirect('pathologyBillReport', id=id)
        else:
            return render(request, 'pathology_bill_edit.html', {'tpa': tpaObj, 'pathology_test': pathologyTestObj, 'doctor': staffObj, 'billFirst': first_record, 'bill': bill, 'print': printEditObj, 'cheque_file_url': first_record.cheque_file.url if first_record.cheque_file else ""})
    else:
        return redirect('pathology_billing')


def pathologyAddOrViewPayment(request, id):
    role_name = request.session.get('role', '')
    if role_name in ['Pathologist', 'Manager', 'Super Admin', 'Accountant', 'Admin', 'Billing']:
        pathologyTestBillObj = PathologyTestBill.objects.filter(bill_no=id).first()
        if pathologyTestBillObj.patient_details.age:
            years, months, days = pathologyTestBillObj.patient_details.age.split('-')
            pathologyTestBillObj.patient_details.age = f"{years} year {months} month {days} day"
        pathologyTestTransactionsObj = PathologyTestTransactions.objects.filter(bill_no=id).order_by('-id')
        printpaymentrecieptObj= printpaymentreciept.objects.last()
        if request.method == 'POST':
            date = request.POST.get('date')
            # Retrieve the amount from the request and convert it to Decimal
            amount = Decimal(request.POST.get('amount'))
            mode = request.POST.get('mode')
            transactionId = generateTransactionId()
            try:
                cheque_no = request.POST.get('cheque_no')
                cheque_date = request.POST.get("cheque_date") if request.POST.get("cheque_date") else None
                cheque_file = request.FILES.get('cheque_file')
                bank_account_no = request.POST.get('bank_account_no')
                ifsc_code = request.POST.get('ifsc_code')
                branch_name = request.POST.get('branch_name')
                upi_id = request.POST.get('upi_id')
                other_payment_mode = request.POST.get('other_payment_mode')
                note = request.POST.get('note')
                PathologyTestTransactions.objects.create(
                    transaction_id = transactionId,
                    date = date,
                    amount=amount,
                    mode=mode,
                    note=note,
                    bill_no=pathologyTestBillObj.bill_no,
                    patient_details=pathologyTestBillObj.patient_details,
                    cheque_no=cheque_no,
                    cheque_date=cheque_date,
                    cheque_file=cheque_file,
                    bank_account_no=bank_account_no,
                    ifsc_code=ifsc_code,
                    branch_name=branch_name,
                    upi_id=upi_id,
                    other_payment_mode=other_payment_mode
                )
                # Update total_amount and due_amount in one query
                PathologyTestBill.objects.filter(bill_no=id).update(
                    total_amount=F('total_amount') + amount,
                    due_amount=F('due_amount') - amount
                )
            finally:
                return redirect('pathologyAddOrViewPayment', id)
        else:
            return render(request, 'pathology_add_or_view_payment.html', {'bill': pathologyTestBillObj, 'transaction': pathologyTestTransactionsObj, 'print': printpaymentrecieptObj})
    else:
        return redirect('pathology_billing')


def pathologyPaymentDelete(request, id):
    role_name = request.session.get('role', '')
    if role_name in ['Pathologist', 'Manager', 'Super Admin', 'Accountant', 'Admin', 'Billing']:
        pathologyTestTransactionsObj = PathologyTestTransactions.objects.get(id=id)
        amount = pathologyTestTransactionsObj.amount
        bill_no = pathologyTestTransactionsObj.bill_no
        # Update total_amount and due_amount in one query
        PathologyTestBill.objects.filter(bill_no=bill_no).update(
            total_amount=F('total_amount') - amount,
            due_amount=F('due_amount') + amount
        )
        if pathologyTestTransactionsObj.cheque_file and hasattr(pathologyTestTransactionsObj.cheque_file, 'path'):
            if os.path.isfile(pathologyTestTransactionsObj.cheque_file.path):
                os.remove(pathologyTestTransactionsObj.cheque_file.path)
        pathologyTestTransactionsObj.delete()
        return redirect('pathologyAddOrViewPayment', pathologyTestTransactionsObj.bill_no)
    else:
        return redirect('pathology_billing')


def generate_case_id():
    # Fetch all existing case_ids from OPD, IPD, and PathologyTestBill
    case_ids = []
    
    for model, field in [(Opd, "case_details"), (IPD, "case"), (PathologyTestBill, "case_id")]:
        existing_ids = model.objects.values_list(field, flat=True)
        for case in existing_ids:
            if case and case.isdigit():  # Ensure it's numeric
                case_ids.append(int(case))  # Convert to integer

    # Determine the new case_id
    new_case_id = max(case_ids) + 1 if case_ids else 1

    # Format to 3 digits for values < 1000, otherwise keep as normal
    return f"{new_case_id:03d}" if new_case_id < 1000 else str(new_case_id)


def generate_bill_number():
    # Get the last bill from the database
    last_bill = PathologyTestBill.objects.order_by('-id').first()

    if last_bill and last_bill.bill_no.startswith("PATHOB"):
        last_number = last_bill.bill_no.replace("PATHOB", "")  # Extract numeric part
        last_number = int(last_number) if last_number.isdigit() else 0
    else:
        last_number = 0  # If no previous records

    # Increment bill number
    new_number = last_number + 1

    # Ensure correct formatting
    if new_number <= 999:
        new_bill_no = f"PATHOB{new_number:03}"  # Ensures leading zeros (e.g., PATHOB001)
    else:
        new_bill_no = f"PATHOB{new_number}"  # No leading zeros beyond 999

    return new_bill_no


def generate_patient_id_for_pathology_billing():
    # Get all IDs and extract the numeric part
    all_ids = PatientDetails.objects.values_list('custom_patient_id', flat=True)

    numeric_ids = []
    for pid in all_ids:
        match = re.search(r'PA(\d+)', pid)
        if match:
            numeric_ids.append(int(match.group(1)))  # Convert extracted number to int

    if numeric_ids:
        highest_number = max(numeric_ids)  # Get the highest number
        new_number = highest_number + 1  # Increment

        # Format properly: 4-digit padding until 9999, then no padding
        if new_number < 10000:
            new_id = f"PA{new_number:04d}"  # PA0001 → PA9999
        else:
            new_id = f"PA{new_number}"  # PA10000 → PA10001 → PA10002
    else:
        new_id = "PA0001"  # If no records exist

    return new_id


def generateTransactionId():
    """Generate a unique transaction id with an increasing-length random suffix if needed."""
    prefix = "TA"
    suffix_length = 4  # Start with a 4-character suffix

    while True:
        unique_suffix = uuid.uuid4().hex[:suffix_length].upper()  # Generate a random suffix
        transactionId = f"{prefix}-{unique_suffix}"  # Format: TA-XXXX

        if not PathologyTestTransactions.objects.filter(transaction_id=transactionId).exists():
            return transactionId  # Return if it's unique

        suffix_length += 1  # Increase length if all combinations are used


def get_pathology_billing_transaction_details(request, transaction_id):
    transaction = get_object_or_404(PathologyTestTransactions, id=transaction_id)
    
  # Fetching mode and amount from the transaction table directly
    data = {
        "mode": transaction.mode,
        "amount": transaction.amount,
    }
    return JsonResponse(data)
    
def inventory_report(request):
    role_name = request.session.get('role', '')

    if role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Accountant':
        template_name = 'dashboard_accountant.html'
    elif role_name == "Billing":
       template_name = "dashboard_billing.html"
    elif role_name == 'Pharmacist':
        template_name = 'dashboard_pharmacist.html'

    else:
        template_name = 'index.html'

    print(f"Using base template: {template_name}")
    

    return render(request,'inventory_report.html',{'template_name':template_name})


def inventory_stock_report(request):
    role_name = request.session.get('role', '')
    role_templates = {
        "Manager": "dashboard_manager.html",
        "Super Admin": "dashboard_superadmin.html",
        "Admin": "dashboard_admin.html",
        "Accountant": "dashboard_accountant.html",
        "Billing": "dashboard_billing.html",
        "Pharmacist": "dashboard_pharmacist.html"
    }
    template_name = role_templates.get(role_name, "index.html")

    # Fetch stock list and aggregate issued quantities
    stocklist = ItemStockList.objects.all().order_by('id')

    if request.method == 'POST':
        duration = request.POST.get('duration', '')  
        from_date = request.POST.get('from_date', '')  
        to_date = request.POST.get('to_date', '')

        if duration == 'today':
            today = datetime.today().date()
            stocklist = stocklist.filter(date=today)
        elif duration == 'This week':
            start_of_week = datetime.today() - timedelta(days=datetime.today().weekday())
            end_of_week = start_of_week + timedelta(days=6)
            stocklist = stocklist.filter(date__range=[start_of_week, end_of_week])
        elif duration == 'Last week':
            start_of_last_week = datetime.today() - timedelta(days=datetime.today().weekday() + 7)
            end_of_last_week = start_of_last_week + timedelta(days=6)
            stocklist = stocklist.filter(date__range=[start_of_last_week, end_of_last_week])
        elif duration == 'This month':
            start_of_month = datetime.today().replace(day=1)
            _, last_day_of_month = calendar.monthrange(datetime.today().year, datetime.today().month)
            end_of_month = datetime.today().replace(day=last_day_of_month)
            stocklist = stocklist.filter(date__range=[start_of_month, end_of_month])
        elif duration == 'Last month':
            last_month = datetime.today().replace(day=1) - timedelta(days=1)
            start_of_last_month = last_month.replace(day=1)
            _, last_day_of_last_month = calendar.monthrange(last_month.year, last_month.month)
            end_of_last_month = last_month.replace(day=last_day_of_last_month)
            stocklist = stocklist.filter(date__range=[start_of_last_month, end_of_last_month])
        elif duration == 'Last 3 months':
            start_of_3_months_ago = datetime.today() - timedelta(days=90)
            stocklist = stocklist.filter(date__gte=start_of_3_months_ago)
        elif duration == 'Last 6 months':
            start_of_6_months_ago = datetime.today() - timedelta(days=180)
            stocklist = stocklist.filter(date__gte=start_of_6_months_ago)
        elif duration == 'Last 12 months':
            start_of_12_months_ago = datetime.today() - timedelta(days=365)
            stocklist = stocklist.filter(date__gte=start_of_12_months_ago)
        elif duration == 'This year':
            start_of_year = datetime.today().replace(month=1, day=1)
            end_of_year = datetime.today().replace(month=12, day=31)
            stocklist = stocklist.filter(date__range=[start_of_year, end_of_year])
        elif duration == 'Last year':
            last_year = datetime.today().year - 1
            start_of_last_year = datetime(last_year, 1, 1)
            end_of_last_year = datetime(last_year, 12, 31)
            stocklist = stocklist.filter(date__range=[start_of_last_year, end_of_last_year])
        elif duration == 'period' and from_date and to_date:
            from_date = datetime.strptime(from_date, '%Y-%m-%d').date()
            to_date = datetime.strptime(to_date, '%Y-%m-%d').date()
            stocklist = stocklist.filter(date__range=[from_date, to_date])

    # Calculate issued quantity and available quantity for each stock item
    for stock in stocklist:
        # Fetch the issued quantity for each stock item
        issued_items = IssueItem.objects.filter(item=stock.item).aggregate(total_issued=Sum('quantity'))
        issued_quantity = issued_items.get('total_issued', 0) or 0

        # Assign issued quantity and available quantity
        stock.issued_quantity = issued_quantity
        stock.available_quantity = stock.quantity - issued_quantity

    # Handle pagination
    records_per_page = request.GET.get("records", 10)
    if records_per_page == "all":
        records_per_page = stocklist.count()  # Get the count of records in the QuerySet
    else:
        records_per_page = int(records_per_page)

    paginator = Paginator(stocklist, records_per_page)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    total_count = stocklist.count()  # This is now a QuerySet, so count() will work

    return render(request, 'inventory_stock_report.html', {
        'template_name': template_name,
        'page_obj': page_obj,
        'total_count': total_count,
        'records_per_page': records_per_page,
        'stocklist': stocklist,
    })



from django.db.models import Subquery, OuterRef, F, ExpressionWrapper, FloatField, Sum



def inventory_item_report(request):
    role_name = request.session.get('role', '')

    # Define templates for each role
    role_templates = {
        "Manager": "dashboard_manager.html",
        "Super Admin": "dashboard_superadmin.html",
        "Admin": "dashboard_admin.html",
        "Accountant": "dashboard_accountant.html",
        "Billing": "dashboard_billing.html",
        "Pharmacist": "dashboard_pharmacist.html"
    }

    # Get the template for the current user's role
    template_name = role_templates.get(role_name, "index.html")

    # Fetch all items from the 'item' table
    itemlist = item.objects.all().annotate(
        latest_stock_date=Subquery(
            ItemStockList.objects.filter(item=OuterRef('pk'))
            .order_by('-date').values('date')[:1]
        ),
        latest_purchase_price=Subquery(
            ItemStockList.objects.filter(item=OuterRef('pk'))
            .order_by('-date').values('purchase_price')[:1]
        ),
        latest_store=Subquery(
            ItemStockList.objects.filter(item=OuterRef('pk'))
            .order_by('-date').values('store')[:1]
        ),
        latest_supplier=Subquery(
            ItemStockList.objects.filter(item=OuterRef('pk'))
            .order_by('-date').values('supplier')[:1]
        ),
        latest_quantity=Subquery(
            ItemStockList.objects.filter(item=OuterRef('pk'))
            .order_by('-date').values('quantity')[:1]
        ),
        total_amount=ExpressionWrapper(
            F('latest_purchase_price') * F('latest_quantity'),
            output_field=FloatField()
        )
    )

    # Filtering based on the selected duration
    if request.method == 'POST':
        duration = request.POST.get('duration', '')
        from_date = request.POST.get('from_date', '')
        to_date = request.POST.get('to_date', '')

        today = datetime.today().date()
        if duration == 'today':
            itemlist = itemlist.filter(latest_stock_date=today)
        elif duration == 'This week':
            start_of_week = today - timedelta(days=today.weekday())
            end_of_week = start_of_week + timedelta(days=6)
            itemlist = itemlist.filter(latest_stock_date__range=[start_of_week, end_of_week])
        elif duration == 'Last week':
            start_of_last_week = today - timedelta(days=today.weekday() + 7)
            end_of_last_week = start_of_last_week + timedelta(days=6)
            itemlist = itemlist.filter(latest_stock_date__range=[start_of_last_week, end_of_last_week])
        elif duration == 'This month':
            start_of_month = today.replace(day=1)
            _, last_day_of_month = calendar.monthrange(today.year, today.month)
            end_of_month = today.replace(day=last_day_of_month)
            itemlist = itemlist.filter(latest_stock_date__range=[start_of_month, end_of_month])
        elif duration == 'Last month':
            last_month = today.replace(day=1) - timedelta(days=1)
            start_of_last_month = last_month.replace(day=1)
            _, last_day_of_last_month = calendar.monthrange(last_month.year, last_month.month)
            end_of_last_month = last_month.replace(day=last_day_of_last_month)
            itemlist = itemlist.filter(latest_stock_date__range=[start_of_last_month, end_of_last_month])
        elif duration == 'Last 3 months':
            start_of_3_months_ago = today - timedelta(days=90)
            itemlist = itemlist.filter(latest_stock_date__gte=start_of_3_months_ago)
        elif duration == 'Last 6 months':
            start_of_6_months_ago = today - timedelta(days=180)
            itemlist = itemlist.filter(latest_stock_date__gte=start_of_6_months_ago)
        elif duration == 'Last 12 months':
            start_of_12_months_ago = today - timedelta(days=365)
            itemlist = itemlist.filter(latest_stock_date__gte=start_of_12_months_ago)
        elif duration == 'This year':
            start_of_year = today.replace(month=1, day=1)
            end_of_year = today.replace(month=12, day=31)
            itemlist = itemlist.filter(latest_stock_date__range=[start_of_year, end_of_year])
        elif duration == 'Last year':
            last_year = today.year - 1
            start_of_last_year = datetime(last_year, 1, 1)
            end_of_last_year = datetime(last_year, 12, 31)
            itemlist = itemlist.filter(latest_stock_date__range=[start_of_last_year, end_of_last_year])
        elif duration == 'period' and from_date and to_date:
            from_date = datetime.strptime(from_date, '%Y-%m-%d').date()
            to_date = datetime.strptime(to_date, '%Y-%m-%d').date()
            itemlist = itemlist.filter(latest_stock_date__range=[from_date, to_date])

    # Calculate the total sum of total_amount only for filtered data
    total_amount_sum = itemlist.aggregate(total=Sum('total_amount'))['total'] or 0

    # Handle pagination
    records_per_page = request.GET.get("records", 10)
    if records_per_page == "all":
        records_per_page = itemlist.count()
    else:
        records_per_page = int(records_per_page)

    paginator = Paginator(itemlist, records_per_page)
    page_number = request.GET.get('page')
    paginated_itemlist = paginator.get_page(page_number)

    return render(request, 'inventory_item_report.html', {
        'template_name': template_name,
        'itemlist': paginated_itemlist,
        'paginator': paginator,
        'total_amount_sum': total_amount_sum,
    })





def inventory_issue_report(request):
    role_name = request.session.get('role', '')
    role_templates = {
        "Manager": "dashboard_manager.html",
        "Super Admin": "dashboard_superadmin.html",
        "Admin": "dashboard_admin.html",
        "Accountant": "dashboard_accountant.html",
        "Billing": "dashboard_billing.html",
        "Pharmacist": "dashboard_pharmacist.html"
    }
    template_name = role_templates.get(role_name, "index.html")

    # Fetch all issue items
    issuelist = IssueItem.objects.all()

    if request.method == 'POST':
        duration = request.POST.get('duration', '')  
        from_date = request.POST.get('from_date', '')  
        to_date = request.POST.get('to_date', '')

        today = datetime.today().date()

        if duration == 'today':
            issuelist = issuelist.filter(issue_date=today)

        elif duration == 'This week':
            start_of_week = today - timedelta(days=today.weekday())  # Monday
            end_of_week = start_of_week + timedelta(days=6)  # Sunday
            issuelist = issuelist.filter(issue_date__gte=start_of_week, issue_date__lte=end_of_week)

        elif duration == 'Last week':
            start_of_last_week = today - timedelta(days=today.weekday() + 7)
            end_of_last_week = start_of_last_week + timedelta(days=6)
            issuelist = issuelist.filter(issue_date__gte=start_of_last_week, issue_date__lte=end_of_last_week)

        elif duration == 'This month':
            start_of_month = today.replace(day=1)
            _, last_day_of_month = calendar.monthrange(today.year, today.month)
            end_of_month = today.replace(day=last_day_of_month)
            issuelist = issuelist.filter(issue_date__gte=start_of_month, issue_date__lte=end_of_month)

        elif duration == 'Last month':
            last_month = today.replace(day=1) - timedelta(days=1)  # Last month's last day
            start_of_last_month = last_month.replace(day=1)
            _, last_day_of_last_month = calendar.monthrange(last_month.year, last_month.month)
            end_of_last_month = last_month.replace(day=last_day_of_last_month)
            issuelist = issuelist.filter(issue_date__gte=start_of_last_month, issue_date__lte=end_of_last_month)

        elif duration == 'Last 3 months':
            start_of_3_months_ago = today - timedelta(days=90)
            issuelist = issuelist.filter(issue_date__gte=start_of_3_months_ago)

        elif duration == 'Last 6 months':
            start_of_6_months_ago = today - timedelta(days=180)
            issuelist = issuelist.filter(issue_date__gte=start_of_6_months_ago)

        elif duration == 'Last 12 months':
            start_of_12_months_ago = today - timedelta(days=365)
            issuelist = issuelist.filter(issue_date__gte=start_of_12_months_ago)

        elif duration == 'This year':
            start_of_year = today.replace(month=1, day=1)
            end_of_year = today.replace(month=12, day=31)
            issuelist = issuelist.filter(issue_date__gte=start_of_year, issue_date__lte=end_of_year)

        elif duration == 'Last year':
            last_year = today.year - 1
            start_of_last_year = datetime(last_year, 1, 1).date()
            end_of_last_year = datetime(last_year, 12, 31).date()
            issuelist = issuelist.filter(issue_date__gte=start_of_last_year, issue_date__lte=end_of_last_year)

        elif duration == 'period' and from_date and to_date:
            try:
                from_date = datetime.strptime(from_date, '%Y-%m-%d').date()
                to_date = datetime.strptime(to_date, '%Y-%m-%d').date()
                issuelist = issuelist.filter(issue_date__gte=from_date, issue_date__lte=to_date)
            except ValueError:
                pass  
            
    # Handle pagination
    records_per_page = request.GET.get("records", 10)
    if records_per_page == "all":
        records_per_page = issuelist.count()
    else:
        records_per_page = int(records_per_page)

    paginator = Paginator(issuelist, records_per_page)
    page_number = request.GET.get('page')
    paginated_issuelist = paginator.get_page(page_number)

    return render(request, 'inventory_issue_report.html', {
        'template_name': template_name,
        'issuelist': paginated_issuelist
    })



@csrf_exempt
def add_birth_record(request):
    if request.method == 'POST':
        child_name = request.POST.get('child_name', '').strip()
        gender = request.POST.get('gender', '').strip()
        weight = request.POST.get('weight', '').strip()
        birth_date_str = request.POST.get('birth_date', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        case_id = request.POST.get('case_id', '').strip()
        mother_name = request.POST.get('mother_name', '').strip()
        father_name = request.POST.get('father_name', '').strip()
        report = request.POST.get('report', '').strip()

        # File uploads
        child_photo = request.FILES.get('child_photo')
        mother_photo = request.FILES.get('mother_photo')
        father_photo = request.FILES.get('father_photo')
        attach_document_photo = request.FILES.get('attach_document_photo')

        # Validate required fields
        if not all([child_name, gender, birth_date_str, phone]):
            messages.error(request, "Name, Phone Number, Date of Birth, and Gender are required.")
            return redirect('add_birth_record')

        # Validate and format birth date
        try:
            birth_date = datetime.strptime(birth_date_str, '%Y-%m-%d')  # Parse date
            birth_date = datetime.combine(birth_date, datetime.now().time())  # Add current time

            if birth_date > datetime.now():
                messages.error(request, "Date of birth cannot be in the future.")
                return redirect('add_birth_record')

        except ValueError:
            messages.error(request, "Invalid date format. Use YYYY-MM-DD.")
            return redirect('add_birth_record')

        # Create and save the birth record
        record = birthrecord.objects.create(
            child_name=child_name,
            gender=gender,
            weight=weight if weight else None,
            birth_date=birth_date,  # Includes correct current time
            phone=phone,
            address=address,
            case_id=case_id,
            mother_name=mother_name,
            father_name=father_name,
            report=report,
            child_photo=child_photo,
            mother_photo=mother_photo,
            father_photo=father_photo,
            attach_document_photo=attach_document_photo
        )
        record.save()

        # Success message
        messages.success(request, "Birth record added successfully!")
        return redirect('birth_record_view')  # Redirect to the birth record list page

    return render(request, 'birth_manager.html')

def delete_birth_record(request, record_id):
    record = get_object_or_404(birthrecord, id=record_id)
    record.delete()
    messages.success(request, "Birth record deleted successfully.")
    return redirect('birth_record_view')  # Redirect back to the main page

def birth_record_view(request):
    sort_column = request.GET.get('sort', '-created_at')  # Default sorting by latest created record
    records_per_page = request.GET.get('records_per_page', 10)  # Default to 10 per page

    try:
        records_per_page = int(records_per_page)
    except ValueError:
        records_per_page = 10  # Fallback to default if invalid input

    records = birthrecord.objects.all().order_by(sort_column)
    paginator = Paginator(records, records_per_page)
    page_number = request.GET.get('page', 1)

    try:
        page_object = paginator.page(page_number)
    except:
        page_object = paginator.page(1)  # If page is out of range, fallback to first page
    role_name = request.session.get('role', '')

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Nurse':
        template_name = 'dashboard_nurse.html'
    elif role_name == 'Head Nurse':
        template_name = 'dashboard_headnurse.html'
    elif role_name == 'Receptionist': 
        template_name = 'dashboard_receptionist.html'
    else:
        template_name = 'index.html'
    return render(request, 'birth_manager.html', {
        'page_object': page_object,
        'records_per_page': records_per_page,
        'records': records,
        'template_name':template_name
    })

def birth_record_detail(request, record_id):
    record = get_object_or_404(birthrecord, id=record_id)
    return render(request, 'birth_manager.html', {'record': record})
 
def edit_birth_record(request, record_id):
    record = get_object_or_404(birthrecord, id=record_id)

    if request.method == 'POST':
        weight = request.POST.get('weight', '').strip()
        birth_date_str = request.POST.get('birth_date', '').strip()
        case_id = request.POST.get('case_id', '').strip()

        # 🔹 Validate Case ID (Required & Unique)
        if not case_id:
            messages.error(request, "Case ID is required.")
            return redirect('birth_record_view')

        if birthrecord.objects.exclude(id=record.id).filter(case_id=case_id).exists():
            messages.error(request, "Case ID must be unique. This one already exists.")
            return redirect('birth_record_view')

        # 🔹 Weight Validation (Must be numeric and positive)
        if weight:
            try:
                weight = float(weight)
                if weight <= 0:
                    messages.error(request, "Weight must be a positive number.")
                    return redirect('birth_record_view')
            except ValueError:
                messages.error(request, "Invalid weight format. Please enter a valid number.")
                return redirect('birth_record_view')

        # 🔹 Update record fields
        record.child_name = request.POST.get('child_name', record.child_name)
        record.gender = request.POST.get('gender', record.gender)
        record.weight = weight if weight else record.weight
        record.address = request.POST.get('address', record.address)
        record.mother_name = request.POST.get('mother_name', record.mother_name)
        record.father_name = request.POST.get('father_name', record.father_name)
        record.report = request.POST.get('report', record.report)
        record.case_id = case_id  # Assign case_id after validation

        # 🔹 Handle Birth Date (Convert to proper format)
        if birth_date_str:
            try:
                # Try parsing the format MM/DD/YYYY h:i A
                birth_date = datetime.strptime(birth_date_str, '%m/%d/%Y %I:%M %p')
                record.birth_date = birth_date
            except ValueError:
                messages.error(request, "Invalid date format. Use MM/DD/YYYY h:i A.")
                return redirect('birth_record_view')

        # 🔹 Update photos only if new ones are uploaded
        if 'child_photo' in request.FILES:
            record.child_photo = request.FILES['child_photo']
        if 'mother_photo' in request.FILES:
            record.mother_photo = request.FILES['mother_photo']
        if 'father_photo' in request.FILES:
            record.father_photo = request.FILES['father_photo']
        if 'attach_document_photo' in request.FILES:
            record.attach_document_photo = request.FILES['attach_document_photo']

        try:
            record.save()
            messages.success(request, "Birth record updated successfully.")
        except Exception as e:
            messages.error(request, f"Error updating record: {e}")

        return redirect('birth_record_view')

    return render(request, 'birth_manager.html', {'record': record})

def death_record(request):
    records_per_page = request.GET.get('records_per_page', '10')  # Default: 10 records per page
    
    if records_per_page == "all":
        records = deathrecord.objects.select_related('patient').order_by('-created_at')  # Fetch all records ordered by created_at
        page_object = None  # No pagination in this case
    else:
        records_per_page = int(records_per_page)
        paginator = Paginator(deathrecord.objects.select_related('patient').order_by('-created_at'), records_per_page)
        page_number = request.GET.get('page', 1)
        page_object = paginator.get_page(page_number)  # Get paginated records
        records = page_object
    role_name = request.session.get('role', '')  # Assign paginated records to `records`

    if role_name == 'Doctor':
        template_name = 'dashboard_doctor.html'
    elif role_name == 'Manager':
        template_name = 'dashboard_manager.html'
    elif role_name == 'Super Admin':
        template_name = 'dashboard_superadmin.html'  
    elif role_name == 'Admin':
        template_name = 'dashboard_admin.html'
    elif role_name == 'Nurse':
        template_name = 'dashboard_nurse.html'
    elif role_name == 'Head Nurse':
        template_name = 'dashboard_headnurse.html'
    elif role_name == 'Receptionist': 
        template_name = 'dashboard_receptionist.html'
    else:
        template_name = 'index.html'  # Fixed indentation
    
    return render(request, 'death_record.html', {
        'records': records,  
        'page_object': page_object,  
        'records_per_page': records_per_page,
        'template_name':template_name,  # Send records per page count
    })

def delete_death_record(request, record_id):
    death_record = get_object_or_404(deathrecord, id=record_id)
    death_record.delete()
    messages.success(request, "Death record deleted successfully.")  # Add success message
    return redirect('death_record') 


def get_patient_details_death(request):
    case_id = request.GET.get('case_id')

    if not case_id:
        return JsonResponse({"success": False, "message": "Case ID is required"}, status=400)

    try:
        opd_entry = Opd.objects.filter(case_id=case_id).first()
        ipd_entry = IPD.objects.filter(case_id=case_id).first()
        patient = opd_entry.patient if opd_entry else (ipd_entry.patient if ipd_entry else None)

        if not patient:
            return JsonResponse({"success": False, "message": "Case ID not found"}, status=404)

        return JsonResponse({
            "success": True,
            "patient_name": patient.name,
            "guardian_name": patient.guardian_name,
        })

    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=500)

def add_death_record(request):
    if request.method == "POST":
        case_id = request.POST.get("case_id")
        death_date_str = request.POST.get("death_date")  # Get string date input from form
        report = request.POST.get("report")
        attachment = request.FILES.get("attachment")

        if not case_id or not death_date_str or not report:
            messages.error(request, "All fields are required")
            return redirect("death_record")

        # Fetch patient details
        opd_entry = Opd.objects.filter(case_id=case_id).first()
        ipd_entry = IPD.objects.filter(case_id=case_id).first()
        patient = opd_entry.patient if opd_entry else (ipd_entry.patient if ipd_entry else None)

        if not patient:
            messages.error(request, "Invalid Case ID")
            return redirect("death_record")

        try:
            # If input contains time (datetime-local input)
            if "T" in death_date_str:
                death_date = datetime.strptime(death_date_str, "%Y-%m-%dT%H:%M")  # Correctly handles datetime-local input
            else:
                # If only date is provided, use current time
                death_date = datetime.strptime(death_date_str, "%Y-%m-%d")
                death_date = death_date.replace(hour=datetime.now().hour, minute=datetime.now().minute)  # Add current time

            today = datetime.now()
            if death_date > today:
                messages.error(request, "Death date cannot be in the future.")
                return redirect("death_record")

        except ValueError:
            messages.error(request, "Invalid death date format. Use YYYY-MM-DD or YYYY-MM-DDTHH:MM.")
            return redirect("death_record")

        # Create Death Record
        deathrecord.objects.create(
            case_id=case_id,
            patient=patient,
            death_date=death_date,  # Now stored as a proper datetime object
            report=report,
            attachment=attachment
        )

        # Mark patient as dead
        patient.dead = True
        patient.save()

        messages.success(request, "Death record added successfully")
        return redirect("death_record")

    return render(request, "death_record.html")


def death_record_details(request, record_id):
    record = get_object_or_404(deathrecord, id=record_id)
    return render(request, 'death_record_details.html', {'record': record})

def edit_death_record(request, record_id):
    record = get_object_or_404(deathrecord, id=record_id)

    if request.method == "POST":
        case_id = request.POST.get("case_id")
        patient_name = request.POST.get("patient_name")
        death_date_str = request.POST.get("death_date")
        guardian_name = request.POST.get("guardian_name")
        report = request.POST.get("report")

        # Validate and convert date format
        try:
            death_date = datetime.strptime(death_date_str, "%d/%m/%Y %I:%M %p")  # Convert to datetime
        except ValueError:
            messages.error(request, "Invalid date format. Use DD/MM/YYYY HH:MM AM/PM")
            return redirect("edit_death_record", record_id=record_id)  # Stay on the edit page

        # Update the patient details
        if record.patient:
            record.patient.name = patient_name
            record.patient.guardian_name = guardian_name
            record.patient.save()

        # Handle File Upload
        attachment = request.FILES.get("attachment")
        if attachment:
            record.attachment = attachment  # Save the uploaded file

        # Update the record fields
        record.case_id = case_id
        record.death_date = death_date  # Store as datetime
        record.guardian_name = guardian_name
        record.report = report
        record.save()

        messages.success(request, "Death record updated successfully.")
        return redirect("death_record")  # Redirect to the list page

    return render(request, "edit_death_record.html", {"record": record})


