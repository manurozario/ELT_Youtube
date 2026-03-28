import requests

API_KEY = "AIzaSyBDQ5zHbpw1k4USwVCbtFuXF1PdY5ubvDg"
CHANNEL_NAME = "MrBeast"


url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_NAME}&key={API_KEY}"

response = requests.get(url)

print(response)