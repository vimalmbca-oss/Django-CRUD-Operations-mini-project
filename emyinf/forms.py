from django import forms # type: ignore
from .models import *

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = employee
        fields = ['NAME','AGE','DOB','GENDER',
                  'CONTACT_NO','ADDRESS','JOB_DESC',
                  'JOB_DESC','EMPLOYEMENT_TYPE',
                  'WORK_LOCATION','SALARY']
        widgets = {
            'DOB': forms.DateInput(attrs={'type': 'date'}),       
        }
