from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.hashers import check_password
from .models import Admin, Manager, SuperAdmin, Doctor, Accountant, Role,Pathologist,Patient,Pharmacist,Radiologist,Receptionist,HeadNurse,Nurse,Billing

class CustomAuthenticationBackend(BaseBackend):
    def authenticate(self, request, username=None, password=None, role_id=None):
        if not username or not password or not role_id:
            return None

        try:
            role = Role.objects.get(id=role_id)
        except Role.DoesNotExist:
            return None

        user_model = None
        if role.name == 'Admin':
            user_model = Admin
        elif role.name == 'Manager':
            user_model = Manager
        elif role.name == 'Super Admin':
            user_model = SuperAdmin
        elif role.name == 'Doctor':
            user_model = Doctor
        elif role.name == 'Accountant':
            user_model = Accountant
        elif role.name == 'Receptionist':
            user_model = Receptionist
        elif role.name == 'Pharmacist':
            user_model = Pharmacist
        elif role.name == 'Head Nurse':
            user_model = HeadNurse
        elif role.name == 'Nurse':
            user_model = Nurse
        elif role.name == 'Billing':
            user_model = Billing
        elif role.name == 'Radiologist':
            user_model = Radiologist
        elif role.name == 'Pathologist':
            user_model = Pathologist
        elif role.name == 'Patient':
            user_model = Patient


        if not user_model:
            return None

        try:
            user = user_model.objects.get(username=username, role=role)
        except user_model.DoesNotExist:
            return None

        if not check_password(password, user.password):
            return None
        


        request.session['user_id'] = user.id
        request.session['role'] = role.name
        request.session['username'] = user.username
        request.session['full_name'] = user.full_name if hasattr(user, 'full_name') else None

        return user

    def get_user(self, user_id):
        for model in [Admin, Manager, SuperAdmin, Doctor, Accountant,Pathologist,Patient,Pharmacist,Radiologist,Receptionist,HeadNurse,Nurse,Billing]:
            try:
                return model.objects.get(pk=user_id)
            except model.DoesNotExist:
                continue
        return None
