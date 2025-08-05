import os
import Socket_Sent 
import traceback
def Extend_socket_sent():
    try:
        Socket_Sent.send_message_to_server("FETCH-OCR")
        print("sent trigger")
    except Exception as e:
        print(traceback.print_exc())
            
