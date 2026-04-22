import os
import smtplib
import datetime as dt
import pandas as pd
from random import choice

def send_wish(message, receiver_mail):
    sender_mail = "@gmail.com"
    password = "[password]"

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=sender_mail, password=password)
        connection.sendmail(
            from_addr=sender_mail,
            to_addrs=receiver_mail,
            msg=f"Subject:Wishes for you!!\n\n {(message)}",
        )

data = pd.read_csv("birthdays.csv")

today = dt.datetime.now()

today_birthdays = data[
    (data["month"] == today.month) &
    (data["day"] == today.day)
]

for _, person in today_birthdays.iterrows():

    file_name = choice(os.listdir("./letter_templates"))
    file_path = os.path.join("letter_templates", file_name)

    with open(file_path, "r") as wish_file:
        wish = wish_file.read()
        wish = wish.replace("[NAME]",  f"{person['name']}")

    send_wish(wish,person["email"])




