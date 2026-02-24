import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todoproject.settings')
django.setup()

from django.contrib.auth.models import User

# Get the first user or create a default one
try:
    user = User.objects.first()
    if user is None:
        # Create a default admin user if none exists
        user = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
except Exception as e:
    print(f"Error: {e}")
    user = User.objects.create_superuser(
        username='admin',
        email='admin@example.com',
        password='admin123'
    )

print(f"Using user ID: {user.id}")
print(f"Username: {user.username}")
