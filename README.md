# KostalSOC in Victron 


This script is built for measurement purposes to display the State of Charge (SOC) of a KOSTAL inverter as a "Fuel" tank level (e.g., in Victron Venus OS).

Good to Know

• I'm not a professional developer.
• Use at your own risk.
• Have fun with it!
• Great for additional use cases like Node-RED, custom dashboards, etc.

Installation & Setup

1. Download the repository into /data/KostalSOC
/data/KostalSOC/kostal_soc_tank.py

(Note: Ensure the filename casing matches your script—e.g., kostal_soc_tank.py vs. Kostal_soc_tank.py—as Linux is case-sensitive.)

2. Configure the IP address:
Open kostal_soc_tank.py and change the IP address to match your KOSTAL inverter.

4. Enable autostart (rc.local):
Add the following line to /data/rc.local so the script starts automatically on boot:
python3 /data/KostalSOC/kostal_soc_tank.py >/dev/null 2>&1 &

5. Start the script:
Either reboot your device or start it manually via SSH / PuTTY by running:
python3 /data/KostalSOC/kostal_soc_tank.py >/dev/null 2>&1 &


Disclaimer & License

• No Affiliation: I am not affiliated with, sponsored by, or paid by Victron Energy, KOSTAL, or any other mentioned manufacturers. 
All product names, logos, and brands are property of their respective owners.

• Private Use Only: This project is intended strictly for private, personal, and non-commercial use.

• No Commercial Resale: Selling, redistributing for profit, or using this project (or parts of it) for commercial purposes is strictly prohibited.
