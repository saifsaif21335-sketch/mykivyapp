import json
import threading
import urllib.request
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.utils import platform

APP_VERSION = "1.0.0"
VERSION_CHECK_URL = "https://raw.githubusercontent.com/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME/main/version.json"


class MainApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=24, spacing=16)
        self.status_label = Label(text=f"App Version: v{APP_VERSION}")

        btn_perm = Button(text="Grant App Permissions", size_hint=(1, 0.25))
        btn_perm.bind(on_press=self.request_permissions_handler)

        btn_update = Button(text="Check for Updates", size_hint=(1, 0.25))
        btn_update.bind(on_press=self.check_update)

        layout.add_widget(self.status_label)
        layout.add_widget(btn_perm)
        layout.add_widget(btn_update)
        return layout

    def request_permissions_handler(self, _instance):
        if platform == "android":
            from android.permissions import Permission, request_permissions

            request_permissions([
                Permission.ACCESS_FINE_LOCATION,
                Permission.ACCESS_COARSE_LOCATION,
                Permission.CAMERA,
                Permission.READ_MEDIA_IMAGES,
                Permission.READ_MEDIA_VIDEO,
                Permission.READ_MEDIA_AUDIO,
            ])
            self.status_label.text = "Permission dialogs opened."
        else:
            self.status_label.text = "Permissions only apply on Android."

    def check_update(self, _instance):
        self.status_label.text = "Checking for updates..."

        def _fetch():
            try:
                with urllib.request.urlopen(VERSION_CHECK_URL, timeout=10) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                latest = data.get("version", APP_VERSION)
                if latest != APP_VERSION:
                    self.status_label.text = f"New version v{latest} is available!"
                else:
                    self.status_label.text = "You have the latest version."
            except Exception as exc:
                self.status_label.text = f"Check failed: {exc}"

        threading.Thread(target=_fetch, daemon=True).start()


if __name__ == "__main__":
    MainApp().run()
