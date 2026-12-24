#!/usr/bin/env python3
import sys, socket, struct
from gi.repository import GLib

sys.path.insert(1, '/opt/victronenergy/dbus-systemcalc-py/ext/velib_python')
from vedbus import VeDbusService
from dbus.mainloop.glib import DBusGMainLoop

KOSTAL_IP = "192.168.178.154"
KOSTAL_PORT = 1502
UNIT_ID = 71
CAPACITY_KWH = 22.1

class KostalSocTank:
    def __init__(self):
        self.dbus = VeDbusService("com.victronenergy.tank.kostal_soc", register=False)

        self.dbus.add_path('/Mgmt/ProcessName', __file__)
        self.dbus.add_path('/Mgmt/ProcessVersion', '4.0-Socket')
        self.dbus.add_path('/Mgmt/Connection', f'Modbus-TCP {KOSTAL_IP}')
        self.dbus.add_path('/DeviceInstance', 295)
        self.dbus.add_path('/ProductId', 0xA142)
        self.dbus.add_path('/ProductName', 'BYD HVM 22.1 (Kostal)')
        self.dbus.add_path('/CustomName', 'Kostal SoC')
        self.dbus.add_path('/Connected', 1)

        self.dbus.add_path('/FluidType', 0)
        self.dbus.add_path('/Capacity', float(CAPACITY_KWH))
        self.dbus.add_path('/Remaining', 0.0, writeable=False)
        self.dbus.add_path('/Level', 0.0, writeable=False)
        self.dbus.add_path('/Status', 0)
        self.dbus.register()

        self._update()
        GLib.timeout_add(15000, self._update)

    def _read_soc(self):
        s = socket.create_connection((KOSTAL_IP, KOSTAL_PORT), timeout=3)
        try:
            # Modbus-TCP Request: TxID=1, Proto=0, Len=6, Unit=71, FC=3, Reg=514, Count=1
            req = struct.pack('>HHHBBHH', 1, 0, 6, UNIT_ID, 3, 514, 1)
            s.sendall(req)
            data = s.recv(32)
            if len(data) >= 11 and data[7] == 3 and data[8] == 2:
                return float(struct.unpack('>H', data[9:11])[0])
            raise ValueError(f"Unerwartete Antwort: {data.hex()}")
        finally:
            s.close()

    def _update(self):
        try:
            soc = self._read_soc()
            if 0.0 <= soc <= 100.0:
                self.dbus['/Level'] = soc
                self.dbus['/Remaining'] = round((soc / 100.0) * CAPACITY_KWH, 2)
                self.dbus['/Status'] = 0
                self.dbus['/Connected'] = 1
        except Exception as e:
            print(f"Modbus-Fehler: {e}")
            self.dbus['/Connected'] = 0
        return True

if __name__ == "__main__":
    DBusGMainLoop(set_as_default=True)
    service = KostalSocTank()
    GLib.MainLoop().run()
