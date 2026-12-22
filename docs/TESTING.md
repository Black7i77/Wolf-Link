# Wolf Link 1.3.0 test notes

The developer reported the application working on a Kali Linux laptop. Individual hardware features have not been independently certified.

Automated checks passed for sample route and rate parsing, sample adapter changes, pause and resume, counter arithmetic, privacy masking, and the Wi-Fi password field. Simulations covered diagnostic responses, temporary profile construction, connection activation and refusal to disconnect a changed connection. The application also launched using Qt's offscreen platform. The packaged and rebuilt application payloads matched in a file comparison.

Physical USB removal, hardware radio switches, desktop authorisation prompts, failed passwords, real WPA2 and WPA3 connections, DNS behaviour and other Linux distributions still need separate hardware tests. The test script performs a local adapter read during startup. It uses mocked calls for connection changes and internet diagnostics.

The licence-only package revision 1.3.0-1 keeps the application payload
code and artwork unchanged. Its Debian metadata and copyright notices
are updated. A repeat offscreen test and package comparison are reported
in RELEASE-CHECKS.txt.
