# E-Commerce Web Application

Flask + MySQL full-stack web app with user authentication — ABCA course project.

## Overview

Full-stack e-commerce web application using Flask and MySQL with user registration, login authentication, and product browsing. Includes server-side form validation, session management, and database-driven content rendering.

## Features

- User registration with SAP ID, name, phone, username, password
- Login authentication against MySQL credentials table
- Product browsing with database-driven content via Jinja2 templates
- Animated login/register toggle UI

## Tech Stack

- Python, Flask, MySQL (mysql-connector-python)
- HTML, CSS, JavaScript
- Jinja2 templating

## Project Structure

```
├── main.py              # Flask application server
├── templates/
│   ├── gptlogin.html    # Login/register page with animated toggle
│   ├── Homenew.html     # Product browsing home page
│   ├── registered.html  # Registration success page
│   └── error.html       # Error page
└── sql.sql              # Database schema
```

## Course

ABCA — MPSTME NMIMS (2022)
