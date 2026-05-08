import asyncio
import websockets
import json
import random

async def run_car_simulation():
    uri = "ws://localhost:3000"
    
    try:
        async with websockets.connect(uri) as websocket:
            battery = 100.0
            
            while True:
                # 1. Generate or read your real car data here
                throttle = random.randint(0, 100)
                battery = max(0.0, battery - 0.05) # Simulate slow drain
                range_est = int(battery * 3)
                
                # 2. Package it into a simple dictionary
                payload = {
                    "throttle": throttle,
                    "battery": round(battery, 1),
                    "range": range_est
                }
                
                # 3. Send to the Node.js HUD
                await websocket.send(json.dumps(payload))
                
                # Update 10 times a second
                await asyncio.sleep(0.1) 
                
    except ConnectionRefusedError:
        print("Could not connect. Is the Node.js server running?")

if __name__ == "__main__":
    asyncio.run(run_car_simulation())