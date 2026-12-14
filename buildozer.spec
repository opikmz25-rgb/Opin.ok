[app]
title = Opin.ok
package.name = opinok
package.domain = org.opin.ok
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,RECORD_AUDIO
android.api = 33
android.minapi = 21
android.ndk = 25b
android.sdk = 33
android.build_tools = 33.0.2
android.archs = arm64-v8a,armeabi-v7a
icon.filename = logo-ince.png
presplash.filename = logo-ince.png

[buildozer]
log_level = 2
warn_on_root = 1
p4a.fork = kivy
p4a.branch = v2024.01.21
android.archs = arm64-v8a
