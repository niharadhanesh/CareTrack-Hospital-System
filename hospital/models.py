#Hospital django 

from datetime import datetime,date
from django.db import models
from django.contrib.auth.hashers import check_password
from django.utils import timezone
from datetime import datetime, date, timedelta


#Role
class Role(models.Model):
    name = models.CharField(max_length=50,unique=True)
    description =models.TextField()
    permission_level=models.TextField()


#manager    
class Manager(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255)
    contact_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    date_of_birth = models.DateField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

    
class ManagerSession(models.Model):
    manager_id = models.ForeignKey(Manager,on_delete=models.CASCADE)
    login_time = models.DateTimeField()
    logout_time = models.DateTimeField(null=True,blank=True)
    is_active = models.BooleanField(default=True)
    ip_address = models.GenericIPAddressField()
    device_info = models.CharField(max_length=255)
    
class ManagerAuditLog(models.Model):
    manager_id = models.ForeignKey(Manager,on_delete=models.CASCADE)
    action = models.CharField(max_length=50)
    action_time = models.DateTimeField()
    success = models.BooleanField()
    details = models.TextField(null=True,blank=True)
    

#super admin
class SuperAdmin(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255)
    contact_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    status = models.CharField(max_length=50,default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)


class SuperAdminSession(models.Model):
    super_admin = models.ForeignKey(SuperAdmin,on_delete=models.CASCADE)
    login_time = models.DateTimeField()
    logout_time = models.DateTimeField(null=True,blank=True)
    is_active = models.BooleanField(default=True)
    ip_address = models.GenericIPAddressField()
    device_info = models.CharField(max_length=255)
    
class SuperAdminAuditLog(models.Model):
    super_admin = models.ForeignKey(SuperAdmin,on_delete=models.CASCADE)
    action = models.CharField(max_length=50)
    action_time = models.DateTimeField()
    success = models.BooleanField()
    details = models.TextField(null=True,blank=True)


