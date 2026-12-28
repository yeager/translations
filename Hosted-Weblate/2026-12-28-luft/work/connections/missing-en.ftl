# Follows the radio band number, like "5" in "5 GHz · Channel 36"; $channel is the Wi‑Fi channel number
settings-network-band-channel = GHz · Channel { $channel }
# Only the radio band, like "5 GHz"
settings-network-radio-band = { $band } GHz
# The computer itself, first stop in the path from this computer to the router and DNS server
settings-network-this-computer = This computer
# Button on the current connection that opens its details and settings
settings-network-details = Details
# Current download and upload speed of the connection
settings-network-down = Down
settings-network-up = Up
# A phone sharing its internet over a cable, when the phone doesn't give its name
settings-network-phone = Phone
# Heading above the Wi‑Fi networks nearby, apart from the one this computer is connected to
settings-network-wifi-others = Other networks
# Title of the dialog with the less used network settings
settings-network-more = More network settings
settings-network-hidden-open = Connect to a hidden network…
settings-network-forget-title = Forget { $network }?
settings-network-forget-description = You’ll need its password to connect again.
settings-network-remove-title = Remove { $name }?
settings-network-remove-description = Its settings and keys are deleted.
settings-network-remove-action = Remove
# Button that opens more settings, like the sign-in details of a work network
settings-network-edit = Edit
# Screen-reader label of the button that opens the IPv4 or IPv6 settings; $family is IPv4 or IPv6
settings-network-ip-edit = { $family } settings
# $network is the name of the network the computer is connected to
settings-network-firewall-summary-home = { $network } is a home network
# $network is the name of the network the computer is connected to
settings-network-firewall-summary-public = { $network } is a public network
settings-network-firewall = Firewall
    .description = Devices on a network reach only what you let them.
# A link that opens a window explaining the firewall
settings-network-firewall-how = How this works
settings-network-firewall-how-done = Done
settings-network-firewall-how-networks = Home and public networks
    .description = Every network counts as public until you choose. On home networks, devices can find this computer and reach the apps you allowed there. On public networks, such as in a café or a hotel, they reach only the apps you allowed everywhere, and this computer stays hidden.
settings-network-firewall-how-apps = Apps
    .description = The first time an app waits for connections from other devices, Luft asks whether to let them in. Forget an app’s answer to be asked again.
settings-network-firewall-how-post = Post
    .description = Post is let in on home networks while someone can find this computer. Choosing No one in Post’s settings closes it.
settings-network-firewall-how-extensions = Extensions
    .description = Extensions that take connections from devices on your network are let in on home networks while they're on.
settings-network-firewall-how-services = Services
    .description = Services that run without an app, such as a web or file server, need a port opened for them here.
settings-network-firewall-home = Home
settings-network-firewall-public = Public
settings-network-firewall-unchosen = Counts as public until you choose
settings-network-firewall-offline = Not connected to a network
settings-network-firewall-apps = Apps
settings-network-firewall-post = Post
settings-network-firewall-post-open = Open on home networks
settings-network-firewall-post-closed = Closed, since no one can find this computer
# $app is the name of an app or a program
settings-network-firewall-forget = Forget { $app }
settings-network-firewall-apps-none = No app has asked yet
settings-network-firewall-access-home = Home networks
settings-network-firewall-access-anywhere = All networks
settings-network-firewall-access-blocked = Not allowed
# $app is the name of an app or a program
settings-network-firewall-access-label = Networks that can connect to { $app }
# Shown under a program that isn't part of an installed app, such as one started in a terminal
settings-network-firewall-program = Program on this computer
settings-network-firewall-services = Services
settings-network-firewall-extensions = Extensions
# $ports is a list of port numbers, like 53317
settings-network-firewall-extension-ports =
    { $count ->
        [one] Port { $ports }
       *[other] Ports { $ports }
    }
settings-network-firewall-tcp = TCP
settings-network-firewall-udp = UDP
settings-network-firewall-close-port = Close this port
settings-network-firewall-open-port = Open a port
    .description = For a service on this computer, such as a web or file server
settings-network-firewall-open-port-open = Open a port…
settings-network-firewall-port-number = Port
settings-network-firewall-protocol = Protocol
# Button
settings-network-firewall-open = Open
# Button label while opening a port
settings-network-firewall-opening = Opening
settings-network-firewall-error-port = Enter a port from 1 to 65535
settings-post-visibility = Who can find this computer
settings-post-visibility-no-one = No one
settings-post-visibility-your-devices = Your devices
settings-post-visibility-everyone = Everyone
# $network is the name of the network the computer is connected to
settings-post-public = { $network } is a public network
    .description = Devices nearby can't find this computer here.
settings-post-make-home = Make it a home network
settings-post-name = Name
    .description = What other devices call this computer
settings-post-rename = Rename
settings-post-folder = Save received files in
# Where received files go unless another folder is chosen: the Downloads folder
settings-post-folder-default = Downloads
settings-post-folder-change = Change
settings-post-folder-downloads = Use Downloads
settings-post-devices = Your devices
# $device is a device's name
settings-post-remove = Remove { $device }
settings-post-add = Add a device
# $name is what other devices call this computer, such as "Mara's Laptop"
settings-post-pair = Add a device
    .description = On the other device, send something to { $name } with LocalSend, and enter this PIN when it asks.
settings-post-pair-waiting = Waiting for the device
settings-post-copy-text = Put text from your devices on the clipboard
settings-post-copy-picture = Put a single picture someone sends on the clipboard too
settings-post-localsend = Phones and other computers need LocalSend, on the same network.
settings-post-localsend-link = Get LocalSend
settings-post-cancel = Cancel
settings-post-save = Save
settings-network-vpn-add = Add a VPN
settings-network-wireguard-no-preshared-key = No preshared key
    .description = Traffic recorded today could be decrypted by future quantum computers
# Button that opens a dialog to type in a preshared key
settings-network-wireguard-add-preshared-key = Add key
settings-network-wireguard-preshared-key-dialog = Ask the server’s owner for the same key they set for you.
settings-network-wireguard-error-preshared-key = Enter the whole key, 44 characters long
# Title of the dialog with the less used Bluetooth settings
settings-bluetooth-more = More Bluetooth settings
settings-network-wifi-off = Wi‑Fi is off
settings-network-not-connected = Not connected
settings-post-choose-folder = Save Received Files In
