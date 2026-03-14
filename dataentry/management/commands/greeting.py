from django.core.management.base import BaseCommand


# Proposed command = pythom manage.py greeting name
# proposed output = Hello, name, Good morning!

class Command(BaseCommand):
    help = 'Prints a greeting message'

    def add_arguments(self, parser):
        parser.add_argument('name', type=str, help='Specify user name')

                            
    

    def handle(self, *args, **kwargs):
        name = kwargs['name']
        greeting = f'Hello, {name}, Good Morning!'
        self.stdout.write(self.style.SUCCESS(greeting))