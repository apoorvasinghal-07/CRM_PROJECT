from django.db import models

class ApplyApplication(models.Model):

    full_name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    school = models.CharField(max_length=100)
    degree = models.CharField(max_length=100)
    year_completed = models.CharField(max_length=10)
    company_name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    employment_dates = models.CharField(max_length=100)
    skills = models.TextField()
    reference_name = models.CharField(max_length=100)
    relationship = models.CharField(max_length=100)
    reference_phone = models.CharField(max_length=15)
    signature = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name