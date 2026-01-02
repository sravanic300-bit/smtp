import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT"))
EMAIL_PORT = int(os.getenv("EMAIL_PORT"))
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

#email will be sent to each addresss in this list
recipients = [
    "anushak3016@gmail.com",
    "suneethalakshmi53@gmail.com",
    "pallaharika944@gmail.com",
    "chandasravani58@gmail.com"
    
]
#step5: define the email msg
message="""Subject: Python Training Notification
Hello

This is  your friend sravani. 
How are You my friend , are you ate tiffin. 
All the best for your future ra chadhukondi bagupadandi reels chusukunta undakandi ra.


please do not reply to this email.

Regards,
sravani chanda
sravanic300@gmail.com
"""

#step6: create SMTP connection
#connect to SMTP server using host and port
server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)

#enable TLS encryption for secure communication
server.starttls()

#step7: logi to the email server

#authenticate using sender email and password from .env
server.login(EMAIL_USER, EMAIL_PASSWORD)

#step 8: send email recipient email address
for receiver in recipients:

#send email
#sendmail(sender, receiver, message)
    server.sendmail(
        EMAIL_USER, #sender email
        receiver,   #receiver email
        message     #email content
    )

    #print confirmation after sending each email
    print(f"Email sent successfully to {receiver}")

#step9: close SMTP connection

#always close the connection after sending emails
server.quit()