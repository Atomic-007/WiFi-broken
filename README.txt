WIFI BROKEN - Android APK project
=================================

This is the Python/Kivy source project for the "Wifi Broken" app.
The RUN button executes the corrected conditional code and displays its result.
With the current values (a=7, b=3, c=12), the result is T.

Build an APK
------------

The easiest supported build route is a computer running Linux (or WSL2 on Windows)
with Python and Buildozer installed.

1. Install system dependencies for Buildozer and Android build tools.
2. In this project folder, install Buildozer:
      pip install buildozer
3. Build a debug APK:
      buildozer android debug
4. When the build finishes, the APK will be in the bin/ folder.

Notes
-----
- The project source is included; this ZIP is not itself an APK.
- First Android build downloads Android build dependencies and may take a while.
- package.domain is set to org.example; change it before publishing.
