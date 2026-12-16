
[app]

title = Ibrar App
package.name = ibrarapp
package.domain = org.ibrar

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,txt,tflite
source.exclude_dirs = .git,.venv,venv,bin,__pycache__

version = 0.1

requirements = python3,kivy,plyer

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,RECORD_AUDIO

android.api = 33
android.minapi = 24
android.ndk_api = 24
android.archs = arm64-v8a

android.accept_sdk_license = True

p4a.branch = develop

[buildozer]

log_level = 2
warn_on_root = 1
