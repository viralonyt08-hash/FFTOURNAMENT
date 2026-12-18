from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class FFTournament(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=20
        )

        layout.add_widget(Label(
            text="FF TOURNAMENT",
            font_size=28,
            bold=True
        ))

        layout.add_widget(Label(
            text="Welcome Players!"
        ))

        layout.add_widget(Button(
            text="JOIN TOURNAMENT"
        ))

        layout.add_widget(Button(
            text="LEADERBOARD"
        ))

        return layout

FFTournament().run()
