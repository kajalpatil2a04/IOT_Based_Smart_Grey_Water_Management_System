Import network 
From machine import Pin, ADC 
Import utime 
Import urequests 
Import ujson 

# -------- WIFI -------- 
Ssid = “Project83” 
Password = “12345678” 

Wlan = network.WLAN(network.STA_IF) 
Wlan.active(True) 
Wlan.connect(ssid, password) 

Print(“Connecting to WiFi…”) 

While not wlan.isconnected(): 
  Utime.sleep(1) 

Ip = wlan.ifconfig()[0] 
Print(“Connected! IP:”, ip) 

# -------- IOT CONFIG -------- 
API_KEY = “0165XLQGWHKB” 
SERVER = https://iot.getyourprojectdone.in 

# -------- TURBIDITY -------- 
Turbidity = ADC(26) 

# -------- ULTRASONIC -------- 
Trig = Pin(3, Pin.OUT) 
Echo = Pin(2, Pin.IN)

Def get_distance(): 
  Trig.low() 
  Utime.sleep_us(2) 
  Trig.high() 
  Utime.sleep_us(10) 
  Trig.low() 

  Timeout = utime.ticks_us() 
  While echo.value() == 0: 

        If utime.ticks_diff(utime.ticks_us(), timeout) > 30000: 
            Return 0 
 
    Start = utime.ticks_us() 
 
    Timeout = utime.ticks_us() 
    While echo.value() == 1: 
        If utime.ticks_diff(utime.ticks_us(), timeout) > 30000: 
            Return 0 
 
    End = utime.ticks_us() 
 
    Duration = utime.ticks_diff(end, start) 
    Distance = (duration * 0.0343) / 2 
    Return distance 
 
# -------- SEND TO IOT -------- 
Def send_to_iot(turb, dist): 
    Payload = { 
        “api_key”: API_KEY, 
        “devices”: [ 
            { 
                “device_name”: “turbidity_sensor”, 
                “sensors”: [ 
                    {“type”: “custom”, “value”: str(turb), “unit”: “raw”} 
                ] 
            }, 
            { 
                “device_name”: “ultrasonic_sensor”, 
                “sensors”: [ 
                    {“type”: “distance”, “value”: str(dist), “unit”: “cm”} 
                ] 
            } 
        ] 
    } 
 
    Try: 
        Res = urequests.post( 
            SERVER + “/api/insert_data.php”, 
            Data=ujson.dumps(payload), 
            Headers={“Content-Type”: “application/json”} 
        ) 
        Print(“Sent:”, res.text) 
        Res.close() 
    Except Exception as e: 
        Print(“Error:”, e) 

# -------- MAIN LOOP -------- 
While True: 
  Turb_value = turbidity.read_u16() 
  Distance = get_distance() 

  If distance is None: 
    Distance = 0 
  Else: 
    Distance = round(distance, 2) 
  Print(“Turbidity:”, turb_value) 
  Print(“Distance:”, distance) 
# ONLY IOT (NO WEBPAGE) 
 Send_to_iot(turb_value, distance) 

 Utime.sleep(10)   # send every 10 sec



