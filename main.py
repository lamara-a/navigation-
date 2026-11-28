import webbrowser
from kivymd.app import MDApp
from kivymd.uix.button import MDRectangleFlatButton
from kivymd.uix.screen import Screen


class MyApp(MDApp):
    def build(self):
        screen = Screen()

        btn = MDRectangleFlatButton(
            text="Ouvrir Google",
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        btn.bind(on_release=lambda x: webbrowser.open("https://www.google.com"))

        screen.add_widget(btn)
        return screen


MyApp().run()
