import smtplib
from email.mime.text import MIMEText

def send_confirmation_emails(meeting):
    sender_email = "gaurangitripathi2004@gmail.com"
    password = "zibk qitm vinw khxz"

    subject = f"Meeting Scheduled: {meeting['title']}"
    body = f"""
    Hi Team,

    Meeting has been scheduled:
    Date: {meeting['date']}
    Time: {meeting['time']}

    Participants: {meeting['participants']}

    Regards,
    PropVivo Scheduler Bot
    """

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender_email

    recipients = meeting['participants'].split(',')
    for email in recipients:
        msg['To'] = email.strip()
        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                server.login(sender_email, password)
                server.sendmail(sender_email, email, msg.as_string())
        except Exception as e:
            print(f"Failed to send email to {email.strip()}: {e}")