# Boardly
"Boardly" is a personal board game inventory tracker and digital catalog designed to help board game enthusiasts organize, track, and log their physical board game collections.

A Django project with Tailwind CSS for styling.

## Setup Instructions

### 1. Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Environment Variables

The `.env` file is already configured with MySQL database settings. Update it if needed:

```
MYSQL_DATABASE=tracker_db
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_HOST=localhost
```

### 4. Database Migration

```powershell
python manage.py migrate
```

### 5. Build Tailwind CSS

In a new terminal (with venv activated):

```powershell
npm run build:css
```

This watches for changes in templates and generates CSS to `static/css/output.css`.

### 6. Run Development Server

```powershell
python manage.py runserver
```

Visit `http://localhost:8000/` to see your project.

## Project Structure

```
inventory/
├── config/              # Django project settings
│   ├── settings.py     # Main configuration
│   ├── urls.py         # URL routing
│   ├── views.py        # Views
│   ├── asgi.py
│   └── wsgi.py
├── templates/          # HTML templates
│   ├── base.html       # Base template with Tailwind
│   └── home.html       # Home page
├── static/             # Static files
│   ├── css/
│   │   └── output.css  # Generated Tailwind CSS
│   └── src/
│       └── input.css   # Tailwind input
├── manage.py           # Django management
├── package.json        # Node dependencies
├── requirements.txt    # Python dependencies
└── .env                # Environment variables
```

## Creating New Apps

```powershell
python manage.py startapp myapp
```

Then add `'myapp'` to `INSTALLED_APPS` in `config/settings.py`.

## Creating Templates

- Place Django templates in the `templates/` folder
- They will have access to Tailwind CSS classes
- Create app-specific templates in `templates/app_name/`

## Database

The project is configured to use MySQL. Make sure:

1. MySQL is running on your system
2. Database and user exist (or will be created)
3. Credentials in `.env` are correct

### To troubleshoot MySQL connection:

1. Verify MySQL is running
2. Check `.env` credentials
3. Try creating the database manually if needed

## Available Commands

```powershell
# Create superuser
python manage.py createsuperuser

# Access admin panel
# http://localhost:8000/admin/

# Rebuild Tailwind CSS
npm run build:css

# Collect static files (for production)
python manage.py collectstatic
```

## Tailwind CSS

- Tailwind is configured to scan `templates/**/*.html` and `static/**/*.js`
- Any HTML file you create will automatically have access to Tailwind classes
- Run `npm run build:css` to compile CSS (or use `--watch` for development)

## Troubleshooting

### MySQLdb not found
If you get "No module named 'MySQLdb'", PyMySQL should be installed. Verify with:
```powershell
pip list | grep -i mysql
```

### CSS not loading
1. Make sure `npm run build:css` has been run
2. Check that `output.css` exists in `static/css/`
3. Run `python manage.py collectstatic` if in production

### Port already in use
Change the port:
```powershell
python manage.py runserver 8001
```

## License

ISC
