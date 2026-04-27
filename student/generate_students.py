import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker('en_IN')
num_students = 10000

classes = ['8th', '9th', '10th', '11th', '12th', '11th_neet', '12th_neet']
blood_groups = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']
genders = ['male', 'female']
payment_modes = ['cash', 'online', 'cheque', 'card']
fee_statuses = ['partial', 'full', 'pending']
boards = ['CBSE', 'ICSE', 'State Board']

previous_class_map = {
    '8th': '7th', '9th': '8th', '10th': '9th',
    '11th': '10th', '12th': '11th',
    '11th_neet': '10th', '12th_neet': '11th'
}

students_data = []

print(f"🚀 Generating {num_students} students...")

for i in range(1, num_students + 1):
    gender = random.choice(genders)
    first_name = fake.first_name_male() if gender == 'male' else fake.first_name_female()
    last_name = fake.last_name()
    age = random.randint(14, 19)
    today = datetime.now()
    dob = today - timedelta(days=age*365 + random.randint(0, 365))
    email = f"{first_name.lower()}.{last_name.lower()}{i}@email.com"
    mobile = f"98765{random.randint(10000, 99999)}"
    present_class = random.choice(classes)
    admission_date = today - timedelta(days=random.randint(1, 365))
    total_fees = random.choice([40000, 50000, 60000, 70000])
    paid_fees = random.randint(10000, total_fees)
    
    students_data.append({
        'student_id': 1000 + i,
        'first_name': first_name,
        'last_name': last_name,
        'dob': dob.strftime('%Y-%m-%d'),
        'age': age,
        'gender': gender,
        'email': email,
        'mobile': mobile,
        'present_class': present_class,
        'blood_group': random.choice(blood_groups),
        'admission_date': admission_date.strftime('%Y-%m-%d'),
        'total_fees': total_fees,
        'paid_fees': paid_fees,
        'remaining_fees': total_fees - paid_fees,
        'payment_mode': random.choice(payment_modes),
        'fee_status': 'partial' if paid_fees < total_fees else 'full',
        'current_address': fake.address().replace('\n', ', '),
        'permanent_address': fake.address().replace('\n', ', '),
        'previous_class': previous_class_map[present_class],
        'previous_marks': round(random.uniform(60, 95), 1),
        'previous_school': fake.company() + " School",
        'board': random.choice(boards)
    })
    
    if i % 1000 == 0:
        print(f"✅ Generated {i}/{num_students}")

df = pd.DataFrame(students_data)
df.to_excel('students.xlsx', index=False)

print(f"\n🎉 Done! File saved: students.xlsx")