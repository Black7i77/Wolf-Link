# Wolf Link for Linux

**Wolfrivex Labs · 1.3.0 · Kali Linux / Debian**

Wolf Link shows which network adapters Linux detects, which one it prefers for IPv4 traffic to 1.1.1.1 and how much data each adapter is moving. Use it to tell an idle Wi-Fi connection from a disconnected one without opening a terminal.

![Wolf Link overview with simulated adapter readings](docs/overview.png)

## Install

Download [Wolf-Link-1.3.0-1.deb](dist/Wolf-Link-1.3.0-1.deb) and open it with a graphical Debian package installer. Alternatively, run these commands from the download folder.

```sh
sudo apt install ./Wolf-Link-1.3.0-1.deb
wolf-link
```

Launch **Wolf Link** from the desktop menu as your normal user. The package declares the Python, Qt, NetworkManager and Linux networking dependencies. Verify the download against [SHA256SUMS](dist/SHA256SUMS).

## Use the dashboard

- **Overview** shows link rates, signal and route priority. A preferred route or connected cable alone cannot confirm internet access.
- **Live traffic** plots received and transmitted data from Linux counters. Each adapter has its own scale. A second sample is needed to calculate rates.
- **Advanced** shows the driver, firmware, available bus details and packet counters. A dash means information was unavailable.
- **Diagnostics** offers an optional gateway ping, system name lookup and HTTPS request to example.com. These checks follow the system route and do not test each adapter separately.
- **Stop monitor** pauses sampling. **Start monitor** resumes it. Neither changes a network connection.

![Live traffic with simulated history](docs/traffic.png)

## Wi-Fi controls and privacy

Select a disconnected Wi-Fi adapter and press **Connect**. Choose a visible WPA2 or WPA3 Personal network and enter its password locally. Wolf Link requests a temporary NetworkManager profile. Joining can change DNS and routes while active. Disconnecting can interrupt downloads or calls. Use desktop network settings for saved profiles, hidden networks and enterprise authentication.

The dashboard hides local addresses and network names by default. Check screenshots before sharing. The sample screenshots here use simulated readings. The artwork is AI-generated.

## Source and tests

The [Python application](package/usr/bin/wolf-link) and desktop assets are under package/. With the package dependencies and dpkg-dev installed, run the following from the project root.

```sh
sh tests/run.sh
sh build.sh
```

The rebuilt installer goes into build/. Run `sh tests/run.sh --screenshots` to refresh the example images. See [test notes](docs/TESTING.md) for scope and limitations.

## Licence

Copyright (C) 2026 Scott Pollock / Wolfrivex Labs.

Wolf Link is free software licensed under [GNU GPL version 3](LICENSE)
(GPL-3.0-only). You may use, study, modify and redistribute it under those
terms, including commercial redistribution. The project uses PyQt5 under
its GPL licensing option. Linux dependencies are separately installed and
retain their own licences; this release does not bundle them. The complete
application source, original project assets and build instructions are here.

Package revision 1.3.0-1 adds licence documentation only; the application
code and artwork are unchanged from 1.3.0.
