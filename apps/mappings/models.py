from django.db import models

class PatientDoctorMapping(models.Model):
    patient = models.ForeignKey('patients.Patient', on_delete=models.CASCADE, related_name='doctor_mappings')
    doctor = models.ForeignKey('doctors.Doctor', on_delete=models.CASCADE, related_name='patient_mappings')

    class Meta:
        unique_together = ('patient', 'doctor')

    def __str__(self):
        return f"{self.patient.name} - {self.doctor.name}"
