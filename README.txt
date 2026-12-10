LIBRARY MANAGEMENT SYSTEM - SIGNUP AND TEMPLATE FILES

This ZIP contains the signup/login URLs, books app views, and HTML templates.

IMPORTANT:
This is an add-on files package for your existing Django Library Management System.
It is NOT a complete standalone Django project. Your existing project must already
contain manage.py, settings.py, books/models.py (Book model), and books/forms.py
(BookForm). The model must have the fields referenced in views/templates.

HOW TO USE:
1. Extract this ZIP.
2. Copy libraryms/urls.py into your existing libraryms project package, replacing
   the existing urls.py only after taking a backup.
3. Copy books/urls.py and books/views.py into your existing books app.
4. Copy the books/templates/books/ folder into your existing books app.
5. Ensure 'books' is included in INSTALLED_APPS in settings.py.
6. Ensure TEMPLATES has APP_DIRS=True (usual Django default).
7. From the folder containing manage.py, run:

   pip install django
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver

8. Open http://127.0.0.1:8000/signup/

ADMIN:
Log in using the superuser account to access Add Book and Edit Book.

NOTE:
The logout link uses a POST form for compatibility with modern Django versions.
If your existing project uses a different project-package name than 'libraryms',
keep your actual package name and place the URL configuration in its urls.py.
Check that Book model field names match the names used in this package.
