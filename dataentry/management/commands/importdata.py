from django.core.management.base import BaseCommand
from dataentry.models import Student
import csv
# I want to add some data to the database from a csv file using a custom command.
# Proposed command: python manage.py importdata file_path

class Command(BaseCommand):
    help =  'Import data from a csv file into the database'

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='Path to the csv file to be imported')


    def handle(self, *args, **kwargs):
        # logic goes here
        file_path = kwargs['file_path']
        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                Student.objects.create(**row)

        self.stdout.write(self.style.SUCCESS('Importing data from csv file...'))
        
 