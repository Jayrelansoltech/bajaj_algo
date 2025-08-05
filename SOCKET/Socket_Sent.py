import requests

def send_message_to_server(message):
   # url = "http://localhost:5001/send"
    url = "http://0.0.0.0:5001/send"
    headers = {"Content-Type": "application/json"}
    payload = {"message": message}

    try:
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 200:
            print(f"Message sent successfully: {response.json()}")
        else:
            print(f"Failed to send message. Status code: {response.status_code}")
            print(f"Response: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Error sending message: {e}")

if __name__ == "__main__":
    # Replace this with the message you want to send
    message = "Hello from Python script!"
    while True:
        messageis=input("enter message")
        send_message_to_server(messageis)
