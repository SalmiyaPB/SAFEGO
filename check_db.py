import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE","schoolbus.settings")
django.setup()
from django.db import connection
connection.ensure_connection()
print("usable:", connection.is_usable())