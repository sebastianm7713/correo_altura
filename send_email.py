from email.mime.text import MIMEText
import smtplib

def send_email(email, height, average_height, count):
    from_email = "sebastianm7713@gmail.com"
    from_password = "hulbiykmswizseom"  # 16 letras
    to_email = email

    subject = "Height data"
    message = f"Hey  idiot there! Your height is <strong>{height}</strong> cm. Average height of all is {average_height} And this is calculed out {count} of people"

    msg = MIMEText(message, "html")
    msg["Subject"] = subject
    msg["From"] = from_email
    msg["To"] = to_email

    gmail = smtplib.SMTP("smtp.gmail.com", 587)  # 👈 AQUÍ ESTABA EL ERROR
    gmail.ehlo()
    gmail.starttls()
    gmail.login(from_email, from_password)
    gmail.send_message(msg)
    gmail.quit()
