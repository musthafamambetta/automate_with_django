from django.core.management.base import BaseCommand, CommandError
#from dataentry.models import Student
from django.apps import apps
import csv
# I want to add some data to the database from a csv file using a custom command.
# Proposed command: python manage.py importmultipledata file_path model_name

class Command(BaseCommand):
    help =  'Import data from a csv file into the database'

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='Path to the csv file to be imported')
        parser.add_argument('model_name', type=str, help='Name of the model')


    def handle(self, *args, **kwargs):
        # logic goes here
        file_path = kwargs['file_path']
        model_name = kwargs['model_name'].capitalize()

        # search for the model in all the installed apps
        model = None
        for app_config in apps.get_app_configs():
            # try to search for the model in the app
            try:
                model = apps.get_model(app_config.label, model_name)
                break # stop searching if the model is found
            except LookupError:
                continue # model not found in this app, continue searching in the next app.
        if not model:
            raise CommandError(f'Model "{model_name}" not found in any of the installed apps.')

        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                model.objects.create(**row)

        self.stdout.write(self.style.SUCCESS('Importing data from csv file...'))
        
 