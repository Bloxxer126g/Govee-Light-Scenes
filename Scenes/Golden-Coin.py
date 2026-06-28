from govee import GoveeClient
from time import sleep

client = GoveeClient(api_key="your-api-key-here")

devices = client.discover_devices()
ESDev1 = client.get_device("Escape Room Light 1")
ESDev2 = client.get_device("Escape Room Light 2")

client.power(ESDev1, on=True)
client.set_brightness(ESDev1, 100)
client.set_color(ESDev1, (255, 210, 0))
client.set_color_temperature(ESDev1, 2000)
client.power(ESDev2, on=True)
client.set_brightness(ESDev2, 100)
client.set_color(ESDev2, (255, 210, 0))
client.set_color_temperature(ESDev2, 2000)
sleep(5)
client.set_brightness(ESDev1, 10)
client.set_brightness(ESDev2, 10)