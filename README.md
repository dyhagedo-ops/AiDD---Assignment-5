# Dylan Hagedorn Portfolio - Flask Application

This is a Flask web application for Dylan Hagedorn's portfolio website.

## Requirements

- Python 3.7+
- pip

## Installation and Setup

1. **Install dependencies:**
   ```bash
   pip3 install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python3 app.py
   ```
   
   Or use the provided script:
   ```bash
   ./run.sh
   ```

3. **Access the website:**
   Open your browser and go to: `http://localhost:5000`

## Features

- **Home Page**: Welcome page with introduction
- **About Page**: Personal information and profile photo
- **Resume Page**: Embedded PDF resume
- **Projects Page**: Embedded project PDFs
- **Contact Page**: Contact form with validation
- **Mobile Responsive**: Hamburger menu for mobile devices
- **Form Validation**: Client-side and server-side validation

## File Structure

```
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── run.sh                # Quick start script
├── templates/            # HTML templates
│   ├── index.html
│   ├── about.html
│   ├── resume.html
│   ├── projects.html
│   ├── contact.html
│   └── thankyou.html
├── static/               # Static files
│   ├── css/
│   │   └── styles.css
│   ├── images/
│   │   └── al28281_A1101228-a.jpg
│   └── pdfs/
│       ├── Dylan Hagedorn - Resume - MSIS.pdf
│       ├── Economic Consulting Capstone Final (3).pdf
│       └── Capstone Predictive (1).pdf
└── .prompt/
    └── dev_notes.md      # AI development notes
```

## Contact Form

The contact form includes:
- First Name (required)
- Last Name (required)
- Email Address (required, validated)
- Password (required, min 8 characters)
- Confirm Password (required, must match)

Both client-side and server-side validation are implemented.

## Development

- **Debug Mode**: The app runs in debug mode by default
- **Host**: Accessible on all network interfaces (0.0.0.0)
- **Port**: 5000
