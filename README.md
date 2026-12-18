# Explore Gilgit-Baltistan

A beginner-friendly Flask tourism and culture website showcasing the landscapes, culture, history, food and festivals of Gilgit-Baltistan.

## Features

- Responsive editorial-style design
- Home page with featured destinations
- Culture, history, food and festivals pages
- Destination directory with live search
- Contact form with server-side validation and flash messages
- Shared navigation and footer using Jinja template inheritance

## Requirements

- Python 3.9+
- Flask

## Run locally

### 1. Open this folder in VS Code

Open the folder that contains `app.py`.

### 2. Create a virtual environment

**Windows PowerShell**
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can use Command Prompt instead:
```bat
venv\\Scripts\\activate.bat
```
Or run Flask without activating the environment:
```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the website

```bash
python app.py
```

Open this address in your browser:

http://127.0.0.1:5000

Stop the server with `Ctrl + C`.

## Project structure

```text
gilgit_baltistan_website/
├── app.py
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── info.html
│   ├── places.html
│   ├── contact.html
│   └── 404.html
└── static/
    ├── css/style.css
    └── js/script.js
```

## Important notes

- Destination photographs load from Unsplash URLs, so an internet connection is needed for those images and Google Fonts.
- Review facts, spellings and local descriptions with reliable local sources before publishing. Gilgit-Baltistan has many distinct communities and traditions; avoid presenting one valley's customs as universal.
- The contact form is a demonstration: it validates input but does not send email or save messages.
- Before deployment, replace the sample `SECRET_KEY` with a strong secret stored in an environment variable, turn off debug mode, and use a production WSGI server.
