## Tiles

# Subtitle of a toggle tile without its own status
quick-settings-on = On
quick-settings-off = Off
# Context menu of a tile
quick-settings-tile-settings = Settings
quick-settings-tile-remove = Remove
# Context menu of the quick settings panel: "Add" opens a list of removed tiles
quick-settings-add = Add
quick-settings-reset = Reset
quick-settings-battery = Battery
# Battery level shown as the title of the battery tile; $percent is already formatted as a percentage, such as "57%"
quick-settings-battery-level = { $percent }
quick-settings-battery-charging = Charging
quick-settings-battery-discharging = On battery
quick-settings-settings = Settings
# Session actions, shown as buttons in Start and as search results; "Lock" is a verb
quick-settings-lock = Lock
# Menu header of the Wi-Fi tile
network-menu-wifi = Wi-Fi
# Quick settings tile title and menu item for a wired network adapter
network-device-wired = Wired
# Quick settings tile title and menu header
bluetooth-title = Bluetooth
# Quick settings tile title, keep short
dark-style-title = Dark style
# Quick settings tile title, keep short
do-not-disturb-title = Do Not Disturb

## Menus

bluetooth-settings = Bluetooth settings
# Right-click menu of the quick settings button.
taskbar-network-settings = Network settings
# Quick settings tile title
power-profile-title = Power mode
# Power profile name, also shown under the tile title
power-profile-power-saver = Power saver
# Power profile name, also shown under the tile title
power-profile-balanced = Balanced
# Power profile name, also shown under the tile title
power-profile-performance = Performance
power-profile-settings = Power settings
# Quick settings tile title and menu header: keeps the screen from turning off
caffeine-title = Keep awake
# Shown under the tile title. $time is a clock time, like 14:30
caffeine-until = Until { $time }
# Menu item: keep awake with no time limit
caffeine-until-turned-off = Until turned off
caffeine-30-minutes = 30 minutes
caffeine-1-hour = 1 hour
caffeine-2-hours = 2 hours
# Quick settings tile title and menu header: warms the screen's colours at night
night-light-title = Night light
# Shown under the tile title while the screen is warm. $time is a clock time, like 06:30
night-light-until = Until { $time }
# Shown under the tile title while night light waits for its schedule. $time is a clock time, like 20:00
night-light-from = From { $time }
# Shown under the tile title after night light was paused for the rest of the night
night-light-paused = Off until tomorrow
# Menu item that turns night light off for the rest of the night
night-light-pause = Pause until tomorrow
night-light-settings = Night light settings
# Quick settings tile title and menu header
backlight-title = Keyboard backlight
# Keyboard backlight level, shown under its button
backlight-off = Off
backlight-low = Low
backlight-high = High
# Header of the sound input menu
volume-input-title = Sound input
# Header of the sound output menu
volume-output-title = Sound output
volume-sound-settings = Sound settings
volume-mute = Mute
volume-unmute = Unmute
# Name of the volume slider for screen readers
volume-output-slider = Volume
# Name of the microphone volume slider for screen readers
volume-input-slider = Microphone
brightness-title = Brightness
# Tooltip of the arrow on a tile or slider
quick-settings-show-options = Show options

## Tile and menu states

quick-settings-connecting = Connecting
# Bluetooth tile subtitle when several devices are connected
quick-settings-devices = { $count ->
    [one] { $count } device
   *[other] { $count } devices
}
# Battery tile subtitle when charging has finished
quick-settings-battery-full-short = Full
quick-settings-no-devices = No devices
quick-settings-bluetooth-off = Bluetooth is off
quick-settings-wifi-off = Wi-Fi is off
quick-settings-wifi-settings = Wi-Fi settings
quick-settings-connected = Connected
quick-settings-disconnected = Disconnected
# Why the computer is kept from sleeping, shown in power settings
quick-settings-awake-reason = Keep awake
airplane-mode-title = Airplane mode
auto-rotate-title = Auto-rotate
quick-settings-screenshot = Screenshot

displays-configuration-unavailable = The display configuration is no longer available.

quick-settings-battery-plugged-in = Plugged in
quick-settings-battery-until-full = { $duration } until full
quick-settings-battery-left = { $duration } left
quick-battery-hours = { $hours } hr
quick-battery-minutes = { $minutes } min
battery-device-mouse = Mouse
battery-device-keyboard = Keyboard
battery-device-phone = Phone
battery-device-tablet = Tablet
battery-device-controller = Controller
battery-device-pen = Pen
battery-device-touchpad = Touchpad
battery-device-headset = Headset
battery-device-speaker = Speaker
battery-device-headphones = Headphones
battery-device-remote = Remote
battery-device-other = Device
battery-device-low = { $name } battery is low
battery-device-very-low = { $name } battery is very low
battery-device-left = { $percent }% left

network-menu-vpn = VPN
network-menu-vpn-settings = VPN settings
network-menu-mobile = Mobile
network-menu-phone = Phone
network-menu-tether = Bluetooth tethering
