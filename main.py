-- coding: utf-8 --
"""
庄家平台记录程序 - Kivy版本
支持Android打包
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.togglebutton import ToggleButton
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.properties import NumericProperty, StringProperty, ListProperty
from kivy.uix.floatlayout import FloatLayout
from kivy.animation import Animation
from kivy.uix.spinner import Spinner

class BetButton(Button):
"""投注按钮"""
bet_type = StringProperty('')
bet_amount = NumericProperty(0)

class MainScreen(BoxLayout):
"""主界面"""
def init(self, **kwargs):
super().init(**kwargs)
self.orientation = 'vertical'
self.spacing = dp(10)
self.padding = dp(10)

    # 数据
    self.records = []
    self.initial_points = 10000
    self.initial_cash = 10000
    self.current_points = 10000
    self.current_cash = 10000
    self.bet_amounts = {'庄': 0, '闲': 0, '和': 0, '庄对': 0, '闲对': 0}
    self.current_bet_type = None
    self.current_amount = None

    # 创建UI
    self.create_ui()

def create_ui(self):
    """创建界面"""

    # 第一行：金色投注标题
    title_layout = BoxLayout(size_hint_y=None, height=dp(60))
    title_layout.add_widget(Label(
        text='投注',
        font_size=dp(28),
        bold=True,
        color=(0.72, 0.53, 0.04, 1),  # 金色
        size_hint_x=1
    ))
    self.add_widget(title_layout)

    # 第二行：投注按钮
    bet_layout = BoxLayout(size_hint_y=None, height=dp(150), spacing=dp(10))
    bet_types = ['庄', '闲', '和', '庄对', '闲对']

    self.bet_buttons = {}
    self.bet_labels = {}

    for bet_type in bet_types:
        # 按钮布局
        btn_layout = BoxLayout(orientation='vertical', size_hint_x=0.2)
        btn_layout.spacing = dp(5)

        # 投注按钮
        bet_btn = BetButton(
            text=bet_type,
            font_size=dp(16),
            bold=True,
            bet_type=bet_type,
            background_color=(0.13, 0.60, 0.95, 1),  # 蓝色
            color=(1, 1, 1, 1)
        )
        bet_btn.bind(on_press=self.on_bet_button_press)
        self.bet_buttons[bet_type] = bet_btn
        btn_layout.add_widget(bet_btn)

        # 金额显示
        amount_label = Label(
            text='0',
            font_size=dp(14),
            bold=True,
            color=(0, 0, 1, 1),
            size_hint_y=None,
            height=dp(30)
        )
        self.bet_labels[bet_type] = amount_label
        btn_layout.add_widget(amount_label)

        bet_layout.add_widget(btn_layout)

    self.add_widget(bet_layout)

    # 第三行：总投注
    total_layout = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))
    total_layout.add_widget(Label(
        text='总投注:',
        font_size=dp(16),
        bold=True,
        size_hint_x=0.3
    ))
    self.total_label = Label(
        text='0',
        font_size=dp(20),
        bold=True,
        color=(1, 0, 0, 1),
        size_hint_x=0.7
    )
    total_layout.add_widget(self.total_label)
    self.add_widget(total_layout)

    # 底部：切换按钮
    switch_layout = BoxLayout(size_hint_y=None, height=dp(80), spacing=dp(10))
    switch_layout.padding = dp(5)

    self.bet_page_btn = Button(
        text='投注页面',
        font_size=dp(14),
        bold=True,
        background_color=(0.30, 0.69, 0.31, 1),  # 绿色
        color=(1, 1, 1, 1),
        size_hint_x=0.3
    )
    self.bet_page_btn.bind(on_press=self.show_bet_page)
    switch_layout.add_widget(self.bet_page_btn)

    self.settle_page_btn = Button(
        text='结算页面',
        font_size=dp(14),
        bold=True,
        background_color=(1.0, 0.60, 0.0, 1),  # 橙色
        color=(1, 1, 1, 1),
        size_hint_x=0.3
    )
    self.settle_page_btn.bind(on_press=self.show_settle_page)
    switch_layout.add_widget(self.settle_page_btn)

    clear_btn = Button(
        text='清空记录',
        font_size=dp(12),
        size_hint_x=0.3
    )
    clear_btn.bind(on_press=self.clear_records)
    switch_layout.add_widget(clear_btn)

    self.add_widget(switch_layout)

    # 页面容器
    self.pages_container = FloatLayout()
    self.add_widget(self.pages_container)

    # 创建两个页面
    self.create_bet_page()
    self.create_settle_page()

    # 默认显示投注页面
    self.bet_page.pos_hint = {'x': 0, 'y': 0}
    self.bet_page.opacity = 1
    self.settle_page.pos_hint = {'x': 1, 'y': 0}
    self.settle_page.opacity = 0

def create_bet_page(self):
    """创建投注页面"""
    self.bet_page = BoxLayout(orientation='vertical', size_hint=(1, 0.8))
    self.bet_page.pos_hint = {'x': 0, 'y': 0}
    self.pages_container.add_widget(self.bet_page)

    # 标题
    self.bet_page.add_widget(Label(
        text='投注记录',
        font_size=dp(16),
        bold=True,
        size_hint_y=None,
        height=dp(50)
    ))

    # 记录列表
    records_layout = BoxLayout(orientation='vertical')
    self.records_scroll = ScrollView(size_hint=(1, 1))
    self.records_label = Label(
        text='暂无记录',
        font_size=dp(12),
        size_hint_y=None,
        halign='left',
        valign='top',
        text_size=dp(12)
    )
    self.records_scroll.add_widget(self.records_label)
    records_layout.add_widget(self.records_scroll)
    self.bet_page.add_widget(records_layout)

def create_settle_page(self):
    """创建结算页面"""
    self.settle_page = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(10))
    self.settle_page.pos_hint = {'x': 1, 'y': 0}
    self.settle_page.opacity = 0
    self.pages_container.add_widget(self.settle_page)

    # 标题
    self.settle_page.add_widget(Label(
        text='结算页面',
        font_size=dp(18),
        bold=True,
        size_hint_y=None,
        height=dp(50)
    ))

    # 当前状态
    status_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150))
    status_layout.add_widget(Label(
        text='当前状态',
        font_size=dp(16),
        bold=True,
        size_hint_y=None,
        height=dp(40)
    ))

    points_layout = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
    points_layout.add_widget(Label(
        text='平台积分:',
        font_size=dp(14),
        bold=True,
        size_hint_x=0.4
    ))
    self.points_label = Label(
        text='10000',
        font_size=dp(18),
        bold=True,
        color=(0, 0, 1, 1),
        size_hint_x=0.6
    )
    points_layout.add_widget(self.points_label)
    status_layout.add_widget(points_layout)

    cash_layout = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
    cash_layout.add_widget(Label(
        text='庄家现金:',
        font_size=dp(14),
        bold=True,
        size_hint_x=0.4
    ))
    self.cash_label = Label(
        text='10000',
        font_size=dp(18),
        bold=True,
        color=(0, 0.5, 0, 1),
        size_hint_x=0.6
    )
    cash_layout.add_widget(self.cash_label)
    status_layout.add_widget(cash_layout)

    self.settle_page.add_widget(status_layout)

    # 抽水统计
    fee_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150))
    fee_layout.add_widget(Label(
        text='抽水统计',
        font_size=dp(16),
        bold=True,
        size_hint_y=None,
        height=dp(40)
    ))

    platform_fee_layout = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
    platform_fee_layout.add_widget(Label(
        text='平台抽水:',
        font_size=dp(14),
        bold=True,
        size_hint_x=0.4
    ))
    self.platform_fee_label = Label(
        text='0',
        font_size=dp(18),
        bold=True,
        color=(1, 0, 0, 1),
        size_hint_x=0.6
    )
    platform_fee_layout.add_widget(self.platform_fee_label)
    fee_layout.add_widget(platform_fee_layout)

    dealer_fee_layout = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
    dealer_fee_layout.add_widget(Label(
        text='庄家抽水:',
        font_size=dp(14),
        bold=True,
        size_hint_x=0.4
    ))
    self.dealer_fee_label = Label(
        text='0',
        font_size=dp(18),
        bold=True,
        color=(0, 0.5, 0, 1),
        size_hint_x=0.6
    )
    dealer_fee_layout.add_widget(self.dealer_fee_label)
    fee_layout.add_widget(dealer_fee_layout)

    self.settle_page.add_widget(fee_layout)

    # 记录统计
    stats_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(100))
    stats_layout.add_widget(Label(
        text='记录统计',
        font_size=dp(16),
        bold=True,
        size_hint_y=None,
        height=dp(40)
    ))

    records_count_layout = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
    records_count_layout.add_widget(Label(
        text='总记录数:',
        font_size=dp(14),
        size_hint_x=0.5
    ))
    self.records_count_label = Label(
        text='0',
        font_size=dp(18),
        bold=True,
        color=(0, 0, 1, 1),
        size_hint_x=0.5
    )
    records_count_layout.add_widget(self.records_count_label)
    stats_layout.add_widget(records_count_layout)

    self.settle_page.add_widget(stats_layout)

def on_bet_button_press(self, instance):
    """点击投注按钮"""
    self.current_bet_type = instance.bet_type
    self.show_amount_popup()

def show_amount_popup(self):
    """显示金额选择弹窗"""
    content = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(20))
    content.add_widget(Label(
        text=f'{self.current_bet_type}投注金额',
        font_size=dp(16),
        bold=True,
        size_hint_y=None,
        height=dp(40)
    ))
    content.add_widget(Label(
        text=f'当前投注: {self.bet_amounts[self.current_bet_type]}',
        font_size=dp(14),
        size_hint_y=None,
        height=dp(30)
    ))

    # 金额按钮
    amounts_layout = BoxLayout(size_hint_y=None, height=dp(100), spacing=dp(10))
    amounts = [0, 100, 200, 500, 1000]

    for amount in amounts:
        btn = Button(
            text=str(amount),
            font_size=dp(14),
            bold=True,
            size_hint_x=0.2,
            background_color=(0.30, 0.69, 0.31, 1),
            color=(1, 1, 1, 1)
        )
        btn.bind(on_press=lambda instance, a=amount: self.on_amount_select(a))
        amounts_layout.add_widget(btn)

    content.add_widget(amounts_layout)

    # 关闭按钮
    close_btn = Button(
        text='关闭',
        font_size=dp(12),
        size_hint_y=None,
        height=dp(50),
        background_color=(0.5, 0.5, 0.5, 1),
        color=(1, 1, 1, 1)
    )
    close_btn.bind(on_press=lambda instance: self.amount_popup.dismiss())
    content.add_widget(close_btn)

    # 创建弹窗
    self.amount_popup = Popup(
        title=f'{self.current_bet_type}投注',
        content=content,
        size_hint=(0.9, 0.6),
        auto_dismiss=False
    )
    self.amount_popup.open()

def on_amount_select(self, amount):
    """选择金额"""
    self.current_amount = amount
    self.bet_amounts[self.current_bet_type] = amount

    # 更新显示
    self.bet_labels[self.current_bet_type].text = str(amount)
    self.total_label.text = str(sum(self.bet_amounts.values()))

    # 关闭弹窗
    self.amount_popup.dismiss()

    # 显示结果选择
    self.show_result_popup()

def show_result_popup(self):
    """显示结果选择弹窗"""
    total_bet = sum(self.bet_amounts.values())

    if total_bet == 0:
        return

    content = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(20))
    content.add_widget(Label(
        text='选择结果',
        font_size=dp(16),
        bold=True,
        size_hint_y=None,
        height=dp(40)
    ))
    content.add_widget(Label(
        text=f'总投注: {total_bet}',
        font_size=dp(14),
        size_hint_y=None,
        height=dp(30)
    ))

    # 结果按钮
    result_layout = GridLayout(cols=2, size_hint_y=None, height=dp(200), spacing=dp(10))
    result_types = ['庄', '闲', '和', '庄对', '闲对']

    for result_type in result_types:
        btn = Button(
            text=f'{result_type}赢',
            font_size=dp(12),
            bold=True,
            background_color=(0.13, 0.60, 0.95, 1),
            color=(1, 1, 1, 1)
        )
        btn.bind(on_press=lambda instance, rt=result_type: self.on_result_select(rt))
        result_layout.add_widget(btn)

    content.add_widget(result_layout)

    # 取消按钮
    cancel_btn = Button(
        text='取消',
        font_size=dp(12),
        size_hint_y=None,
        height=dp(50),
        background_color=(0.5, 0.5, 0.5, 1),
        color=(1, 1, 1, 1)
    )
    cancel_btn.bind(on_press=lambda instance: self.result_popup.dismiss())
    content.add_widget(cancel_btn)

    # 创建弹窗
    self.result_popup = Popup(
        title='选择结果',
        content=content,
        size_hint=(0.9, 0.6),
        auto_dismiss=False
    )
    self.result_popup.open()

def on_result_select(self, result_type):
    """选择结果"""
    total_bet = sum(self.bet_amounts.values())

    if self.bet_amounts[result_type] == 0:
        return

    # 赔率
    rates = {'庄': 1, '闲': 1, '和': 7, '庄对': 5, '闲对': 5}
    result_bet = self.bet_amounts[result_type]

    if result_bet > 0:
        # 玩家赢了
        player_win = result_bet * rates[result_type]
        platform_fee = total_bet * 0.05
        dealer_fee = total_bet * 0.05

        points_change = player_win - platform_fee
        cash_change = dealer_fee
        player_cash = total_bet - platform_fee - dealer_fee

        points_change_str = f"+{int(points_change)}"
        cash_change_str = f"+{int(cash_change)}"

        self.current_points += points_change
        self.current_cash += cash_change
    else:
        # 玩家输了
        points_change = -total_bet
        cash_change = total_bet
        player_cash = 0

        points_change_str = f"{int(points_change)}"
        cash_change_str = f"+{int(cash_change)}"

        self.current_points += points_change
        self.current_cash += cash_change

    # 添加记录
    from datetime import datetime
    time_str = datetime.now().strftime("%H:%M:%S")

    record = {
        '序号': len(self.records) + 1,
        '庄': self.bet_amounts['庄'],
        '闲': self.bet_amounts['闲'],
        '和': self.bet_amounts['和'],
        '庄对': self.bet_amounts['庄对'],
        '闲对': self.bet_amounts['闲对'],
        '总额': total_bet,
        '结果': result_type,
        '时间': time_str
    }

    self.records.append(record)

    # 更新记录显示
    self.update_records_display()

    # 更新结算页面
    self.update_settle_page()

    # 重置投注
    self.reset_bet()

    # 关闭弹窗
    self.result_popup.dismiss()

def reset_bet(self):
    """重置投注"""
    self.bet_amounts = {'庄': 0, '闲': 0, '和': 0, '庄对': 0, '闲对': 0}
    self.current_bet_type = None
    self.current_amount = None

    # 重置显示
    for bet_type in ['庄', '闲', '和', '庄对', '闲对']:
        self.bet_labels[bet_type].text = '0'

    self.total_label.text = '0'

def update_records_display(self):
    """更新记录显示"""
    if not self.records:
        self.records_label.text = '暂无记录'
        return

    records_text = '序号\t庄\t闲\t和\t庄对\t闲对\t总额\t结果\t时间\n'
    records_text += '-' * 80 + '\n'

    for record in self.records:
        line = f"{record['序号']}\t{record['庄']}\t{record['闲']}\t{record['和']}\t" \
               f"{record['庄对']}\t{record['闲对']}\t{record['总额']}\t{record['结果']}\t{record['时间']}\n"
        records_text += line

    self.records_label.text = records_text

def update_settle_page(self):
    """更新结算页面"""
    self.points_label.text = str(int(self.current_points))
    self.cash_label.text = str(int(self.current_cash))

    # 计算抽水
    total_platform_fee = 0
    total_dealer_fee = 0

    for record in self.records:
        if record['结果'] != '':
            total_platform_fee += record['总额'] * 0.05
            total_dealer_fee += record['总额'] * 0.05

    self.platform_fee_label.text = str(int(total_platform_fee))
    self.dealer_fee_label.text = str(int(total_dealer_fee))

    # 更新记录数
    self.records_count_label.text = str(len(self.records))

def show_bet_page(self, instance):
    """显示投注页面"""
    self.bet_page.pos_hint = {'x': 0, 'y': 0}
    self.bet_page.opacity = 1
    self.settle_page.pos_hint = {'x': 1, 'y': 0}
    self.settle_page.opacity = 0

def show_settle_page(self, instance):
    """显示结算页面"""
    self.bet_page.pos_hint = {'x': 1, 'y': 0}
    self.bet_page.opacity = 0
    self.settle_page.pos_hint = {'x': 0, 'y': 0}
    self.settle_page.opacity = 1

def clear_records(self, instance):
    """清空记录"""
    self.records = []
    self.current_points = self.initial_points
    self.current_cash = self.initial_cash
    self.reset_bet()
    self.update_records_display()
    self.update_settle_page()
class GameRecordApp(App):
"""主应用类"""
def build(self):
return MainScreen()

if name == 'main':
GameRecordApp().run()