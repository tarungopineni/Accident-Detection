import cv2
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders
from maps import near_by_hospitals
from firebase_ import getmail, setbool, getdata
from firebase_ import set_accident_flag

SENDER_EMAIL = "tarungopineni@gmail.com"
SENDER_PASSWORD = "zvgz tmkp bttg cxib"

def send_frame_via_email(frame, loc):

    # data = getdata("MH43CC1745")
    # mobile = data[0]
    # driver_name = data[1]

    subject = f"🚨 Accident detected at {loc}"

    success, encoded_img = cv2.imencode(".jpg", frame)
    if not success:
        raise RuntimeError("Failed to encode image")

    jpg_bytes = encoded_img.tobytes()

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, SENDER_PASSWORD)

    try:
        hospitals = near_by_hospitals(loc)

        for hospital in hospitals[:2]:
            hospital_name = hospital.tags.get("name", "Unnamed Hospital")
            setbool(hospital_name)
            print(f"Fetching emails for {hospital_name}")

            emails = getmail(hospital_name)

            for receiver in emails:
                msg = MIMEMultipart()
                msg["From"] = SENDER_EMAIL
                msg["To"] = receiver
                msg["Subject"] = subject

                body = f"""
                🚑 EMERGENCY ALERT

                Accident Location: {loc}
                Hospital: {hospital_name}

                Please find the accident image attached.
                """

                msg.attach(MIMEText(body, "plain"))

                part = MIMEBase("application", "octet-stream")
                part.set_payload(jpg_bytes)
                encoders.encode_base64(part)
                part.add_header("Content-Disposition", 'attachment; filename="accident.jpg"')
                msg.attach(part)

                server.sendmail(SENDER_EMAIL, receiver, msg.as_string())
                print(f"Sent email to {receiver}")
                set_accident_flag(hospital_name)

    except Exception as e:
        print("EMAIL ERROR:", e)

    finally:
        server.quit()

    return True