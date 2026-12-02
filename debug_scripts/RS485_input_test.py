import serial

PORT     = "/dev/ttyRS485"
BAUDRATE = 19200
BYTESIZE = serial.EIGHTBITS
PARITY   = serial.PARITY_EVEN
STOPBITS = serial.STOPBITS_ONE

# HEX to send
user_input = input("Enter command: ")
hex_string = user_input.replace(" ", "")
data       = bytes.fromhex(hex_string)

try:
    ser = serial.Serial(PORT,
                        BAUDRATE,
                        BYTESIZE,
                        PARITY,
                        STOPBITS,
                        timeout=2)

    bytes_sent = ser.write(data)
    ser.flush()

    if bytes_sent == len(data):
        print("SUCCESS: Hex string sent")
    else:
        print("FAILED: Not all bytes sent")

    response = ser.read(256)

    if response:
        print("RESPONSE: ", ' '.join(f'{char:02X}' for char in response))
    else:
        print("No response receivedd")

    ser.close()

except Exception as e:
    print("ERROR: ", e)