"""实时时钟 App（Kivy）。

入口文件名必须是 main.py，kivy-ios 打包时按此文件名寻找入口。
"""
from datetime import datetime
import os

import kivy
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.floatlayout import FloatLayout
from kivy.utils import get_color_from_hex

BACKGROUND = get_color_from_hex("#0b1020")
TEXT_COLOR = get_color_from_hex("#ffffff")
ACCENT_COLOR = get_color_from_hex("#4fd1c5")

# Kivy 自带的粗体字体（随 Kivy 一起打包，iOS 上同样可用），让时间数字更醒目
BOLD_FONT = os.path.join(kivy.kivy_data_dir, "fonts", "Roboto-Bold.ttf")


class ClockScreen(FloatLayout):
    """全屏时钟界面。"""

    time_text = StringProperty("--:--:--")
    date_text = StringProperty("")

    def update_time(self, *args):
        """刷新当前时间。"""
        now = datetime.now()
        self.time_text = now.strftime("%H:%M:%S")
        self.date_text = now.strftime("%Y-%m-%d %A")


class ClockApp(App):
    """显示实时时间的应用。"""

    title = "Clock"

    def build(self):
        Window.clearcolor = BACKGROUND
        screen = ClockScreen()
        screen.update_time()
        # 每 0.1 秒刷新一次，保证秒数变化即时显示
        Clock.schedule_interval(screen.update_time, 0.1)
        return screen


Builder.load_string(
    f"""
<ClockScreen>:
    Label:
        id: time_label
        text: root.time_text
        font_name: "{BOLD_FONT.replace(chr(92), "/")}"
        font_size: min(self.width * 0.2, self.height * 0.18)
        color: {TEXT_COLOR}
        font_hinting: "normal"
    Label:
        text: root.date_text
        font_size: sp(18)
        color: {ACCENT_COLOR}
        pos_hint: {{"center_x": 0.5, "center_y": 0.36}}
        size_hint: (1, None)
        height: self.texture_size[1]
"""
)


if __name__ == "__main__":
    ClockApp().run()
