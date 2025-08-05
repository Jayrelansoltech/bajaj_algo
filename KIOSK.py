import os
import Socket_Sent 
import traceback
def kios_socket_sent():
    try:
        print("Extend_socket_connect")
        Socket_Sent.send_message_to_server("FETCH-KIOSK")
        print("sent trigger")
    except Exception as e:
        print(traceback.print_exc())
            
#kios_socket_sent()
