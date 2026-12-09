from dataclasses import field
import math

import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class ScientificButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_12
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class CalcApp(ft.Container):
    def init(self):
        self.reset()
        self.width = 400
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        self.result = ft.Text(value="0", size=20, color=ft.Colors.WHITE)
        self.content = ft.Column(
            controls=[
                ft.Row(controls=[self.result], alignment=ft.MainAxisAlignment.END),
                ft.Row(
                    controls=[
                        ScientificButton(content="sin", on_click=self.sci_clicked),
                        ScientificButton(content="cos", on_click=self.sci_clicked),
                        ScientificButton(content="tan", on_click=self.sci_clicked),
                        ScientificButton(content="log", on_click=self.sci_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ScientificButton(content="ln", on_click=self.sci_clicked),
                        ScientificButton(content="√", on_click=self.sci_clicked),
                        ScientificButton(content="x²", on_click=self.sci_clicked),
                        ScientificButton(content="π", on_click=self.sci_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="AC", on_click=self.button_clicked),
                        ExtraActionButton(content="+/-", on_click=self.button_clicked),
                        ExtraActionButton(content="%", on_click=self.button_clicked),
                        ActionButton(content="/", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="7", on_click=self.button_clicked),
                        DigitButton(content="8", on_click=self.button_clicked),
                        DigitButton(content="9", on_click=self.button_clicked),
                        ActionButton(content="*", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="4", on_click=self.button_clicked),
                        DigitButton(content="5", on_click=self.button_clicked),
                        DigitButton(content="6", on_click=self.button_clicked),
                        ActionButton(content="-", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="1", on_click=self.button_clicked),
                        DigitButton(content="2", on_click=self.button_clicked),
                        DigitButton(content="3", on_click=self.button_clicked),
                        ActionButton(content="+", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="0", expand=2, on_click=self.button_clicked),
                        DigitButton(content=".", on_click=self.button_clicked),
                        ActionButton(content="=", on_click=self.button_clicked),
                    ]
                ),
            ]
        )

    def button_clicked(self, e: ft.Event[CalcButton]):
        data = e.control.content
        if self.result.value == "Error" or data == "AC":
            self.result.value = "0"
            self.reset()
        elif data in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "."):
            if self.result.value == "0" or self.new_operand:
                self.result.value = "0." if data == "." else data
                self.new_operand = False
            elif not (data == "." and "." in self.result.value):
                self.result.value = str(self.result.value) + str(data)
        elif data in ("+", "-", "*", "/"):
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.operator = data
            self.operand1 = 0 if self.result.value == "Error" else float(self.result.value)
            self.new_operand = True
        elif data == "=":
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.reset()
        elif data == "%":
            self.result.value = self.format_num(float(self.result.value) / 100)
            self.reset()
        elif data == "+/-":
            val = float(self.result.value)
            if val > 0:
                self.result.value = "-" + str(self.result.value)
            elif val < 0:
                self.result.value = self.format_num(abs(val))
        self.update()

    def format_num(self, num):
        return str(int(num) if num % 1 == 0 else round(num, 8))

    def calculate(self, op1, op2, operator):
        if operator == "+":
            return self.format_num(op1 + op2)
        elif operator == "-":
            return self.format_num(op1 - op2)
        elif operator == "*":
            return self.format_num(op1 * op2)
        elif operator == "/":
            if op2 == 0:
                return "Error"
            return self.format_num(op1 / op2)
        return self.format_num(op2)

    def sci_clicked(self, e: ft.Event[ScientificButton]):
        try:
            val = float(self.result.value)
            btn = e.control.content
            if btn == "sin":
                res = math.sin(math.radians(val))
            elif btn == "cos":
                res = math.cos(math.radians(val))
            elif btn == "tan":
                res = math.tan(math.radians(val))
            elif btn == "log":
                res = math.log10(val)
            elif btn == "ln":
                res = math.log(val)
            elif btn == "√":
                res = math.sqrt(val)
            elif btn == "x²":
                res = val ** 2
            elif btn == "π":
                res = math.pi
            self.result.value = self.format_num(res)
            self.new_operand = True
        except ValueError:
            self.result.value = "Error"
        self.update()

    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.new_operand = True


def main(page: ft.Page):
    page.title = "Appleの電卓のパクリ"
    page.bgcolor = ft.Colors.BLACK
    calc = CalcApp()

    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Container(
                content=calc,
                alignment=ft.Alignment.CENTER,
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main)
