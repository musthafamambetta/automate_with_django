from django.core.management.base import BaseCommand
from dataentry.models import Student

# I want to add some data to the database using a custom command.

class Command(BaseCommand):
    help = 'Insert data into the database'

    def handle(self, *args, **kwargs):
        # logic goes here
        dataset = [
            {'roll_no': '1002', 'name': 'Abin', 'age': 20},
            {'roll_no': '1003', 'name': 'Akhil', 'age': 21},
            {'roll_no': '1004', 'name': 'Hridul', 'age': 20},
            {'roll_no': '1005', 'name': 'Jishnu', 'age': 22},
            {'roll_no': '1006', 'name': 'Minhaj', 'age': 20},
        ]
        for data in dataset:
            roll_no =data['roll_no']
            existing_record = Student.objects.filter(roll_no=roll_no).exists()
            if not existing_record:
                Student.objects.create(roll_no=data['roll_no'], name=data['name'], age=data['age'])
            else:
                self.stdout.write(self.style.WARNING(f'Student with roll_no {roll_no} already exists. Skipping insertion.'))

            
        self.stdout.write(self.style.SUCCESS('Data inserted successfully'))

        