#admin
class Admin(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255)
    contact_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    status = models.CharField(max_length=50,default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

class AdminSession(models.Model):
    admin = models.ForeignKey(Admin,on_delete=models.CASCADE)
    login_time = models.DateTimeField()
    logout_time = models.DateTimeField(null=True,blank=True)
    is_active = models.BooleanField(default=True)
    ip_address = models.GenericIPAddressField()
    device_info = models.CharField(max_length=255)
    
class AdminAuditLog(models.Model):
    admin = models.ForeignKey(Admin,on_delete=models.CASCADE)
    action = models.CharField(max_length=50)
    action_time = models.DateTimeField()
    success = models.BooleanField()
    details = models.TextField(null=True,blank=True)
    
#doctor
class Doctor(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

    
class DoctorFees(models.Model):
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    fees = models.DecimalField(max_digits=10,decimal_places=2)
    

#daccountant
class Accountant(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)


class Floor(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    
class BedGroup(models.Model):
    floor = models.ForeignKey(Floor, on_delete=models.CASCADE, related_name='bed_groups')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    color = models.CharField(max_length=50,null=True)

    def __str__(self):
        return self.name
    
class Bed(models.Model):
    name = models.CharField(max_length=100)
    bed_type = models.ForeignKey('BedList', on_delete=models.CASCADE)
    bed_group = models.ForeignKey(BedGroup, on_delete=models.CASCADE)
    not_available = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class BedList(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name  

#Headnurse
class HeadNurse(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

#Nurse
class Nurse(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

#Reseptionist
class Receptionist(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

#Pharmacist
class Pharmacist(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

#Pathologist
class Pathologist(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

#radiologist
class Radiologist(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

#billing
class Billing(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)

#Patient
class Patient(models.Model):
    username = models.CharField(unique=True,max_length=150)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    file = models.FileField(null=True,blank=True,upload_to='files/')
    status = models.CharField(max_length=50)
    reviewed_by = models.ForeignKey(Admin,on_delete=models.CASCADE,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    last_login = models.DateTimeField(default=timezone.now,null=True,blank=True)
#End  

class Purpose(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    
class ComplaintType(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    
class Source(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
  

class LeaveType(models.Model):
    id = models.AutoField(primary_key=True)
    leave_type = models.CharField(max_length=100)

    def __str__(self):
        return self.leave_type

class Department(models.Model):
    id = models.AutoField(primary_key=True)
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.department

class Designation(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Specialist(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name 
   
# ____________________________________________________________________________________________________________________________

class UnitType(models.Model):
    unit_type = models.CharField(max_length=100)

class TaxCategory(models.Model):
    name = models.CharField(max_length=100)
    percentage = models.DecimalField(max_digits=10,decimal_places=2)

class ChargeType(models.Model):
    charge_type = models.CharField(max_length=100)
    appointment = models.BooleanField(default=False)
    opd = models.BooleanField(default=False)
    ipd = models.BooleanField(default=False)
    pathology = models.BooleanField(default=False)
    radiology = models.BooleanField(default=False)
    blood = models.BooleanField(default=False)
    ambulance = models.BooleanField(default=False)

class ChargeCategory(models.Model):
    charge_type = models.ForeignKey(ChargeType, on_delete=models.CASCADE,null=True)
    name = models.CharField(max_length=100)
    description = models.TextField()

class Charges(models.Model):
    charge_type = models.ForeignKey(ChargeType, on_delete=models.CASCADE,null=True)
    charge_category = models.ForeignKey(ChargeCategory, on_delete=models.CASCADE,null=True)
    unit_type = models.CharField (max_length=50)
    charge_name = models.CharField (max_length=100)
    tax_category = models.ForeignKey(TaxCategory , on_delete=models.CASCADE,null=True)
    tax_percentage = models.DecimalField (max_digits=10, decimal_places=2, null=True)
    standard_charge = models.DecimalField (max_digits=10, decimal_places=2, null=True)
    description = models.TextField(null=True)
    health_insurance = models.CharField (max_length=100, null=True)
    star_insurance = models.CharField (max_length=100, null=True)
    idhs_federal = models.CharField (max_length=100, null=True)
    cghs = models.CharField (max_length=100, null=True)
    
class PathologyCategory(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name
    
class Unit(models.Model):
    name = models.CharField(max_length=255)  # This will store the unit name (e.g., cm, mm, m)
 
    def __str__(self):
        return self.name

class PathologyTest(models.Model):
    test_name = models.CharField(max_length=255)
    short_name = models.CharField(max_length=100,null=True, blank=True)
    test_type = models.CharField(max_length=100, null=True, blank=True)
    category_name = models.CharField(max_length=100, null=True, blank=True)
    sub_category = models.CharField(max_length=100, null=True, blank=True)
    method = models.CharField(max_length=100, null=True, blank=True)
    report_days = models.IntegerField(null=True, blank=True)
    charge_category = models.CharField(max_length=100,null=True, blank=True)
    charge_name = models.CharField(max_length=100,null=True, blank=True)
    tax = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)  # e.g., 5.00%
    standard_charge = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)  # e.g., 1500.00
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)  # Final amount after tax
    created_at = models.DateTimeField(auto_now_add=True)  # Auto set when created
    updated_at = models.DateTimeField(auto_now=True)  # Auto update when modified

    def __str__(self):
        return f"{self.test_name} ({self.short_name})"
        
class Parameter(models.Model):
    name = models.CharField(max_length=100)
    reference_range_from = models.FloatField()
    reference_range_to = models.FloatField()
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, null=True)
    des = models.TextField(max_length=255)
    pathology_test = models.ForeignKey(PathologyTest, related_name='parameters', on_delete=models.CASCADE, null=True)

    def __str__(self):
        return f"{self.name} - {self.pathology_test.test_name if self.pathology_test else 'No Test Assigned'}"
    
#Symptoms
class sym_type(models.Model):
    symtype=models.CharField(max_length=3000,null=True)

class sym_head(models.Model):
    symtype=models.ForeignKey(sym_type,on_delete=models.CASCADE,null=True)
    sym_head=models.CharField(max_length=3000,null=True)
    description=models.CharField(max_length=8000,null=True)
    
class Vitals(models.Model):
    id = models.AutoField(primary_key=True)
    vital_name = models.CharField(max_length=100)
    reference_range = models.CharField(max_length=100)
    from_value = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    to_value = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    unit = models.CharField(max_length=50)

class IncomeHead(models.Model):
    id = models.AutoField(primary_key=True)
    income_head = models.CharField(max_length=100)
    description = models.TextField(blank=True)

class ExpenseHead(models.Model):
    id = models.AutoField(primary_key=True)
    expense_head = models.CharField(max_length=100)
    description = models.TextField(blank=True)

# _________Pharmacy______________________________________________________________

class MedicineCategory(models.Model):
    medicine_category=models.CharField(max_length=100)

class MedicineSupplier(models.Model):
    supplier_name=models.CharField(max_length=100)
    supplier_contact=models.CharField(max_length=15)
    contact_person_name=models.CharField(max_length=100)
    contat_person_contact=models.CharField(max_length=15)
    drug_license_number=models.CharField(max_length=100)
    address=models.CharField(max_length=100)

class UnitName(models.Model):
    unit_name=models.CharField(max_length=100)

class MedicineDosage(models.Model):
    medicine_category=models.ForeignKey(MedicineCategory,on_delete=models.CASCADE)
    dose=models.CharField(max_length=50)
    unit=models.ForeignKey(UnitName,on_delete=models.CASCADE)

class DosageInterval(models.Model):
    interval=models.CharField(max_length=100)

class DosageDuration(models.Model):
    duration=models.CharField(max_length=100)

class CompanyName(models.Model):
    company_name=models.CharField(max_length=100)

class MedicineGroup(models.Model):
    medicine_group=models.CharField(max_length=100)
#End

class Visitors(models.Model):
    purpose = models.CharField(max_length=50)  
    name = models.CharField(max_length=100)  
    phone = models.CharField(max_length=15) 
    id_card = models.CharField(max_length=50)  
    visit_to = models.CharField(max_length=50)  
    staff = models.CharField(max_length=100, blank=True, null=True)  
    related_to = models.CharField(max_length=100, blank=True, null=True) 
    number_of_people = models.IntegerField() 
    date = models.DateField()
    in_time = models.TimeField()  
    out_time = models.TimeField()
    note = models.TextField(blank=True, null=True) 
    
    def __str__(self):
        return f"{self.name} - {self.purpose} ({self.date})"

class PhoneCallLog(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    date = models.DateField()
    description = models.TextField(blank=True)
    next_followup_date = models.DateField(null=True, blank=True)
    call_type = models.CharField(
        max_length=50,
        choices=[("incoming", "Incoming"), ("outgoing", "Outgoing")])
    call_duration = models.CharField(max_length=50, blank=True, null=True)
    note = models.TextField(blank=True)
    
class Product(models.Model):
    TYPE_CHOICES = [
        ('Blood Group', 'Blood Group'),
        ('Component', 'Component'),
    ]

    name = models.CharField(max_length=100)
    product_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True,null=True)  # Automatically set when product is created

    def __str__(self):
        return self.name
  
class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Finding(models.Model):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True,null=True)  # Automatically set on creation

    def __str__(self):
        return self.name
        
class Calendar(models.Model):
    TYPE_CHOICES = [
        ('Holiday', 'Holiday'),
        ('Activity', 'Activity'),
        ('Vacation', 'Vacation'),
    ]
    FRONT_SITE_CHOICES = [
        ('Yes', 'Yes'),
        ('No', 'No'),
    ]

    id = models.AutoField(primary_key=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Type")
    date = models.DateField(verbose_name="Date")
    end_date= models.DateField(null=True,blank=True)
    description = models.TextField(blank=True, null=True, verbose_name="Description")
    front_site = models.CharField(max_length=3, choices=FRONT_SITE_CHOICES, verbose_name="Front Site")
    created_by = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.type} - {self.date}"

    class Meta:
        verbose_name = "Calendar Entry"
        verbose_name_plural = "Calendar Entries"
        ordering = ['date']

class Tpa(models.Model):
    id = models.AutoField(primary_key=True)  # Primary Key
    name = models.CharField(max_length=255)  # Name of TPA
    code = models.CharField(max_length=100, unique=True)  # Unique Code
    contact_no = models.CharField(max_length=15)  # Contact Number
    address = models.TextField()  # Address
    contact_person_name = models.CharField(max_length=255)  # Contact Person's Name
    contact_person_phone = models.CharField(max_length=15)  # Contact Person's Phone

    def __str__(self):
        return self.name
        
class AppointmentPriority(models.Model):
    priority = models.CharField(max_length=100)

class Shift(models.Model):
    name = models.CharField(max_length=100)
    timefrom = models.TimeField()
    timeto = models.TimeField()
    
    def shift_hrs(self):
        """Calculate total shift duration in hours."""
        start_time = self.timefrom
        end_time = self.timeto
        shift_duration = (
            datetime.combine(date.today(), end_time) - 
            datetime.combine(date.today(), start_time)
        )
        return shift_duration.total_seconds() / 3600  # Convert to hours

    def __str__(self):
        return f"{self.name} ({self.timefrom} - {self.timeto})"
    
class DoctorShift(models.Model):
    name = models.CharField(max_length=100)
    shifts = models.ManyToManyField(Shift)
    consultation_duration = models.PositiveIntegerField(null=True)
    charge_category = models.ForeignKey(ChargeCategory, null=True, blank=True, on_delete=models.SET_NULL)
    charge = models.ForeignKey(Charges, null=True, blank=True, on_delete=models.SET_NULL)
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {', '.join(shift.name for shift in self.shifts.all())}"

class Slot(models.Model):
    WEEKDAYS = [
        ("monday", "Monday"),
        ("tuesday", "Tuesday"),
        ("wednesday", "Wednesday"),
        ("thursday", "Thursday"),
        ("friday", "Friday"),
        ("saturday", "Saturday"),
        ("sunday", "Sunday"),
    ]

    doctor_shift = models.ForeignKey(DoctorShift, on_delete=models.CASCADE, related_name="slots")
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name="slots", null=True)
    weekday = models.CharField(max_length=10, choices=WEEKDAYS)
    time_from = models.TimeField()
    time_to = models.TimeField()

    class Meta:
        unique_together = ('doctor_shift', 'shift', 'weekday', 'time_from', 'time_to') 

    def __str__(self):
        return f"{self.doctor_shift.name} - {self.shift.name} - {self.weekday}: {self.time_from} to {self.time_to}"
    

# Radiology

class RadiologyTest(models.Model):
    test_name=models.CharField(max_length=255)
    short_name=models.CharField(max_length=100)
    test_type=models.CharField(max_length=100)
    category_name=models.CharField(max_length=100)
    sub_category=models.CharField(max_length=100,null=True)
    method=models.CharField(max_length=100,null=True)
    report_days=models.IntegerField()
    charge_category=models.CharField(max_length=100)
    charge_name=models.CharField(max_length=100)
    tax=models.DecimalField(max_digits=5,decimal_places=2)
    standard_charge=models.DecimalField(max_digits=10,decimal_places=2)
    amount=models.DecimalField(max_digits=10,decimal_places=2)

class RadiologyTestParameters(models.Model):
    test_parameter_name=models.CharField(max_length=100)
    report_value=models.CharField(max_length=100,null=True)
    reference_range=models.CharField(max_length=100)
    radiology_test=models.ForeignKey(RadiologyTest,related_name='radiologytest',on_delete=models.CASCADE,null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

class RadiologyCategory(models.Model):
    category_name = models.CharField(max_length=100, unique=True,null=True)

    def __str__(self):
        return self.category_name
    
class RadiologyUnit(models.Model):
    unit=models.CharField(max_length=100,unique=True,null=True)

    def __str__(self):
        return self.unit
    

class RadiologyParameterList(models.Model):
    parameter = models.CharField(max_length=100,null=True,blank=True)
    reference_range = models.CharField(max_length=100,null=True,blank=True)
    unit = models.ForeignKey(RadiologyUnit, on_delete=models.CASCADE,null=True,blank=True)  # Select from existing units
    description = models.TextField(null=True,blank=True)

    def __str__(self):
        return f"{self.parameter} ({self.unit})"

#Finance
class Income(models.Model):
    IncomeHead=models.ForeignKey(IncomeHead,on_delete=models.CASCADE,null=True)
    Name=models.CharField(max_length=500)
    Invoice_Number=models.IntegerField()
    Date=models.CharField(max_length=500)
    Amount=models.IntegerField()
    Document=models.FileField(upload_to='documents/')
    Description=models.CharField(max_length=8000,null=True)

class Expense(models.Model):
    ExpenseHead=models.ForeignKey(ExpenseHead,on_delete=models.CASCADE,null=True)
    Name=models.CharField(max_length=500)
    Invoice_Number=models.IntegerField()
    Date=models.CharField(max_length=500)
    Amount=models.IntegerField()
    Document=models.FileField(upload_to='documents/')
    Description=models.CharField(max_length=8000,null=True)
#End

class Staff(models.Model):
    id = models.AutoField(primary_key=True)
    staff_id = models.CharField(max_length=50, unique=True)
    role = models.CharField(max_length=50)
    designation = models.ForeignKey(Designation, on_delete=models.SET_NULL, null=True, blank=True) 
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True) 
    doctor_department = models.CharField(max_length=50, blank=True, null=True)
    specialist = models.ForeignKey(Specialist, on_delete=models.SET_NULL, null=True, blank=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    father_name = models.CharField(max_length=100, blank=True, null=True)
    mother_name = models.CharField(max_length=100, blank=True, null=True)
    gender = models.CharField(max_length=10)
    marital_status = models.CharField(max_length=50, blank=True, null=True)
    blood_group = models.CharField(max_length=5, blank=True, null=True)
    dob = models.DateField()
    date_of_joining = models.DateField(blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    emergency_contact = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(unique=True)
    photo = models.ImageField(upload_to="staff_photos/", blank=True, null=True)
    current_address = models.TextField(blank=True, null=True)
    permanent_address = models.TextField(blank=True, null=True)
    qualification = models.CharField(max_length=200, blank=True, null=True)
    work_experience = models.IntegerField(default=0)
    specialization = models.CharField(max_length=100, blank=True, null=True)
    note = models.TextField(blank=True, null=True)
    pan_number = models.CharField(max_length=20, blank=True, null=True)
    national_id_number = models.CharField(max_length=20, blank=True, null=True)
    local_id_number = models.CharField(max_length=20, blank=True, null=True)
    reference_contact = models.CharField(max_length=15, blank=True, null=True)
    

class PatientDetails(models.Model):
    id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, blank=True,null=True) 
    patients_id = models.CharField(max_length=50, unique=True, null=True, blank=True)
    custom_patient_id = models.CharField(max_length=50, unique=True,null=True) # Renamed from patient_id
    name = models.CharField(max_length=100,null=True)
    guardian_name = models.CharField(max_length=100, blank=True, null=True)
    gender = models.CharField(max_length=10,null=True, choices=[('Male', 'Male'), ('Female', 'Female'), ('Others', 'Others')])
    date_of_birth = models.DateField(null=True, blank=True)
    age = models.CharField(max_length=120,null=True)  # Store age as a string, though it's calculated
    blood_group = models.CharField(max_length=3,null=True, choices=[('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'), ('AB+', 'AB+'), ('AB-', 'AB-'), ('O+', 'O+'), ('O-', 'O-')])
    marital_status = models.CharField(max_length=20,null=True, choices=[('Single', 'Single'), ('Married', 'Married'), ('Widowed', 'Widowed'), ('Separated', 'Separated'), ('Not Specified', 'Not Specified')])
    photo = models.ImageField(upload_to="patient_photos/", null=True, blank=True)
    phone_number = models.CharField(max_length=15,null=True)
    email = models.EmailField(null=True, blank=True)
    address = models.TextField(null=True)
    remarks = models.TextField(null=True, blank=True)
    allergies = models.TextField(null=True, blank=True)
    tpa = models.CharField(max_length=50,null=True)
    tpa_id = models.CharField(max_length=50, null=True, blank=True)
    tpa_validity = models.DateField(null=True, blank=True)
    national_id = models.CharField(max_length=50, unique=True)
    alternative_number = models.CharField(max_length=15, null=True, blank=True)
    barcode = models.CharField(max_length=100, null=True, blank=True)
   
    created_at = models.DateTimeField(auto_now_add=True,null=True)
    updated_at = models.DateTimeField(auto_now=True,null=True)

    dead = models.ForeignKey('DeathReport', on_delete=models.SET_NULL, null=True, blank=True)  # Automatically updated
    
    is_active = models.BooleanField(default=True)  # Default to active
    
    def get_dead_display(self):
        """Return 'Yes' if the patient has a DeathReport, otherwise 'No'."""
        return "Yes" if self.dead else "No"

    def _str_(self):
        return f"{self.name} - {'Dead' if self.dead else 'Alive'}"


        
class Opd(models.Model):
    PAYMENT_MODE_CHOICES = [
        ('cash', 'Cash'),
        ('cheque', 'Cheque'),
        ('bank_transfer', 'Transfer to Bank Account'),
        ('upi', 'UPI'),
        ('other', 'Other'),
    ]

    id = models.AutoField(primary_key=True)  # Primary Key
    patient = models.ForeignKey(PatientDetails, on_delete=models.CASCADE,null=True,blank=True)
    appointment_date = models.DateField(null=True, blank=True)
    case_details = models.CharField(max_length=50 ,null=True, blank=True)
    casualty = models.BooleanField(default=False)
    old_patient = models.BooleanField(default=False)
    reference = models.CharField(max_length=255, null=True, blank=True)

    consultant_doctor = models.ForeignKey(Staff, on_delete=models.CASCADE,null=True,blank=True)
    apply_tpa = models.BooleanField(default=False)
    charge_category = models.ForeignKey(ChargeCategory, on_delete=models.CASCADE,null=True,blank=True)
    charge = models.ForeignKey(Charges, on_delete=models.CASCADE,null=True,blank=True)
    standard_charge = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    applied_charge = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    discount = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    tax = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    payment_mode = models.CharField(max_length=20, choices=PAYMENT_MODE_CHOICES, default='cash', null=True, blank=True)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    live_consultation = models.BooleanField(default=False)
    # Cheque Payment Fields
    cheque_number = models.CharField(max_length=50, null=True, blank=True)
    cheque_date = models.DateField(null=True, blank=True)
    cheque_file = models.FileField(upload_to='cheque_files/', null=True, blank=True)

    # Bank Transfer Fields
    account_number = models.CharField(max_length=50, null=True, blank=True)
    ifsc_code = models.CharField(max_length=20, null=True, blank=True)

    # UPI Fields
    upi_number = models.CharField(max_length=50, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Other Fields
    other_payment = models.CharField(max_length=50, null=True, blank=True)


    symptom_type = models.ForeignKey(sym_type, on_delete=models.CASCADE,null=True,blank=True)
    symptom_title = models.ForeignKey(sym_head, on_delete=models.CASCADE,null=True,blank=True)
    note = models.TextField(null=True, blank=True)
    allergies = models.TextField(null=True, blank=True)
    previous_medical_issues = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"OPD {self.id} - {self.consultant_doctor}"

class IPD(models.Model):
    admission_date = models.DateTimeField(null=True,blank=True)
    case = models.CharField(max_length=100)
    tpa = models.CharField(max_length=100)
    casualty = models.BooleanField(null=True,blank=True)
    old_patient = models.BooleanField(null=True,blank=True)
    credit_limit = models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    reference = models.CharField(max_length=100,null=True,blank=True)
    consultant_doctor = models.ForeignKey('Staff', on_delete=models.CASCADE)
    bed_group = models.ForeignKey('BedGroup', on_delete=models.CASCADE,null=True,blank=True)
    bed_number = models.ForeignKey('Bed', on_delete=models.CASCADE,null=True,blank=True)
    live_consultation = models.BooleanField(null=True,blank=True)
    is_attental = models.BooleanField(default=False,null=True,blank=True)
    symptoms_type = models.ManyToManyField(sym_type, blank=True)
    symptoms_title = models.ManyToManyField(sym_head, blank=True)
    symptoms_description = models.TextField(null=True,blank=True)
    note = models.TextField(null=True,blank=True)
    previous_medical_issue = models.TextField(null=True,blank=True)
    is_discharged = models.BooleanField(null=True,blank=True,default=False)
    patient = models.ForeignKey('PatientDetails', on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True)
    updated_at = models.DateTimeField(auto_now=True,null=True)

    def __str__(self):
        return f"IPD {self.id} - {self.patient}"


class VisitorDocument(models.Model):
    visitor = models.ForeignKey(Visitors, related_name='documents', on_delete=models.CASCADE)
    document = models.FileField(upload_to='files/')

    def __str__(self):
        return f"{self.visitor.name} - {self.document.name}"

#Duty Roster

class Shift_Roster(models.Model):
    name = models.CharField(max_length=100)
    timefrom = models.TimeField()
    timeto = models.TimeField()
    

    def shift_hrs(self):
        """Calculate total shift duration in hours, handling overnight shifts."""
        start_time = self.timefrom
        end_time = self.timeto

        # If end_time is earlier than start_time, it means the shift crosses midnight
        if end_time < start_time:
            end_datetime = datetime.combine(date.today() + timedelta(days=1), end_time)
        else:
            end_datetime = datetime.combine(date.today(), end_time)

        start_datetime = datetime.combine(date.today(), start_time)
    
        shift_duration = end_datetime - start_datetime
        return shift_duration.total_seconds() / 3600  # Convert to hours
        
class Roster(models.Model):
    shift = models.ForeignKey(Shift_Roster, on_delete=models.CASCADE) # shift foreignkey
    start_date = models.DateField(max_length=10, null=True)  
    end_date = models.DateField(max_length=10, null=True)
    roster_days = models.IntegerField(null=True)

class AssignRoster(models.Model):
    roster = models.ForeignKey(Roster, on_delete=models.CASCADE)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    floor = models.ForeignKey(Floor, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    
class Ambulance(models.Model):
    id = models.AutoField(primary_key=True)  
    vehicle_no = models.CharField(max_length=50, unique=True)  
    vehicle_model = models.CharField(max_length=100)  
    year_made = models.IntegerField()  
    driver_name = models.CharField(max_length=100)  
    driver_license = models.CharField(max_length=50, unique=True)  
    driver_contact = models.CharField(max_length=15)  
    vehicle_type = models.CharField(max_length=50) 
    note = models.TextField(blank=True, null=True)  

    def __str__(self):
        return f"{self.vehicle_no} - {self.driver_name}"

class AmbulanceCall(models.Model):
    id = models.AutoField(primary_key=True)  
    vehicle_model = models.CharField(max_length=100)  
    ambulance = models.ForeignKey(Ambulance, on_delete=models.CASCADE, related_name="calls")
    driver_name = models.CharField(max_length=100)  
    date = models.DateTimeField()  
    patient = models.ForeignKey(PatientDetails, on_delete=models.CASCADE, null=True, blank=True)  
    charge_category = models.CharField(max_length=50)  
    charge_name = models.CharField(max_length=50) 
    standard_charge = models.DecimalField(max_digits=10, decimal_places=2) 
    total = models.DecimalField(max_digits=10, decimal_places=2)  
    discount = models.DecimalField(max_digits=5, decimal_places=2)  
    tax = models.DecimalField(max_digits=5, decimal_places=2)  
    net_amount = models.DecimalField(max_digits=10, decimal_places=2)  
    payment_mode = models.CharField(max_length=100)  
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2) 
    balance_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00) 
    note = models.TextField(blank=True, null=True) 
    cheque_no = models.CharField(max_length=100, null=True, blank=True)  
    cheque_date = models.DateField(null=True, blank=True)
    cheque_document = models.FileField(upload_to='cheque_documents/', null=True, blank=True)
    bank_account_no = models.CharField(max_length=100, null=True, blank=True)
    ifsc_code = models.CharField(max_length=100, null=True, blank=True)
    branch_name = models.CharField(max_length=100, null=True, blank=True)
    upi_transaction_id = models.CharField(max_length=100, null=True, blank=True)
    online_transaction_id = models.CharField(max_length=100, null=True, blank=True)
    payment_gateway = models.CharField(max_length=100, null=True, blank=True)
    other_payment_note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Ambulance Call {self.id} - {self.vehicle_model}"

class AmbulanceCallPayment(models.Model):
    id = models.AutoField(primary_key=True)
    date = models.DateTimeField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_mode = models.CharField(max_length=30)
    note = models.TextField()
    ambulance_call = models.ForeignKey('AmbulanceCall', on_delete=models.CASCADE)
    cheque_number = models.CharField(max_length=50, blank=True, null=True)
    cheque_date = models.DateField(blank=True, null=True)
    cheque_attachment = models.FileField(upload_to='cheque_attachments/', blank=True, null=True)
    bank_account_number = models.CharField(max_length=50, blank=True, null=True)
    ifsc_code = models.CharField(max_length=20, blank=True, null=True)
    branch_name = models.CharField(max_length=100, blank=True, null=True)
    upi_transaction_id = models.CharField(max_length=50, blank=True, null=True)
    online_transaction_id = models.CharField(max_length=50, blank=True, null=True)
    payment_gateway = models.CharField(max_length=50, blank=True, null=True)
    other_payment_note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Payment {self.id} - {self.amount} ({self.payment_mode})"

class Medicines(models.Model):
    medicine_name = models.CharField(max_length=255)
    medicine_category = models.CharField(max_length=255, blank=True, null=True)
    medicine_company = models.CharField(max_length=255,blank=True, null=True)
    medicine_composition = models.TextField(blank=True, null=True)
    medicine_group = models.CharField(max_length=255, blank=True, null=True)
    unit = models.CharField(max_length=50, blank=True, null=True)  # e.g., Tablet, Bottle, Syrup
    min_level = models.IntegerField(blank=True, null=True)
    re_order_level = models.IntegerField(blank=True, null=True)
    tax_percentage = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)  # e.g., 5.00%
    box_packing = models.CharField(max_length=50, blank=True, null=True)  # e.g., "10 tablets per strip"
    vat_account = models.CharField(max_length=255, blank=True, null=True)
    rack_number = models.CharField(max_length=50, blank=True, null=True)
    note = models.TextField(blank=True, null=True)
    medicine_photo = models.ImageField(upload_to='medicine_photos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)  # Automatically set when created
    updated_at = models.DateTimeField(auto_now=True)  # Automatically update when modified

    def __str__(self):
        return self.medicine_name
        


class OPD_Prescription(models.Model):
    opd = models.ForeignKey(Opd, on_delete=models.CASCADE,null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    header_note = models.TextField(blank=True, null=True)
    finding_category=models.ForeignKey(Category,on_delete=models.SET_NULL,null=True, blank=True)
    finding_list = models.ForeignKey(Finding, on_delete=models.SET_NULL, null=True, blank=True)
    finding_description = models.CharField(max_length=255, blank=True, null=True)
    pathology = models.CharField(max_length=255, blank=True, null=True)
    radiology = models.CharField(max_length=255, blank=True, null=True)
    footer_note = models.TextField(blank=True, null=True)
    attachment = models.FileField(upload_to="prescriptions/", blank=True, null=True)
    notification_recipients = models.JSONField(default=list, blank=True)  # Store selected roles as a list

    def __str__(self):
        return f"Prescription for {self.patient.name} - {self.created_at.strftime('%Y-%m-%d')}"
    
class OPD_Prescription_Medicines(models.Model):
    opd_prescription = models.ForeignKey(OPD_Prescription,on_delete=models.CASCADE,null=True,blank=True)
    opd = models.ForeignKey(Opd, on_delete=models.CASCADE,null=True, blank=True)
    medicine_category  =models.ForeignKey(MedicineCategory, on_delete=models.SET_NULL, null=True, blank=True)
    medicine = models.ForeignKey(Medicines, on_delete=models.SET_NULL, null=True, blank=True)
    dose = models.ForeignKey(MedicineDosage, on_delete=models.SET_NULL, null=True, blank=True)
    interval = models.ForeignKey(DosageInterval, on_delete=models.SET_NULL, null=True, blank=True)
    duration = models.ForeignKey(DosageDuration, on_delete=models.SET_NULL, null=True, blank=True)
    instruction = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)  # Auto set when created
    updated_at = models.DateTimeField(auto_now=True)  # Auto update when modified

class PostalReceive(models.Model):
    id = models.AutoField(primary_key=True)
    from_title = models.CharField(max_length=100)
    reference_no = models.CharField(max_length=50)
    to_title = models.CharField(max_length=100)
    address = models.TextField()
    note = models.TextField()
    date = models.DateField()
    
    def __str__(self):
        return f"{self.reference_no} - {self.to_title}"

class PostalReceiveDocument(models.Model):
    postal_receive = models.ForeignKey(PostalReceive, on_delete=models.CASCADE, related_name='documents')
    document = models.FileField(upload_to='postalReceive_documents/')
    
    def __str__(self):
        return f"Document for {self.postal_receive.reference_no}"

class PostalDispatch(models.Model):
    id = models.AutoField(primary_key=True)
    to_title = models.CharField(max_length=100)
    reference_no = models.CharField(max_length=50)
    address = models.TextField()
    note = models.TextField()
    from_title = models.CharField(max_length=100)
    date = models.DateField()
    
    def __str__(self):
        return f"{self.reference_no} - {self.to_title}"

class PostalDispatchDocument(models.Model):
    postal_dispatch = models.ForeignKey(PostalDispatch, on_delete=models.CASCADE, related_name='documents')
    document = models.FileField(upload_to='postalDispatch_documents/')
    
    def __str__(self):
        return f"Document for {self.postal_dispatch.reference_no}"

class Complaint(models.Model):
    complain_no = models.PositiveIntegerField(unique=True)  # Change to IntegerField
    complain_type = models.CharField(max_length=100)
    source = models.CharField(max_length=100)
    complain_by = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    date = models.DateField()
    description = models.TextField()
    action_taken = models.TextField()
    assigned = models.CharField(max_length=100)
    note = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.pk:  # Only generate a complaint number if it's a new record
            last_complaint = Complaint.objects.order_by('-complain_no').first()
            self.complain_no = (last_complaint.complain_no + 1) if last_complaint else 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.complain_no} - {self.complain_type}"

class ComplaintDocument(models.Model):
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE, related_name="documents")
    document = models.FileField(upload_to='complaints_documents/')

    def __str__(self):
        return f"Document for {self.complaint.complain_no}"

    
class printappoinments(models.Model):
    header_image = models.ImageField(upload_to="printappointment_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"appointment {self.id}"
    
class printOPDprescription(models.Model):
    header_image = models.ImageField(upload_to="printopdprescription_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"OPDPrescription {self.id}"
    
class printOPDbill(models.Model):
    header_image = models.ImageField(upload_to="printopdbill_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"OPDbill {self.id}"
    
class printIPDprescription(models.Model):
    header_image = models.ImageField(upload_to="printipdprescription_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"IPDPrescription {self.id}"
    
class printIPDbill(models.Model):
    header_image = models.ImageField(upload_to="printipdbill_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"IPDbill {self.id}"
    
class printbillsummary(models.Model):
    header_image = models.ImageField(upload_to="printbillsummary_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"billsummary {self.id}"
    
class printpharmacybill(models.Model):
    header_image = models.ImageField(upload_to="printpharmacybill_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"pharmacybill {self.id}"
    
class printpayslip(models.Model):
    header_image = models.ImageField(upload_to="printpayslip_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"payslip {self.id}"
    
class printpaymentreciept(models.Model):
    header_image = models.ImageField(upload_to="printpaymentreciept_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"paymentreciept {self.id}"
    
class printbirthrecord(models.Model):
    header_image = models.ImageField(upload_to="printbirthrecord_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"birthrecord {self.id}"

#ipd

class PatientDetailsHistory(models.Model):
    patient = models.ForeignKey(PatientDetails, on_delete=models.CASCADE)
    action = models.CharField(max_length=50)
    done_by = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)

class PatientVisitDetails(models.Model):
    patient = models.ForeignKey(PatientDetails, on_delete=models.CASCADE)
    known_allergies = models.TextField(null=True, blank=True)
    remarks = models.TextField(null=True, blank=True)
    tpa = models.CharField(max_length=50, null=True, blank=True)
    tpa_id = models.CharField(max_length=100, null=True, blank=True)
    tpa_validity = models.DateField(null=True, blank=True)
    national_identification_number = models.CharField(max_length=50, null=True, blank=True)
    symptoms_type = models.ForeignKey(sym_type,on_delete=models.CASCADE)
    symptoms_title = models.ForeignKey(sym_head,on_delete=models.CASCADE)
    symptoms_description = models.TextField(null=True, blank=True)
    note = models.TextField(null=True, blank=True)
    previous_medical_issue = models.TextField(null=True, blank=True)
    visit_date = models.DateTimeField()
    case = models.CharField(max_length=100)
    casualty = models.BooleanField(default=False)
    old_patient = models.BooleanField(default=False)
    reference = models.CharField(max_length=100, null=True, blank=True)
    consultant_doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    apply_tpa = models.BooleanField(default=False)
    charge_category = models.CharField(max_length=50)
    charge = models.CharField(max_length=100)
    standard_charge = models.DecimalField(max_digits=10, decimal_places=2)
    applied_charge = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    tax = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    PAYMENT_MODE_CHOICES = [
        ("cash", "Cash"),
        ("bank", "Bank"),
        ("card", "Card"),
        ("upi", "UPI")
    ]
    payment_mode = models.CharField(max_length=20, choices=PAYMENT_MODE_CHOICES)
    cash = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2)
    live_consultation = models.BooleanField(default=False)
    is_antenatal = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
class DischargedPatients(models.Model):
    patient = models.ForeignKey('PatientDetails', on_delete=models.CASCADE, null=True, blank=True)
    ipd = models.ForeignKey('IPD', on_delete=models.CASCADE, null=True, blank=True)
    discharged_date = models.DateTimeField(null=True,blank=True)
    tax = models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    net_amount = models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    
    discharge_status = models.CharField(max_length=20, choices=[
        ('death', 'Death'),
        ('referal', 'Referral'),
        ('normal', 'Normal'),
    ], null=True, blank=True)
    notes = models.CharField(max_length=255, null=True, blank=True)
    diagnosis = models.CharField(max_length=255, null=True, blank=True)
    treatment_home = models.CharField(max_length=255, null=True, blank=True)
    operation = models.CharField(max_length=255, null=True, blank=True)
    investigation = models.CharField(max_length=255, null=True, blank=True)
    death_date = models.DateTimeField(null=True, blank=True)
    guardian_name = models.CharField(max_length=100, blank=True, null=True)
    attachment = models.FileField(upload_to='death_attachment/', null=True, blank=True)
    report = models.CharField(max_length=100, blank=True, null=True)
    referal_date = models.DateTimeField(null=True, blank=True)
    referal_hospital_name = models.CharField(max_length=255, null=True, blank=True)
    referal_reason = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True)
    updated_at = models.DateTimeField(auto_now=True,null=True)
    
class DeathReport(models.Model):
    case_id = models.CharField(max_length=100, null=True, blank=True)
    patient = models.ForeignKey('PatientDetails', on_delete=models.CASCADE, null=True, blank=True)
    death_date = models.DateTimeField(null=True, blank=True)
    guardian_name = models.CharField(max_length=100, blank=True, null=True)
    attachment = models.FileField(upload_to='death_attachment/', null=True, blank=True)
    report = models.CharField(max_length=100, blank=True, null=True)

#End

class StaffPayroll(models.Model):
    CONTRACT_TYPE_CHOICES = [
        ('Permanent', 'Permanent'),
        ('Probation', 'Probation'),
        ('Contract', 'Contract'),
    ]

    id = models.AutoField(primary_key=True)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="payrolls")
    epf_no = models.CharField(max_length=50, unique=True, verbose_name="EPF Number")
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Basic Salary", blank=True, null=True)
    contract_type = models.CharField(max_length=20, choices=CONTRACT_TYPE_CHOICES, verbose_name="Contract Type")
    work_shift = models.CharField(max_length=50, verbose_name="Work Shift")
    work_location = models.CharField(max_length=100, verbose_name="Work Location")

class StaffLeaves(models.Model):
    id = models.AutoField(primary_key=True)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="leaves")
    casual_leave = models.IntegerField(default=0, verbose_name="Casual Leave")
    privilege_leave = models.IntegerField(default=0, verbose_name="Privilege Leave")
    sick_leave = models.IntegerField(default=0, verbose_name="Sick Leave")
    maternity_leave = models.IntegerField(default=0, verbose_name="Maternity Leave")
    paternity_leave = models.IntegerField(default=0, verbose_name="Paternity Leave")
    fever_leave = models.IntegerField(default=0, verbose_name="Fever Leave")
    leave_type = models.ForeignKey(LeaveType, on_delete=models.CASCADE, related_name="staff_leaves", null=True)
    leave_count = models.IntegerField(default=0, verbose_name="Leave Count", null=True)

class StaffBankAccount(models.Model):
    id = models.AutoField(primary_key=True)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="bank_accounts")
    account_title = models.CharField(max_length=100, verbose_name="Account Title")
    bank_account_no = models.CharField(max_length=20, verbose_name="Bank Account Number", null= True, blank=True)
    bank_name = models.CharField(max_length=100, verbose_name="Bank Name")
    ifsc_code = models.CharField(max_length=15, verbose_name="IFSC Code")
    bank_branch_name = models.CharField(max_length=100, verbose_name="Bank Branch Name")


class StaffSocialMediaLinks(models.Model):
    id = models.AutoField(primary_key=True)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="social_media_links")
    facebook_url = models.URLField(max_length=255, blank=True, null=True, verbose_name="Facebook URL")
    twitter_url = models.URLField(max_length=255, blank=True, null=True, verbose_name="Twitter URL")
    linkedin_url = models.URLField(max_length=255, blank=True, null=True, verbose_name="LinkedIn URL")
    instagram_url = models.URLField(max_length=255, blank=True, null=True, verbose_name="Instagram URL")


class StaffDocuments(models.Model):
    id = models.AutoField(primary_key=True)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="documents")
    title = models.CharField(max_length=100, verbose_name="Document Title")
    document = models.FileField(upload_to="staff_documents/", verbose_name="Document File")


class StaffDetailsHistory(models.Model):
    ACTION_CHOICES = [
        ("Created", "Created"),
        ("Edited", "Edited"),
        ("Deleted", "Deleted"),
    ]

    id = models.AutoField(primary_key=True)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="history")
    action = models.CharField(max_length=50, choices=ACTION_CHOICES, verbose_name="Action Type")
    done_by = models.CharField(max_length=255, verbose_name="Performed By")
    timestamp = models.DateTimeField(auto_now_add=True)

class StaffAttendance(models.Model):
    ATTENDANCE_STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
        ('Half Day', 'Half Day'),
        ('Holiday', 'Holiday'),
        ('Half Day Second Shift', 'Half Day Second Shift'),
    ]

    id = models.AutoField(primary_key=True)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="attendances")
    date = models.DateField()
    reason = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=200, choices=ATTENDANCE_STATUS_CHOICES)
    entry_time = models.TimeField(blank=True, null=True)  
    exit_time = models.TimeField(blank=True, null=True)
    
class DoctorShiftDetails(models.Model):
    doctor_shift = models.ForeignKey(DoctorShift, on_delete=models.CASCADE, related_name="details")
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name="details")
    consultation_duration = models.PositiveIntegerField(null=True)
    charge_category = models.ForeignKey(ChargeCategory, null=True, blank=True, on_delete=models.SET_NULL)
    charge = models.ForeignKey(Charges, null=True, blank=True, on_delete=models.SET_NULL)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    class Meta:
        unique_together = ('doctor_shift', 'shift')

    def __str__(self):
        return f"{self.doctor_shift.name} - {self.shift.name} (Consultation: {self.consultation_duration} min)"
        
class ReferralCategory(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name
    
class ReferralCommission(models.Model):
    id = models.AutoField(primary_key=True)
    category = models.CharField(max_length=100) 
    standard_commission = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    commission_for_modules = models.BooleanField(default=False) 
    opd = models.DecimalField(max_digits=5, decimal_places=2)
    ipd = models.DecimalField(max_digits=5, decimal_places=2)
    pharmacy = models.DecimalField(max_digits=5, decimal_places=2)
    pathology = models.DecimalField(max_digits=5, decimal_places=2)
    radiology = models.DecimalField(max_digits=5, decimal_places=2)
    blood_bank = models.DecimalField(max_digits=5, decimal_places=2)
    ambulance = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"{self.category} - {self.standard_commission}%"

class ItemCategory(models.Model):
    id = models.AutoField(primary_key=True)
    item_category = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.item_category

class ItemStore(models.Model):
    id = models.AutoField(primary_key=True)
    item_store_name = models.CharField(max_length=100)
    item_stock_code = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.item_store_name

class ItemSupplier(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    contact_person_name = models.CharField(max_length=100)
    address = models.TextField()
    contact_person_phone = models.CharField(max_length=15)
    contact_person_email = models.EmailField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
        
class item(models.Model):
    item = models.CharField(max_length=100,null=True)
    item_category = models.CharField (max_length=100,null=True)
    unit = models.CharField (max_length=50, null=True)
    description = models.TextField(null=True)
    available_quantity = models.IntegerField(null=True, default=0)

class ItemStockList(models.Model):
    item_category = models.CharField (max_length=100,null=True)
    item = models.ForeignKey(item,on_delete=models.CASCADE)
    supplier = models.CharField(max_length=100,null=True)
    store = models.CharField(max_length=100,null=True)
    quantity = models.IntegerField(null=True)
    purchase_price = models.DecimalField (max_digits=10,decimal_places=2,null=True)
    date = models.DateField()
    description = models.TextField(null=True)
    document = models.FileField(null=True,blank=True,upload_to='files/')

class IssueItem(models.Model):
    user_type = models.CharField(max_length=100, null=True)
    issue_to = models.CharField(max_length=100, null=True)
    issue_by = models.CharField(max_length=100, null=True)
    issue_date = models.DateTimeField(null=True)
    return_date = models.DateTimeField(null=True)
    note = models.TextField(null=True)
    item_category = models.CharField(max_length=100, null=True)
    item = models.ForeignKey(item,on_delete=models.CASCADE)
    quantity = models.IntegerField(null=True)
    available_quantity = models.IntegerField(null=True, default=0)
    status = models.CharField(max_length=50,default=0)
    
#Header & Footer
class DeathFooterContent(models.Model):
    header_image = models.ImageField(upload_to="DeathFooterContent_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"appointment {self.id}"
    
class PathologyFooterContent(models.Model):
    header_image = models.ImageField(upload_to="PathologyFooterContent_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Pathology Footer Content {self.id}"
    
class RadiologyFooterContent(models.Model):
    header_image = models.ImageField(upload_to="RadiologyFooterContent_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Radiology Footer Content {self.id}"
    
class BloodBankFooterContent(models.Model):
    header_image = models.ImageField(upload_to="BloodBankFooterContent_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Blood Bank Footer Content {self.id}"
    
class AmbulanceFooterContent(models.Model):
    header_image = models.ImageField(upload_to="AmbulanceFooterContent_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Ambulance Footer Content {self.id}"
    
class DischargeCardFooterContent(models.Model):
    header_image = models.ImageField(upload_to="DischargeCardFooterContent_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Discharge Card Footer Content {self.id}"
    
class OPDAntenatalFindingFooterContent(models.Model):
    header_image = models.ImageField(upload_to="OPDAntenatalFindingFooterContent_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"OPD Antenatal Finding Footer Content {self.id}"
    
class ObstetricHistoryFooterContent(models.Model):
    header_image = models.ImageField(upload_to="ObstetricHistoryFooterContent_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Obstetric History Footer Content {self.id}"
    
class IPDAntenatalFindingFooterContent(models.Model):
    header_image = models.ImageField(upload_to="IPDAntenatalFindingFooterContent_records/", null=True, blank=True)
    footer_text = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"IPD Antenatal Finding Footer Content {self.id}"
        
#End

class RadiologyTestBill(models.Model):
    bill_no=models.CharField(max_length=100,null=True)
    case_id=models.CharField(max_length=100,null=True)
    test_name=models.CharField(max_length=255,null=True)
    report_days=models.IntegerField()
    report_date=models.DateField()
    tax=models.DecimalField(max_digits=5,decimal_places=2,null=True)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    referral_doctor=models.CharField(max_length=255,null=True,blank=True)
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,null=True)
    note=models.TextField(null=True,blank=True)
    previous_report_value=models.CharField(max_length=255,null=True,blank=True)
    total=models.DecimalField(max_digits=10,decimal_places=2)
    discount=models.DecimalField(max_digits=10,decimal_places=2)
    tax_amount=models.DecimalField(max_digits=10,decimal_places=2)
    net_amount=models.DecimalField(max_digits=10,decimal_places=2)
    payment_mode=models.CharField(max_length=50)
    cash_amount=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    radiology_test=models.ForeignKey(RadiologyTest,on_delete=models.CASCADE,null=True)
    patient=models.ForeignKey(PatientDetails,on_delete=models.CASCADE,null=True)

class RadiologyTestPayment(models.Model):
    bill_no=models.CharField(max_length=100,null=True)
    case_id=models.CharField(max_length=100,null=True)
    radiology_test=models.ForeignKey(RadiologyTest,on_delete=models.CASCADE,null=True)
    patient=models.ForeignKey(PatientDetails,on_delete=models.CASCADE,null=True)
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,null=True)
    generated_by=models.CharField(max_length=100,null=True)
    age=models.IntegerField(null=True)
    gender=models.CharField(max_length=10,null=True)
    blood_group=models.CharField(max_length=5,null=True)
    mobile_no=models.CharField(max_length=15,null=True)
    email=models.EmailField()
    address=models.TextField()
    total=models.DecimalField(max_digits=10,decimal_places=2)
    total_discount=models.DecimalField(max_digits=10,decimal_places=2)
    total_tax=models.DecimalField(max_digits=10,decimal_places=2)
    net_amount=models.DecimalField(max_digits=10,decimal_places=2)
    paid_amount=models.DecimalField(max_digits=10,decimal_places=2)
    due_amount=models.DecimalField(max_digits=10,decimal_places=2,null=True)
    date=models.DateTimeField()
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    payment_mode=models.CharField(max_length=50)
    note=models.TextField(null=True,blank=True)
    test_name=models.CharField(max_length=255,null=True)
    report_days=models.IntegerField()
    report_date=models.DateField()
    tax=models.DecimalField(max_digits=5,decimal_places=2,null=True)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    radiology_test_bill=models.ForeignKey(RadiologyTestBill,related_name='radiologytestbill',on_delete=models.CASCADE,null=True)


class RadiologyTestTransactions(models.Model):
    transaction_id=models.CharField(max_length=100,null=True)
    date=models.DateField()
    mode=models.CharField(max_length=20,null=True)
    note=models.TextField(null=True,blank=True)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    chequeno=models.CharField(max_length=50,null=True)
    chequedate=models.DateField(null=True)
    chequeimage=models.ImageField(upload_to="cheque_photos/", null=True, blank=True)
    accno=models.CharField(max_length=50,null=True)
    ifsccode=models.CharField(max_length=50,null=True)
    bankname=models.CharField(max_length=250,null=True)
    upi=models.CharField(max_length=50,null=True)
    others=models.CharField(max_length=50,null=True)
    radiology_test_bill=models.ForeignKey(RadiologyTestBill,on_delete=models.CASCADE,null=True)
    patient=models.ForeignKey(PatientDetails,on_delete=models.CASCADE,null=True)
    
class OperationCategory(models.Model):
    operation_category = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.operation_category

class OperationName(models.Model):
    operation_name = models.CharField(max_length=100)
    operation_category = models.CharField(max_length=100)

    def __str__(self):
        return self.operation_name

# Pathology Billing        
class PathologyTestBill(models.Model):
    id = models.AutoField(primary_key=True)  # Unique identifier for each pathology test bill
    bill_no = models.CharField(max_length=100)  # Auto-generated unique bill number
    case_id = models.CharField(max_length=100, null=True, blank=True)  # Identifier for the patient's case (if applicable)
    test_name = models.CharField(max_length=255)  # Name of the pathology test
    report_days = models.IntegerField()  # Estimated number of days for report generation
    report_date = models.DateTimeField()  # Date and time when the report is generated
    tax = models.DecimalField(max_digits=5, decimal_places=2)  # Tax percentage applicable to the bill
    amount = models.DecimalField(max_digits=10, decimal_places=2)  # Base amount for the test without tax or discount
    doctor_name = models.CharField(max_length=255, null=True, blank=True)  # Name of the referring doctor, if any
    doctor = models.ForeignKey(Staff, on_delete=models.CASCADE)  # The doctor overseeing the test
    note = models.TextField(null=True, blank=True)  # Additional notes related to the bill or test
    previous_report_value = models.CharField(max_length=255, null=True, blank=True)  # Previous report details for comparison
    total = models.DecimalField(max_digits=10, decimal_places=2)  # Total amount before discount and tax
    discount = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)  # Discount percentage applied to the bill
    discount_amount = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)  # Discount amount applied to the bill
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2)  # Calculated tax amount based on the total
    net_amount = models.DecimalField(max_digits=10, decimal_places=2)  # Final payable amount after discount and tax
    payment_mode = models.CharField(max_length=50)  # Mode of payment (e.g., Cash, UPI)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    due_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    pathology_test = models.ForeignKey(PathologyTest, on_delete=models.CASCADE)  # Reference to the specific pathology test
    patient_details = models.ForeignKey(PatientDetails, on_delete=models.CASCADE)
    generated_by = models.CharField(max_length=255)
    date = models.DateTimeField(auto_now_add=True)
    # Cheque Payment Fields
    cheque_no = models.CharField(max_length=50, null=True, blank=True)
    cheque_date = models.DateField(null=True, blank=True)
    cheque_file = models.FileField(upload_to='cheque_file/', null=True, blank=True)
    # Bank Transfer Fields
    bank_account_no = models.CharField(max_length=50, null=True, blank=True)
    ifsc_code = models.CharField(max_length=20, null=True, blank=True)
    branch_name = models.CharField(max_length=255, null=True, blank=True)
    # UPI Fields
    upi_id = models.CharField(max_length=50, null=True, blank=True)
    #Other payment mode
    other_payment_mode = models.CharField(max_length=255, null=True, blank=True)

class PathologyTestTransactions(models.Model):
    id = models.AutoField(primary_key=True)  # Auto-incrementing primary key
    transaction_id = models.CharField(max_length=100, unique=True)  # Unique transaction reference
    date = models.DateTimeField(default=timezone.now)
    mode = models.CharField(max_length=50)  # Payment mode (Cash, Card, UPI, etc.)
    note = models.TextField(null=True, blank=True)  # Optional transaction notes
    amount = models.DecimalField(max_digits=10, decimal_places=2)  # Transaction amount
    bill_no = models.CharField(max_length=100)
    patient_details = models.ForeignKey(
        PatientDetails, on_delete=models.CASCADE
    )  # Reference to PatientDetails
    # Cheque Payment Fields
    cheque_no = models.CharField(max_length=50, null=True, blank=True)
    cheque_date = models.DateField(null=True, blank=True)
    cheque_file = models.FileField(upload_to='cheque_file/', null=True, blank=True)
    # Bank Transfer Fields
    bank_account_no = models.CharField(max_length=50, null=True, blank=True)
    ifsc_code = models.CharField(max_length=20, null=True, blank=True)
    branch_name = models.CharField(max_length=255, null=True, blank=True)
    # UPI Fields
    upi_id = models.CharField(max_length=50, null=True, blank=True)
    #Other payment mode
    other_payment_mode = models.CharField(max_length=255, null=True, blank=True)
    
class birthrecord(models.Model):
    id = models.AutoField(primary_key=True)  
    child_name = models.CharField(max_length=100)  
    gender = models.CharField(max_length=10)  
    weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)  
    child_photo = models.ImageField(upload_to='child_photos/', null=True, blank=True) 
    birth_date = models.DateTimeField() 
    phone = models.CharField(max_length=15, null=True, blank=True) 
    address = models.TextField(null=True, blank=True) 
    case_id = models.CharField(max_length=50, unique=True)  
    mother_name = models.CharField(max_length=100) 
    mother_photo = models.ImageField(upload_to='mother_photos/', null=True, blank=True) 
    father_name = models.CharField(max_length=100, null=True, blank=True) 
    father_photo = models.ImageField(upload_to='father_photos/', null=True, blank=True) 
    report = models.TextField(null=True, blank=True) 
    attach_document_photo = models.ImageField(upload_to='documents_photos/', null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)   

    def __str__(self):
        return f"{self.child_name} ({self.case_id})"

class deathrecord(models.Model):  
    id = models.AutoField(primary_key=True) 
    case_id = models.CharField(max_length=50) 
    patient = models.ForeignKey(PatientDetails, on_delete=models.CASCADE,null=True,blank=True)
    death_date = models.DateTimeField()
  
    guardian_name = models.CharField(max_length=100)  
    attachment = models.FileField(upload_to='attachments/', blank=True, null=True)  
    report = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)   