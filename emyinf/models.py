from django.db import models # type: ignore

# Create your models here.
class employee(models.Model):
    GENDER_CHOICES = [('','Select'),
        ('Male', 'Male'),('Female', 'Female'),('Other', 'Other'),]
    JOB_CHOICES = [
        ('','Select'),
        ('HR','HR'),
        ('data analyst','Data Analyst'),
        ('project manager','Project Manager'),
        ('web developer','Web Developer'),
        ('python developer','Python Developer'),
        ('system analyst','System Analyst'),
        ('network engineer','Network engineer'),
    ]
    EMP_CHOICES = [
        ('','Select'),
        ('full time','Full time'),
        ('part time','Part time'),
        ('contract','Contract'),
        ('intern','Intern'),
    ]
    WORK_CHOICES = [
        ('','Select'),
        ('chennai','Chennai'),
        ('coimbatore','coimbatore'),
        ('bangalore','bangalore'),
        ('hyderabad','hyderabad'),
    ]

    NAME = models.CharField(max_length=100)
    AGE = models.IntegerField()
    DOB = models.DateField(null=True, blank=True)
    GENDER = models.CharField(max_length=50, default=None,choices=GENDER_CHOICES)
    CONTACT_NO = models.CharField(max_length=15)
    ADDRESS = models.TextField(max_length=500)
    JOB_DESC = models.CharField(max_length=100,default=None, choices=JOB_CHOICES)
    EMPLOYEMENT_TYPE = models.CharField(max_length=100,default=None ,choices=EMP_CHOICES)
    WORK_LOCATION = models.CharField(max_length=100,default=None,choices=WORK_CHOICES)
    SALARY = models.IntegerField()

    def __str__(self):
                
        return self.NAME

