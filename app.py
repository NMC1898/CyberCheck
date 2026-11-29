from flask import Flask, render_template, request, session, redirect, url_for
from cs50 import SQL
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from dotenv import load_dotenv
import socket
import requests
import time
import hashlib
import ipaddress
import os


load_dotenv()

app = Flask(__name__)

# secret key in .env file
app.secret_key = os.environ["SECRET_KEY"]

db = SQL("sqlite:///cybercheck.db")

# format time function for dashboard
def format_time(timestamp):
    if not timestamp:
        return None

    try:
        timestamp = datetime.fromisoformat(str(timestamp))
        return timestamp.strftime("%d %b %Y at %I:%M %p")
    except (ValueError, TypeError):
        return None


@app.route("/")
def index():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


# Create a domain checker to return IP Address and HTTP/HTTPS status of entered domain
@app.route("/domain", methods=["GET", "POST"])
def domain():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        try:
            # Get input for domain
            domains = request.form.get("domain")
            # Split the domain to allow the reader to read it properly
            split_domain = domains.split("/")

            # Show requested domains ip address
            ip = socket.gethostbyname(split_domain[0])

            # Start a counter for getting https response time
            https_start = time.perf_counter()
            https_response = requests.get("https://" + domains, allow_redirects=False)
            https_code = https_response.status_code
            https_end = time.perf_counter()
            https_time = round((https_end - https_start) * 1000, 2)

            # Start a counter for http response time
            http_start = time.perf_counter()
            http_response = requests.get("http://" + domains, allow_redirects=False)
            http_code = http_response.status_code
            http_end = time.perf_counter()
            http_time = round((http_end - http_start) * 1000, 2)

            # Show the HTTPS status
            if https_code == 200:
                https_status = "Available"
            elif https_code == 301 or https_code == 302:
                https_status = "Redirected"
            elif https_code == 404:
                https_status = "Not Found"
            else:
                https_status = "Unavailable"

            # Show the HTTP status
            if http_code == 200:
                http_status = "Available"
            elif http_code == 301 or http_code == 302:
                http_status = "Redirected"
            elif http_code == 404:
                http_status = "Not Found"
            else:
                http_status = "Unavailable"

            # Search the headers to see if the site has Strict-Transport-Security in https
            if "Strict-Transport-Security" in https_response.headers:
                hsts = "Present"
            else:
                hsts = "Missing"

            # Do the same for Conent-Security-Policy
            if "Content-Security-Policy" in https_response.headers:
                csp = "Present"
            else:
                csp = "Missing"

            # Same again to check for XCTO
            if "X-Content-Type-Options" in https_response.headers:
                xcto = "Present"
            else:
                xcto = "Missing"

            # Same again to check for xfo
            if "X-Frame-Options" in https_response.headers:
                xfo = "Present"
            else:
                xfo = "Missing"

            # Check for referer policy
            if "Referrer-Policy" in https_response.headers:
                rp = "Present"
            else:
                rp = "Missing"

            # Check for permissions policy
            if "Permissions-Policy" in https_response.headers:
                pp = "Present"
            else:
                pp = "Missing"

            # Create a total score for the headers that are present
            headers = [hsts, csp, xcto, xfo, rp, pp]

            score = 0

            # Add 1 for each present in the loop for the total security score
            for header in headers:
                if header == "Present":
                    score += 1

            created_at = datetime.now()

            db.execute(
                "INSERT INTO activity (user_id, tool, created_at) VALUES (?, ?, ?)",
                session["user_id"],
                "Domain Checker",
                created_at
            )

            return render_template("domain.html",
                                   domain=domains,
                                   ip=ip,
                                   https_status=https_status,
                                   https_code=https_code,
                                   http_status=http_status,
                                   http_code=http_code,
                                   https_time=https_time,
                                   http_time=http_time,
                                   hsts=hsts,
                                   csp=csp,
                                   xcto=xcto,
                                   xfo=xfo,
                                   rp=rp,
                                   pp=pp,
                                   score=score)

        # Return error if invalid
        except:
            error = "Invalid Domain"
            return render_template("domain.html", error=error)

    return render_template("domain.html")


