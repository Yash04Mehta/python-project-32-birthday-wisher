# 🎂 Birthday Wisher Automation (Python)

This project is a Python automation script that sends **personalized birthday emails automatically** using data from a CSV file and randomly selected message templates.

It checks today's date, matches birthdays, customizes a message, and sends email wishes using Gmail SMTP.

---

## 🚀 Features

* Reads birthday data from a CSV file
* Detects whose birthday is today
* Selects a random message template
* Personalizes message with recipient name
* Sends automated birthday emails
* Uses Gmail SMTP with TLS encryption

---

## 📁 Project Structure

```
birthday-wisher/
│
├── birthdays.csv
├── main.py
│
├── letter_templates/
│   ├── letter_1.txt
│   ├── letter_2.txt
│   └── letter_3.txt
```

---

## 📄 birthdays.csv Format

Your CSV file should look like this:

```
name,email,year,month,day
John,john@email.com,1999,4,22
Alice,alice@email.com,2000,7,10
```

Only **month** and **day** are used for matching birthdays.

---

## ✉️ Letter Template Format

Example template inside `letter_templates/letter_1.txt`

```
Dear [NAME],

.....

Best wishes,
Yash
```

The placeholder `[NAME]` will be replaced automatically.

---

## ⚙️ Setup Instructions

### Step 1: Install dependencies

```
pip install pandas
```

---

### Step 2: Enable Gmail App Password

Go to:

Google Account → Security → App Passwords

Generate a password and replace:

```
sender_mail = "@gmail.com"
password = "[password]"
```

with your credentials.

Example:

```
sender_mail = "example@gmail.com"
password = "abcdxyz123456"
```

---

### Step 3: Run the script

```
python main.py
```

If someone's birthday matches today's date, they will receive an email automatically 🎉

---

## 🧠 How It Works

The script:

1. Reads birthday data using pandas
2. Gets today's date using datetime
3. Filters matching birthdays
4. Selects a random letter template
5. Replaces `[NAME]` placeholder
6. Sends email using SMTP

---

## 🔐 Important Note

Never upload your real email password to GitHub.

Instead use:

* environment variables
* `.env` files
* or Gmail App Passwords

---

## 📌 Future Improvements

Possible upgrades:

* Add scheduling with cron / Task Scheduler
* Add logging system
* Add GUI version using Tkinter
* Support multiple email providers
* Attach birthday images or GIFs

---

## 🛠 Built With

* Python
* pandas
* smtplib
* datetime
* random
* os

---

