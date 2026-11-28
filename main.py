
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.graphics import Color, RoundedRectangle


class CalculatorButton(Button):

    def __init__(self, bg_color, **kwargs):
        super().__init__(**kwargs)

        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)
        self.color = (1, 1, 1, 1)
        self.font_size = 23
        self.bold = True

        with self.canvas.before:
            Color(*bg_color)
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[15]
            )

        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class GPCalculator(App):

    def build(self):

        self.memory = 0
        self.current = ""
        self.first_number = None
        self.operator = None
        self.reset_next = False

        layout = BoxLayout(
            orientation="vertical",
            padding=18,
            spacing=15
        )

        with layout.canvas.before:
            Color(0.07, 0.08, 0.10, 1)
            self.bg = RoundedRectangle(
                pos=layout.pos,
                size=layout.size
            )

        layout.bind(pos=self.update_bg, size=self.update_bg)

        self.display = Label(
            text="0",
            font_size=48,
            color=(1, 1, 1, 1),
            halign="right",
            valign="middle",
            size_hint_y=0.28
        )

        with self.display.canvas.before:
            Color(0.12, 0.13, 0.16, 1)
            self.display_bg = RoundedRectangle(
                pos=self.display.pos,
                size=self.display.size,
                radius=[18]
            )

        self.display.bind(
            pos=self.update_display_bg,
            size=self.update_display_bg
        )

        layout.add_widget(self.display)

        buttons = GridLayout(
            cols=4,
            spacing=9,
            padding=2
        )

        names = [
            "C", "DEL", "M+", "MR",
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "%", "+",
            "="
        ]

        for name in names:

            if name == "=":
                colour = (0.95, 0.34, 0.12, 1)

            elif name in ["+", "-", "*", "/", "%"]:
                colour = (0.91, 0.48, 0.17, 1)

            elif name in ["C", "DEL", "M+", "MR"]:
                colour = (0.25, 0.27, 0.31, 1)

            else:
                colour = (0.16, 0.18, 0.21, 1)

            button = CalculatorButton(
                bg_color=colour,
                text=name
            )

            button.bind(on_press=self.button_clicked)
            buttons.add_widget(button)

        layout.add_widget(buttons)

        return layout

    def update_bg(self, instance, value):
        self.bg.pos = instance.pos
        self.bg.size = instance.size

    def update_display_bg(self, instance, value):
        self.display_bg.pos = instance.pos
        self.display_bg.size = instance.size

    def button_clicked(self, instance):

        value = instance.text

        if value.isdigit():

            if self.reset_next:
                self.current = ""
                self.reset_next = False

            self.current += value
            self.display.text = self.current

        elif value == ".":

            if self.reset_next:
                self.current = ""
                self.reset_next = False

            if "." not in self.current:
                self.current = self.current or "0"
                self.current += "."
                self.display.text = self.current

        elif value in ["+", "-", "*", "/"]:

            if self.operator is not None and self.current:
                self.calculate()

            try:
                self.first_number = float(self.display.text)
            except ValueError:
                return

            self.operator = value
            self.current = ""
            self.reset_next = False

        elif value == "%":

            if self.current:
                try:
                    number = float(self.current) / 100
                    self.current = str(number)
                    self.display.text = self.current
                except ValueError:
                    pass

        elif value == "=":

            self.calculate()

        elif value == "C":

            self.current = ""
            self.first_number = None
            self.operator = None
            self.reset_next = False
            self.display.text = "0"

        elif value == "DEL":

            if self.current and not self.reset_next:
                self.current = self.current[:-1]
                self.display.text = self.current or "0"

        elif value == "M+":

            try:
                self.memory += float(self.display.text)
            except ValueError:
                pass

        elif value == "MR":

            self.current = str(self.memory)
            self.display.text = self.current
            self.reset_next = True

    def calculate(self):

        if self.operator is None or self.first_number is None:
            return

        if not self.current:
            return

        try:

            second_number = float(self.current)

            if self.operator == "+":
                result = self.first_number + second_number

            elif self.operator == "-":
                result = self.first_number - second_number

            elif self.operator == "*":
                result = self.first_number * second_number

            elif self.operator == "/":
                result = self.first_number / second_number

            if result == int(result):
                result = int(result)

            self.display.text = str(result)
            self.current = str(result)

        except ZeroDivisionError:

            self.display.text = "Cannot divide by zero"
            self.current = ""

        self.operator = None
        self.first_number = None
        self.reset_next = True


GPCalculator().run()
