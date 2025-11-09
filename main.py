from udpserver import UDPServer
import json
import pyautogui

# Nonaktifkan failsafe agar kursor bisa bergerak ke seluruh layar
pyautogui.FAILSAFE = False

# Konstanta untuk kalibrasi
SENSITIVITY = 40    # Ubah sesuai kenyamanan gerak
SMOOTHING = 0.8     # 0-1: semakin tinggi, semakin halus

# Variabel untuk smoothing
last_ax = 0
last_ay = 0

def onData(data):
    global last_ax, last_ay

    try:
        jsonData = json.loads(data)
    except Exception as e:
        print("Error parsing JSON:", e)
        return

    sensorType = jsonData.get("type")
    values = jsonData.get("values")

    if sensorType == "android.sensor.accelerometer" and values:
        ax, ay, az = values

        # Filter smoothing agar tidak goyah
        ax = SMOOTHING * last_ax + (1 - SMOOTHING) * ax
        ay = SMOOTHING * last_ay + (1 - SMOOTHING) * ay

        last_ax, last_ay = ax, ay

        # Gerakan mouse (x dan y)
        dx = ax * SENSITIVITY
        dy = -ay * SENSITIVITY  # Dibalik agar arah terasa alami (opsional)

        pyautogui.moveRel(dx, dy, duration=0)

        print(f"Accel x={ax:.3f}, y={ay:.3f}, dx={dx:.1f}, dy={dy:.1f}")

def start_udp_server():
    server = UDPServer(address=("0.0.0.0", 5005))
    server.setDataCallBack(onData)
    server.start()

if __name__ == "__main__":
    print("Menunggu data accelerometer dari HP... (CTRL+C untuk berhenti)")
    start_udp_server()
