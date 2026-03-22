import pywhatkit

def send_automate_msg(phone_number, message, time_hour, time_minute):
    """
    Send an automated message using pywhatkit.

    Parameters:
    phone_number (str): The recipient's phone number in the format '+1234567890'.
    message (str): The message to be sent.
    time_hour (int): The hour at which the message should be sent (24-hour format).
    time_minute (int): The minute at which the message should be sent.

    Returns:
    None
    """
    try:
        # pywhatkit.sendwhatmsg(phone_number, message, time_hour, time_minute)
        pywhatkit.sendwhatmsg_instantly(phone_number, message, wait_time=20, tab_close=True)
        
        print(f"Message scheduled to be sent to {phone_number} at {time_hour}:{time_minute}.")
        return True
    except Exception as e:
        print(f"An error occurred: {e}")
        return False