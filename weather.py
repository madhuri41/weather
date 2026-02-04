import requests

APIKEY="1c86fc6c838895be210b223dc2fd70af"
City = input("enter a city to get its weather report . .")
data= requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={City}&appid={APIKEY}")
responseData = data.json()
print(responseData)
print()
print(f"{City}has temperature of =>", responseData["main"]["temp"],"k")

print(f"{City}has humidity of =>", responseData["main"]["humidity"],"%")
