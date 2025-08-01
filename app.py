from flask import Flask, render_template, request
from flask_mail import Mail, Message
from datetime import datetime

app = Flask(__name__)
reminders = []

# ----- Email Config -----
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your_email@gmail.com'      # <== Change this
app.config['MAIL_PASSWORD'] = 'your_app_password'         # <== Change this (use App Password if Gmail)

mail = Mail(app)

# ----- Routes -----
@app.route('/', methods=['GET', 'POST'])
def index():
    message = ""
    if request.method == 'POST':
        task = request.form.get('task')
        email = request.form.get('email')

        if task and email:
            reminders.append((task, email))
            message = f"Reminder added and sent: {task}"

            # Send Email
            send_reminder_email(task, email)

    time_now = datetime.now().strftime("%I:%M %p")
    return render_template('index.html', time_now=time_now, reminders=reminders, message=message)

# ----- Function to send email -----
def send_reminder_email(task, to_email):
    try:
        msg = Message("⏰ New Reminder!", sender=app.config['MAIL_USERNAME'], recipients=[to_email])
        msg.body = f"Hello! Here's your reminder:\n\n{task}\n\nSent from your Virtual Assistant."
        mail.send(msg)
    except Exception as e:
        print("Error sending email:", e)

if __name__ == '__main__':
    app.run(debug=True)
