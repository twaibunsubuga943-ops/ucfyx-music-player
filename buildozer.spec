[app]

title = UCFYX Music Player
package.name = ucfyxmusic
package.domain = org.ucfyx

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas

version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = READ_MEDIA_AUDIO,READ_EXTERNAL_STORAGE

android.api = 34
android.minapi = 23

android.archs = arm64-v8a, armeabi-v7a

[buildozer]

log_level = 2
warn_on_root = 1
