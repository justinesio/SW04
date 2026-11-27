#Comment Justine Sio

devices = [
    "Desktop PC",
    "Laptop",
    "Router",
    "Switch"
]

print("LAB DEVICE INVENTORY")

for device in devices:
    print(device)

print()
print("Number of devices:", len(devices))


devices.append("Wireless Access Point")	

print("\nAFTER ADDING A DEVICE")

for device in devices:
    print(device)

print("\nACCESSING ITEMS")

print("First device:", devices[0])
print("Third device:", devices[2])

devices[1] = "Faculty Laptop"

print("\nAFTER UPDATING A DEVICE")

for device in devices:
    print(device)

print("\nSEARCH DEVICE")

search_device = input("Enter device to search: ")

if search_device in devices:
    position = devices.index(search_device)
    print("Device found at index:", position)
else:
    print("Device not found.")


devices.remove("Router")

print("\nAFTER REMOVING ROUTER")

for device in devices:
    print(device)


print("\nFINAL DEVICE INVENTORY")

for i in range(len(devices)):
    print(i + 1, devices[i])
