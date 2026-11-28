[app]

# Nom affiché de l'application
title = Ouvrir Google

# Nom du package (minuscules, sans espaces ni tirets)
package.name = ouvrirgoogle

# Domaine du package (à personnaliser)
package.domain = org.monnom

# Dossier du code source (où se trouve main.py)
source.dir = .

# Extensions de fichiers incluses dans l'APK
source.include_exts = py,png,jpg,kv,atlas,json,ttf

# Version de l'application
version = 0.1

# Dépendances Python
requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow

# Orientation : portrait, landscape ou all
orientation = portrait

# Plein écran (0 = barre d'état visible)
fullscreen = 0

# Permissions Android
android.permissions = INTERNET

# API Android
android.api = 33
android.minapi = 21
android.ndk = 25b

# Architectures ciblées
android.archs = arm64-v8a, armeabi-v7a

# Accepter automatiquement les licences du SDK
android.accept_sdk_license = True

# Sauvegarde automatique Android
android.allow_backup = True

# Branche de python-for-android
p4a.branch = master


[buildozer]

# Niveau de logs (0 = erreurs, 1 = infos, 2 = debug)
log_level = 2

# Avertir si Buildozer est lancé en root
warn_on_root = 1
