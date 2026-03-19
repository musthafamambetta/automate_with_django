import csv
from django.core.management.base import BaseCommand
from dataentry.models import Student
import datetime

# proposed command: python manage.py exportdata
class Command(BaseCommand):
    help = 'Export data from the database to a csv file'

    def handle(self, *args, **kwargs):
        # fetch the data from the database
        students = Student.objects.all()

        # generate the timestamp of current date and time
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    
        # define the csv file/path
        file_path = f'exported_students_data_{timestamp}.csv'
        
        # open the csv file and write the data
        with open(file_path, 'w', newline='') as file:
            writer = csv.writer(file)
            # write the header row
            writer.writerow(['Roll No', 'Name', 'Age'])

            # write the data rows
            for student in students:
                writer.writerow([student.roll_no, student.name, student.age])
        self.stdout.write(self.style.SUCCESS(f'Data exported successfully to {file_path}'))

