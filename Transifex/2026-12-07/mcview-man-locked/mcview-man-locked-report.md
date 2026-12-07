# OBD Workbench

A GNOME desktop application for reading OBD-II diagnostic trouble codes from ELM327-compatible serial adapters. The project is inspired by the open-source Android app AndrOBD.

## Features

- GTK 4 and libadwaita interface
- Connect to USB serial ELM327 adapters
- Read and describe stored OBD-II powertrain codes (Mode 03)
- English source strings with Swedish gettext translation

## Run

Dependencies: Python 3, GTK 4, libadwaita, PyGObject, and pyserial.

```sh
python3 -m pip install --user pyserial
python3 main.py
```

The adapter must be accessible to your user through the system's serial device permissions. The initial prototype scans the first available serial port at 38400 baud.

## Localization

Update `po/sv.po` and compile the catalog:

```sh
msgfmt po/sv.po -o locale/sv/LC_MESSAGES/obd-workbench.mo
```

## License

GPL-3.0-or-later
