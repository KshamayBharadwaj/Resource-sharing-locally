import pywhatkit

phone = input("Enter the phone number (+Country code): ")
msg = input("Enter the message you want to send: ")
hour = int(input("Enter the hour (24hrs format): "))
minute = int(input("Enter the minute: "))

pywhatkit.sendwhatmsg(phone, msg, hour, minute)

print("Message scheduled successfully")
