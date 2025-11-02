from django.db import models
from doctor.models import Doctor,AvailableTime
from patient.models import Patient
# Create your models here.

APPOINTMENT_TYPE = [
    ('pending','pending'),
    ('running','running'),
    ('completed','completed'),
]

APPOINTMENT_STATUS = [
    ('offline','offline'),
    ('online','online'),
]
class Appointment(models.Model):
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    appointment_types = models.CharField(choices=APPOINTMENT_TYPE,max_length=10,default='pending')
    appointment_status = models.CharField(choices=APPOINTMENT_STATUS,max_length=10,default='online')
    symptom = models.TextField()
    time = models.ForeignKey(AvailableTime,on_delete=models.CASCADE)
    cancel = models.BooleanField(default=False)

    def __str__(self):
        return f"Doctor : {self.doctor.user.first_name},Patient : {self.patient.user.first_name} "