# Create a password strength checker and generator
@app.route("/password", methods=["GET", "POST"])
def password():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        action = request.form.get("action")

        if action == "check":

            # store the password from an input
            pw = request.form.get("password")

            # store the lenght of the password and check if its bigger than 12
            length = len(pw)

            if length >= 12:
                length_check = True
            else:
                length_check = False

            # check if the password is bigger than 16
            if length >= 16:
                strong_check = True
            else:
                strong_check = False

            # look for uppercase letters
            uppercase = False
            for char in pw:
                if char.isupper():
                    uppercase = True

            # look for lowercase letters
            lowercase = False
            for char in pw:
                if char.islower():
                    lowercase = True

            # look for numbers
            number = False
            for char in pw:
                if char.isdigit():
                    number = True

            # look for special characters
            special = False
            for char in pw:
                if not char.isalnum():
                    special = True

            # total the score of true for the strength
            strength = [length_check, strong_check, number, special, lowercase, uppercase]

            score = 0

            for check in strength:
                if check == True:
                    score += 1

            created_at = datetime.now()

            db.execute(
                "INSERT INTO activity (user_id, tool, created_at) VALUES (?, ?, ?)",
                session["user_id"],
                "Password Strength Checker",
                created_at
            )

            return render_template("password.html",
                                   length_check=length_check,
                                   uppercase=uppercase,
                                   lowercase=lowercase,
                                   number=number,
                                   special=special,
                                   strong_check=strong_check,
                                   score=score)

    return render_template("password.html")


@app.route("/activity", methods=["POST"])
def record_activity():

    if "user_id" not in session:
        return {"error": "Not logged in"}, 401

    tool = request.form.get("tool")

    db.execute(
        "INSERT INTO activity (user_id, tool, created_at) VALUES (?, ?, ?)",
        session["user_id"],
        tool,
        datetime.now()
    )

    return {"success": True}


# Create a hash geerator
@app.route("/hash", methods=["GET", "POST"])
def hash_generator():
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        # get the input
        txt = request.form.get("hash")
        # encode it
        code = txt.encode()

        # turn the input into sha-256
        sha256 = hashlib.sha256(code).hexdigest()
        # turn the input into md5
        md5 = hashlib.md5(code).hexdigest()
        # turn the input into sha-1
        sha1 = hashlib.sha1(code).hexdigest()
        # turn the input into sha-512
        sha512 = hashlib.sha512(code).hexdigest()

        created_at = datetime.now()

        db.execute(
            "INSERT INTO activity (user_id, tool, created_at) VALUES (?, ?, ?)",
            session["user_id"],
            "Hash Generator",
            created_at
        )

        # render reults
        return render_template("hash.html",
                               sha256=sha256,
                               sha512=sha512,
                               sha1=sha1,
                               md5=md5)

    return render_template("hash.html")


# Create a URL checker to see if the URL is secure, check for https, ip, the length of the url, how many domains and if it includes @
@app.route("/url", methods=["GET", "POST"])
def url_check():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        # get the original url then make a temporary variable to store it
        original_url = request.form.get("url")
        url = original_url

        # check the beginning of the url for http or https
        if url.startswith("https://") or url.startswith("http://"):
            url = url
        else:
            url = "https://" + url

        # split the url to look for the ip of the address and get the domain
        url_split = url.split("/")[2]

        # https check
        if original_url.startswith("https://"):
            https_check = True
        else:
            https_check = False

        # ip check
        try:
            ip = ipaddress.ip_address(url_split)
            ip_check = True
        except:
            ip_check = False

        # url length check
        if len(url) > 200:
            long_url = True
        else:
            long_url = False

        # check domains
        if "." in url_split and ip_check == False:
            domain_check = True
        else:
            domain_check = False

        # check for @
        if "@" in url:
            at_check = True
        else:
            at_check = False

        # check for many subdomains
        if len(url_split.split(".")) > 3 and ip_check == False:
            many_subdomains = True
        else:
            many_subdomains = False

        # store results in a list then use it to calculate the score
        positive_checks = [domain_check, https_check]
        negative_checks = [at_check, long_url, ip_check, many_subdomains]

        score = 6

        for check in positive_checks:
            if check == False:
                score -= 1
        for check in negative_checks:
            if check == True:
                score -= 1

        created_at = datetime.now()

        db.execute(
            "INSERT INTO activity (user_id, tool, created_at) VALUES (?, ?, ?)",
            session["user_id"],
            "URL Check",
            created_at
        )

        # render the results
        return render_template("url.html",
                               many_subdomains=many_subdomains,
                               https_check=https_check,
                               domain_check=domain_check,
                               ip_check=ip_check,
                               long_url=long_url,
                               at_check=at_check,
                               score=score)

    return render_template("url.html")


