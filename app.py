import flet as ft
from ui import UI
import smtplib
from email.message import EmailMessage

class ProfileApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = 'Анкеты'
        self.page.theme_mode = ft.ThemeMode.LIGHT
        
        self.ui = UI()
        self.page.overlay.append(self.ui.file_picker)
        
        self.build_event()
        self.page.add(ft.Column(self.ui.build(), scroll=ft.ScrollMode.AUTO))

    def build_event(self):
        self.ui.button.on_click = self.create_profile
        self.ui.age.on_change = self.update_age
        self.ui.theme_btn.on_click = self.change_theme
        self.ui.upload_btn.on_click = lambda _: self.ui.file_picker.pick_files()
        self.ui.file_picker.on_result = self.on_file_result

    def change_theme(self, e):
        if self.page.theme_mode == ft.ThemeMode.LIGHT:
            self.page.theme_mode = ft.ThemeMode.DARK
            self.ui.theme_btn.icon = ft.icons.DARK_MODE
        else:
            self.page.theme_mode = ft.ThemeMode.LIGHT
            self.ui.theme_btn.icon = ft.icons.LIGHT_MODE
        self.page.update()

    def on_file_result(self, e: ft.FilePickerResultEvent):
        if e.files:
            self.ui.selected_file.value = e.files[0].name
            self.page.update()

    def send_email(self, content):
    
        msg = EmailMessage()
        msg.set_content(content)
        msg['Subject'] = 'Новая анкета пользователя'
        msg['From'] = "mumuziev_al@iuca.kg"
        msg['To'] = "mumuziev_al@iuca.kg"

        try:
            
            with smtplib.SMTP_SSL('mumuziev_al@iuca.kg', 465) as smtp:
                smtp.login("mumuziev_al@iuca.kg", "мой код")
                smtp.send_message(msg)
            return True
        except Exception as ex:
            print(f"Ошибка почты: {ex}")
            return False

    def create_profile(self, e):
        
        error = False
        if not self.ui.name.value:
            self.ui.name.error_text = "Введите имя!"
            error = True
        else:
            self.ui.name.error_text = None

        if not self.ui.city.value:
            self.ui.city.error_text = "Выберите город!"
            error = True
        else:
            self.ui.city.error_text = None

        if error:
            self.page.update()
            return
        
        
        skills = []
        if self.ui.skill1.value: skills.append("Python")
        if self.ui.skill2.value: skills.append("Django")
        if self.ui.skill3.value: skills.append("Flet")
        
        res_text = (
            f'Имя: {self.ui.name.value}\n'
            f'Город: {self.ui.city.value}\n'
            f'Возраст: {int(self.ui.age.value)}\n'
            f'Навыки: {", ".join(skills)}\n'
            f'Уровень: {self.ui.level.value}\n'
            f'Фото: {self.ui.selected_file.value}'
        )

        
        if self.send_email(res_text):
            self.ui.result.value = "Анкета отправлена на почту!"
            self.ui.result.color = ft.colors.GREEN
        else:
            self.ui.result.value = "Ошибка при отправке письма."
            self.ui.result.color = ft.colors.RED

        self.page.update()

    def update_age(self, e):
        self.ui.age_text.value = f'Возраст: {int(self.ui.age.value)}'
        self.page.update()