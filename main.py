from twilio.rest import Client 
from datetime import datetime, timedelta
import time, os

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

client = Client(account_sid, auth_token)

def send_whatapp_message(recipient_number, message_body):
    try:
        message = client.messages.create(
            from_='whatsapp:+14155238886',
            body= message_body,
            to=f'whatsapp:{recipient_number}'
        )
        print(f'Message send successfully!! Message SID {message.sid}')
    except Exception as e:
        print(f'An error occurred {e}')

name = input('Enter the recipient name: ')
recipient_number = input('Enter the recipient number with country code:')
message_body= input(f'Enter the message you want to send to {name}')

date_str = input('Enter the date to send the message (YYYY-MM-DD): ')
time_str = input('Enter the time to send the message (HH:MM in 24hr format) ')

schedule_datetime = datetime.strptime(f'{date_str} {time_str}', "%Y-%m-%d %H:%M")
current_time = datetime.now()

time_difference = schedule_datetime - current_time 
delay_seconds = time_difference.total_seconds()

if delay_seconds <= 0:
    print("the entered time is passed in past..  please enter valid date and time")
else:
    print(f'Message scheduled to be sent to {name} at {schedule_datetime}.')
    time.sleep(delay_seconds)
    send_whatapp_message(recipient_number, message_body)