# Add a registration page and allow the user to register and create an account
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":

        # store username and password
        username = request.form.get("username")
        password = request.form.get("password")

        # give the password a hash
        password_hash = generate_password_hash(password)

        # check for existing username
        existing_user = db.execute(
            "SELECT * FROM users WHERE username = ?", username)

        # check if the user exists
        if existing_user:
            return render_template("register.html",
                                   error="Username already exists!")

        # if no error, insert into db
        db.execute(
            "INSERT INTO users (username, hash) VALUES (?, ?)", username, password_hash
        )
        return redirect(url_for("login"))

    return render_template("register.html")


# create a login page for users to log into their accounts
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = db.execute(
            "SELECT * FROM users WHERE username = ?",
            username
        )

        # create an error message if the user is invalid
        if not user:
            return render_template("login.html",
                                   error="Username doesn't exist!")
        elif not password:
            return render_template("login.html",
                                   error="Must provide password!")

        # password check and login session and send the user to their dashboard
        if check_password_hash(user[0]["hash"], password):
            session["user_id"] = user[0]["id"]
            return redirect(url_for("dashboard"))
        else:
            # redirect error for incorrect password
            return render_template("login.html",
                                   error="Incorrect password!"
                                   )

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    # Get username
    username = db.execute(
        "SELECT username FROM users WHERE id = ?",
        session["user_id"]
    )

    # Count total uses of all tools
    total_uses = db.execute(
        "SELECT COUNT(*) AS count FROM activity WHERE user_id = ?",
        session["user_id"]
    )[0]["count"]

    # Get usage count for each tool
    tool_usage = db.execute(
        """
        SELECT tool, COUNT(*) AS count
        FROM activity
        WHERE user_id = ?
        GROUP BY tool
        """,
        session["user_id"]
    )

    # Turn usage results into a dictionary
    usage_counts = {
        activity["tool"]: activity["count"]
        for activity in tool_usage
    }

    # Get the last time each tool was used
    last_used = db.execute(
        """
        SELECT tool, MAX(created_at) AS last_used
        FROM activity
        WHERE user_id = ?
        GROUP BY tool
        """,
        session["user_id"]
    )

    # Turn last-used results into a dictionary
    last_used = {
        activity["tool"]: activity["last_used"]
        for activity in last_used
    }

    # Format last-used times
    url_last_used = format_time(last_used.get("URL Check"))
    domain_last_used = format_time(last_used.get("Domain Checker"))
    hash_last_used = format_time(last_used.get("Hash Generator"))
    generator_last_used = format_time(last_used.get("Password Generator"))
    strength_last_used = format_time(
        last_used.get("Password Strength Checker")
    )

    # Get the five most recent activities
    recent_activity = db.execute(
        """
        SELECT tool, created_at
        FROM activity
        WHERE user_id = ?
        ORDER BY created_at DESC
        LIMIT 5
        """,
        session["user_id"]
    )

    # Format recent activity times
    for activity in recent_activity:
        activity["created_at"] = format_time(activity["created_at"])

    # Create data for the usage chart
    usage_data = []

    for row in tool_usage:
        usage_data.append({
            "tool": row["tool"],
            "uses": row["count"]
        })

    return render_template(
        "dashboard.html",
        username=username[0]["username"],
        total_uses=total_uses,
        usage_counts=usage_counts,
        url_last_used=url_last_used,
        domain_last_used=domain_last_used,
        hash_last_used=hash_last_used,
        generator_last_used=generator_last_used,
        strength_last_used=strength_last_used,
        recent_activity=recent_activity,
        usage_data=usage_data
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run()
