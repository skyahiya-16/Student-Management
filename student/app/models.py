from django.db import models

class Student(models.Model):
    student_id = models.PositiveIntegerField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    dob = models.DateField()
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15)
    present_class = models.CharField(max_length=10)
    blood_group = models.CharField(max_length=150) 
    admission_date = models.DateField()
    total_fees = models.IntegerField()
    paid_fees  = models.IntegerField()
    remaining_fees = models.IntegerField()
    payment_mode = models.CharField(max_length=20)
    fee_status = models.CharField(max_length=20)
    current_address = models.TextField()
    permanent_address = models.TextField()
    previous_class = models.CharField(max_length=10)
    previous_marks = models.FloatField()
    previous_school = models.TextField()
    board = models.CharField(max_length=50)
    profile_image = models.ImageField(upload_to='profile')
    signature = models.FileField(upload_to='signature')
    previous_marksheet = models.FileField(upload_to='marksheet')
    aadhaar_card = models.FileField(upload_to='aadhaar')
    other_documents = models.FileField(upload_to='other')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_id} - {self.first_name} {self.last_name}"



    



    


 