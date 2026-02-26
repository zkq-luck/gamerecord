[app]

(str) Title of your application
title = 庄家平台记录程序

(str) Package name
package.name = gamerecord

(str) Package domain (needed for android/ios packaging)
package.domain = org.gamerecord

(str) Source files where the main.py live
source.dir = .

(list) Source files to include (let empty to include all the files without using MANIFEST.in)
source.include_exts = py,png,jpg,kv,atlas,json

(list) List of inclusions using pattern matching
source.include_patterns = assets/,images/.png

(list) Application requirements
requirements = python3,kivy,kivymd

(str) Presplash filename
presplash.filename = %(source.dir)s/data/presplash.png

(str) Icon filename
icon.filename = %(source.dir)s/data/icon.png

(list) Supported orientations (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

(list) Android's api level
android.api = 33

(int) Minimum API required
android.minapi = 21

(int) Android NDK version to use
android.ndk = 25b

(list) Android application meta-data to set (key=value format)
android.meta_data =

(str) Android entry point for kivy
android.entrypoint = org.kivy.android.PythonActivity

(list) Supported architectures
android.archs = arm64-v8a,armeabi-v7a

(bool) Indicate if the application should be fullscreen or not
fullscreen = 0

(str) Name of the orientation config
android.wakelock = True

[buildozer]

(int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

(str) Build output directory
output_dir = bin

(list) Build dependencies (dependencies of buildozer itself)
dependencies =

(list) Build internal dependencies (dependencies of included buildozer recipes)
build_dependencies =

[buildozer:android]

(str) Android SDK path to use
android.sdk_path =

(str) Android NDK path to use
android.ndk_path =

(bool) Indicate whether --sign was passed in build
android.sign_keystore =

(str) Path to keystore
android.sign_keystore =

(str) Key to use
android.sign_key_pass =

(str) Key alias
android.sign_key_alias =

(str) Key alias password
android.sign_key_alias_pass =