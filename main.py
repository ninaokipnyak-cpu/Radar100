
__version__ = "1.0"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, Line
from kivy.clock import Clock
import math
import random


class Radar(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.angle = 0
        self.objects = [
            (0.25, 0.35),
            (0.65, 0.55),
            (0.45, 0.75)
        ]
        Clock.schedule_interval(self.update_radar, 0.05)

    def update_radar(self, dt):
        self.angle = (self.angle + 2) % 360
        self.draw_radar()

    def draw_radar(self):
        self.canvas.clear()
        with self.canvas:
            cx = self.center_x
            cy = self.center_y
            radius = min(self.width, self.height) * 0.45

            Color(0, 0.08, 0.02, 1)
            Ellipse(pos=(cx-radius, cy-radius),
                    size=(radius*2, radius*2))

            Color(0, 1, 0.2, 1)
            for i in range(1, 5):
                Line(circle=(cx, cy, radius*i/4), width=1)

            Line(points=[cx-radius, cy, cx+radius, cy])
            Line(points=[cx, cy-radius, cx, cy+radius])

            a = math.radians(self.angle)
            Color(0, 1, 0.3, 0.8)
            Line(points=[
                cx, cy,
                cx + radius*math.cos(a),
                cy + radius*math.sin(a)
            ], width=2)

            Color(1, 0, 0, 1)
            for x, y in self.objects:
                Ellipse(
                    pos=(cx-radius+2*radius*x-5,
                         cy-radius+2*radius*y-5),
                    size=(10, 10)
                )


class Radar100App(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            spacing=5
        )

        layout.add_widget(Label(
            text="RADAR100",
            size_hint_y=0.1,
            font_size="25sp"
        ))

        layout.add_widget(Label(
            text="Радиус обзора: 100 метров",
            size_hint_y=0.08
        ))

        layout.add_widget(Radar())

        layout.add_widget(Label(
            text="Карта появится на следующем этапе",
            size_hint_y=0.12
        ))

        return layout


if __name__ == "__main__":
    Radar100App().run()
