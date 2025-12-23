from django.utils.functional import SimpleLazyObject
from .models import Admin, Manager, SuperAdmin, Doctor, Accountant, Role,Radiologist,Pathologist,Pharmacist,Patient,Receptionist,Billing,Nurse,HeadNurse

def get_user_from_session(request):
    """
    Retrieves the logged-in user based on the session data.
    """
    user_id = request.session.get('user_id')
    role_name = request.session.get('role')

    if not user_id or not role_name:
        return None

    # Determine the user model based on the role
    user_model = None
    if role_name == 'Admin':
        user_model = Admin
    elif role_name == 'Manager':
        user_model = Manager
    elif role_name == 'Super Admin':
        user_model = SuperAdmin
    elif role_name == 'Doctor':
        user_model = Doctor
    elif role_name == 'Accountant':
        user_model = Accountant
    elif role_name == 'Receptionist':
        user_model = Receptionist
    elif role_name == 'Pharmacist':
        user_model = Pharmacist
    elif role_name == 'Head Nurse':
        user_model = HeadNurse
    elif role_name == 'Nurse':
        user_model = Nurse
    elif role_name == 'Billing':
        user_model = Billing
    elif role_name == 'Radiologist':
        user_model = Radiologist
    elif role_name == 'Pathologist':
        user_model = Pathologist
    elif role_name == 'Patient':
        user_model = Patient
    

    if not user_model:
        return None

    # Retrieve the user from the correct model
    try:
        return user_model.objects.get(pk=user_id)
    except user_model.DoesNotExist:
        return None

class CustomAuthenticationMiddleware:
    """
    Middleware to retrieve and set the logged-in user based on session data.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.user = SimpleLazyObject(lambda: get_user_from_session(request))
        return self.get_response(request)
