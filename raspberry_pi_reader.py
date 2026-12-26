import time
import requests
import RPi.GPIO as GPIO

# Point this to the PC/Server IP where Django is running (NOT the Raspberry Pi's own IP)
API_URL = "http://<YOUR_DJANGO_PC_IP>:8000/api/temperature/"

SCK_PIN = 25
CS_PIN = 8
SO_PIN = 7

GPIO.setmode(GPIO.BCM)
GPIO.setup(SCK_PIN, GPIO.OUT)
GPIO.setup(CS_PIN, GPIO.OUT)
GPIO.setup(SO_PIN, GPIO.IN)
GPIO.output(CS_PIN, GPIO.HIGH)
GPIO.output(SCK_PIN, GPIO.LOW)


def read_celsius():
    GPIO.output(CS_PIN, GPIO.LOW)
    raw_value = 0
    for _ in range(16):
        GPIO.output(SCK_PIN, GPIO.HIGH)
        raw_value <<= 1
        if GPIO.input(SO_PIN):
            raw_value |= 1
        GPIO.output(SCK_PIN, GPIO.LOW)
    GPIO.output(CS_PIN, GPIO.HIGH)
    if raw_value & 0x4:
        return None
    return (raw_value >> 3) * 0.25


def main():
    try:
        while True:
            celsius = read_celsius()
            if celsius is None:
                print("No thermocouple attached, check the probe wiring")
            else:
                fahrenheit = celsius * 9 / 5 + 32
                print(f"Temperature: {celsius:.2f}°C ~ {fahrenheit:.2f}°F")
                try:
                    resp = requests.post(
                        API_URL,
                        json={
                            "location": args.location,
                            "celsius": round(celsius, 2),
                            "fahrenheit": round(fahrenheit, 2),
                        },
                        timeout=5,
                    )
                    if not resp.ok:
                        print(f"Server error {resp.status_code}: {resp.text}")
                except requests.RequestException as exc:
                    print(f"Failed to send to server: {exc}")
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        GPIO.cleanup()


if __name__ == "__main__":
    main()
