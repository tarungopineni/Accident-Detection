import pyrebase

my_config = {
    "apiKey": "xxxxxxxxxxxxxxxxxxxxx",
    "authDomain": "python-b71a9.firebaseapp.com",
    "databaseURL": "xxxxxxxxxxxxxxxxxxx",
    "projectId": "python-b71a9",
    "storageBucket": "python-b71a9.firebasestorage.app",
    "messagingSenderId": "810660670598",
    "appId": "1:810660670598:web:5d0f0e2f2dd72b62a77507",
    "measurementId": "G-6SQXQ45HN9"
}

firebase = pyrebase.initialize_app(my_config)
database = firebase.database()

def push(hospital_name, mail_ids):
    existing = database.child("hospitals").child(hospital_name).child("mail_ids").get().val()
    existing = existing or []

    for mail in mail_ids:
        if mail not in existing:
            existing.append(mail)

    database.child("hospitals").child(hospital_name).set({
        "mail_ids": existing,
        "alert_sent": False
    })

def getmail(hospital_name):
    data = database.child("hospitals").child(hospital_name).child("mail_ids").get()
    return data.val() or []

def setbool(hospital_name):
    database.child("hospitals").child(hospital_name).update({
        "alert_sent": True
    })

def getdata(hospital_name):
    return getmail(hospital_name)

def set_accident_flag(hospital_name):
    database.child("hospitals").child(hospital_name).update({
        "isAccident": True
    })