from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from django.http import HttpResponse

# Create your views here.
def Send_mail(request):
    subject = "Hello from Mighty Seed"
    msg = "How are you all doing today"
    from_email = "credential.com"
    rcpt = ["user1@u.com","u2@e.com","u3@d.com"]
    send_mail(subject,msg,from_email,rcpt)
    return HttpResponse("<h3>Email was sent</h3>")



def send_contact_email(subject, message, from_email, to_emails):
    msg = Mail(
        from_email=from_email,
        to_emails=to_emails,
        subject=subject,
        html_content=message
    )
    sg = SendGridAPIClient('your_sendgrid_api_key')
    response = sg.send(msg)
    return response