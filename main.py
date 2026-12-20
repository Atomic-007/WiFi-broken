from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.core.window import Window

class WifiBrokenApp(App):
    def build(self):
        self.title = "Wifi Broken"
        Window.clearcolor = (0.055, 0.07, 0.11, 1)

        root = BoxLayout(
            orientation="vertical",
            padding=28,
            spacing=22
        )

        title = Label(
            text="[b]WIFI BROKEN[/b]",
            markup=True,
            font_size="30sp",
            color=(0.35, 0.8, 1, 1),
            size_hint=(1, 0.25)
        )

        subtitle = Label(
            text="Press RUN to execute the Python conditions",
            font_size="15sp",
            color=(0.78, 0.82, 0.9, 1),
            size_hint=(1, 0.15)
        )

        self.result = Label(
            text="Ready",
            font_size="25sp",
            color=(1, 1, 1, 1),
            size_hint=(1, 0.35)
        )

        run_button = Button(
            text="RUN",
            font_size="22sp",
            bold=True,
            size_hint=(1, 0.2),
            background_normal="",
            background_color=(0.08, 0.55, 0.85, 1),
            color=(1, 1, 1, 1)
        )
        run_button.bind(on_press=self.run_code)

        root.add_widget(Widget(size_hint=(1, 0.05)))
        root.add_widget(title)
        root.add_widget(subtitle)
        root.add_widget(self.result)
        root.add_widget(run_button)
        root.add_widget(Widget(size_hint=(1, 0.05)))
        return root

    def run_code(self, instance):
        a = 7
        b = 3
        c = 12

        if a > 5:
            if b > 5:
                output = "P"
            elif c > 10:
                if a + b > c:
                    output = "S"
                else:
                    output = "T"
            else:
                output = "F"
        elif c > a:
            output = "U"
        else:
            output = "P"

        self.result.text = "Output: " + output


if __name__ == "__main__":
    WifiBrokenApp().run()
