import pandas as pd
from datetime import datetime, timedelta
import smtplib
from email.mime.text import MIMEText

EXCEL_FILE = r"D:\Auto\tasks.xlsx"
 
SENDER_EMAIL = "noreply@vectorflow.app"
SENDER_PASSWORD = "Vector@43212023"
 
SMTP_SERVER = "smtp.office365.com"
SMTP_PORT = 587
 
LOG_FILE = r"D:\Auto\logs.txt"
 
REMINDER_DAYS = [7, 3]
 
 
def write_log(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")
 
 
write_log("===== Script Started =====")
 
try:
    today = datetime.now().date()
    df = pd.read_excel(EXCEL_FILE)
 
    for index, row in df.iterrows():
        try:
            task_name = str(row['Task Name'])
            recipient = str(row['Email To'])
            due_date = pd.to_datetime(row['Due Date'], dayfirst=True).date()
 
            days_left = (due_date - today).days
 
            write_log(f"Checking task: {task_name}, Due: {due_date}, Days left: {days_left}")
 
            if days_left in REMINDER_DAYS:
 
                subject = f"Reminder: Task due in {days_left} days- AL OEM password reset"
                body = f"""
Hi,
 
This is an automated reminder.

Reset the password for ID 'VMC_Bhushan@ashokleyland.com'
 
Task Name: {task_name}
Due Date: {due_date.strftime('%d-%m-%Y')}
Days Remaining: {days_left}
 
Please take necessary action. 

Kindly Note the new password and check-in in the Common Document where ever neccessary. 

Addtionally, Note the new expire date and Inform it to Parshwa Dedhia.
 
Regards,
Automation System
"""
 
                msg = MIMEText(body)
                msg['Subject'] = subject
                msg['From'] = SENDER_EMAIL
                msg['To'] = recipient
 
                server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
                server.starttls()
                server.login(SENDER_EMAIL, SENDER_PASSWORD)
                server.send_message(msg)
                server.quit()
 
                write_log(f"Email sent to {recipient} for task '{task_name}'")
 
        except Exception as row_error:
            write_log(f"Row error: {row_error}")
 
except Exception as main_error:
    write_log(f"Main error: {main_error}")
 
write_log("===== Script Finished =====\n")

server. Quitserver. Login
