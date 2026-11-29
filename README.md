# CyberCheck

## Description

CyberCheck is a web-based cybersecurity toolkit created as my CS50 Final Project.

The application provides several simple tools that allow users to check domains and URLs, evaluate password strength, generate random passwords, generate hashes, and view their previous tool usage from a personal dashboard.

The project was designed to bring several basic cybersecurity checks together into one simple and easy-to-use application.

## Features

### Domain Checker

The Domain Checker allows users to enter a domain and receive information about it, including:

* IP address
* HTTPS status
* HTTP status
* HTTP and HTTPS response times
* Security header checks
* Overall security score

The security score checks for six recommended HTTP security headers:

* Strict-Transport-Security
* Content-Security-Policy
* X-Content-Type-Options
* X-Frame-Options
* Referrer-Policy
* Permissions-Policy

The score is displayed from 0/6 to 6/6 and is categorised as Poor, Moderate, or Good.

### URL Security Checker

The URL Checker analyses a URL for several characteristics that may indicate that it is suspicious or potentially unsafe.

It checks:

* Whether HTTPS is being used
* Whether the URL contains an IP address
* Whether the URL appears to contain a valid domain
* URL length
* Whether the URL contains `@`
* Whether the URL contains an excessive number of subdomains

The results are combined into a score out of 6.

### Password Strength Checker

The Password Strength Checker evaluates a password against several basic requirements:

* Minimum length
* Stronger length requirement
* Uppercase letters
* Lowercase letters
* Numbers
* Special characters

Each requirement contributes to an overall password strength score.

### Password Generator

The Password Generator creates random passwords based on a selected password length.

Users can:

* Choose the password length
* Generate a password
* Copy the generated password to the clipboard

### Hash Generator

The Hash Generator creates hashes for user-provided text using:

* MD5
* SHA-1
* SHA-256
* SHA-512

### User Accounts

CyberCheck includes a basic user authentication system.

Users can:

* Register an account
* Log in
* Log out
* Access protected tools after logging in

User passwords are stored using Werkzeug's password hashing functions rather than storing passwords as plain text.

### Dashboard

Each user has a personal dashboard showing their use of the application.

The dashboard includes:

* Total tool uses
* Usage statistics for individual tools
* Last-used times
* A usage chart
* Recent activity

## Technologies Used

CyberCheck was built using:

* **Python**
* **Flask**
* **SQLite**
* **CS50 SQL**
* **HTML**
* **CSS**
* **JavaScript**
* **Jinja**
* **Werkzeug**
* **Requests**
* **python-dotenv**

Python libraries used include:

* `Flask`
* `cs50`
* `Werkzeug`
* `requests`
* `python-dotenv`
* `hashlib`
* `socket`
* `ipaddress`

## Project Structure

The main project files are organised approximately as follows:

cybercheck/
│
├── app.py
├── cybercheck.db
├── .gitignore
│
├── templates/
│   ├── layout.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── domain.html
│   ├── password.html
│   ├── hash.html
│   └── url.html
│
└── static/
    ├── styles.css
    └── scripts/
        ├── chart.js
        └── password.js


## How It Works

The application is built using Flask.

When a user visits the application, they are required to log in or create an account before accessing the cybersecurity tools.

Flask sessions are used to keep track of the logged-in user. Each tool records activity in the SQLite database, allowing the dashboard to display usage information.

The Domain Checker uses Python's `socket` module to resolve domain names and the `requests` library to make HTTP and HTTPS requests.

The security-header checks inspect the headers returned by the HTTPS request and determine whether each recommended header is present.

The URL Checker uses Python's `ipaddress` module and basic URL analysis to identify potentially suspicious characteristics.

The Password Strength Checker examines the supplied password against several requirements and calculates a score.

The Hash Generator uses Python's built-in `hashlib` library to generate different types of hashes.

## Security

The application uses several basic security practices.

User passwords are hashed using Werkzeug's password hashing functions before being stored in the database.

The Flask secret key is stored in an environment variable rather than being hard-coded directly into `app.py`.

The `.env` file is included in `.gitignore` so that the secret key is not intended to be committed to version control.

Protected pages also check whether a user is logged in before allowing access.

## Design

CyberCheck uses a dark interface designed around a cybersecurity theme.

The interface uses a consistent colour scheme, cards, status indicators, and score displays to make the results easy to understand.

Security results use different colours to communicate their status:

* Red for poor or dangerous results
* Amber for moderate or warning results
* Green for good or successful results

The website also includes responsive CSS so that the application can be used on smaller screens and mobile devices.

## Design Decisions

One of the main goals of the project was to keep the cybersecurity tools understandable rather than attempting to create a full professional security scanner.

For example, the Domain Checker does not attempt to determine whether an entire website is secure. Instead, it performs a small number of straightforward checks that demonstrate concepts such as HTTP status codes, response times, IP addresses, and security headers.

Similarly, the URL Checker uses a collection of simple indicators rather than claiming to determine whether a URL is definitively malicious.

## Future Improvements

Possible future improvements could include:

* More comprehensive security-header checks
* More advanced URL analysis
* Additional password-generation options
* More detailed dashboard statistics
* Improved error handling for network requests
* Additional cybersecurity tools
* More detailed explanations of individual security results
* An admin login that can show more information on users and the option to delete users

## Running the Application Locally

This repository contains the CyberCheck CS50x final project source. It is an educational local application, not a production security scanner.

Requirements: Python 3.10 or later and pip.

```bash
git clone https://github.com/NMC1898/CyberCheck.git
cd CyberCheck
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python init_db.py
cp .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

On Windows, use `py` in place of `python3` and activate the environment with `.venv\Scripts\activate`.

Copy the generated random value into `.env` as `SECRET_KEY=your-generated-value`, replacing the example placeholder. Then start the application:

```bash
flask --app app run
```

Open http://127.0.0.1:5000 and register a new account. Run commands from the project directory.

The original development database is intentionally excluded because it contains account and activity records. `init_db.py` creates the required empty tables; `.gitignore` excludes local databases and secret settings. Never commit your `.env` file.

The domain checker makes network requests to the domain supplied by the user. Use it only for authorised checks and keep the development server local. The URL and header scores are basic indicators, not a verdict that a site is safe.

## Author

Nicholas Clifford.

Created as my CS50 Final Project.
