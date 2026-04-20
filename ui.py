import flet as ft

class UI:
    def __init__(self):
        self.title = ft.Text('Создание пользователей', size=25, weight="bold")
        self.name = ft.TextField(label='Имя', width=300)

        self.city = ft.Dropdown(
            label='Город',
            width=300,
            options=[
                ft.dropdown.Option('Бишкек'),
                ft.dropdown.Option('Ош'),
                ft.dropdown.Option('Токмок'),
            ],
        )
        self.age_text = ft.Text('Возраст: 10')
        self.age = ft.Slider(min=10, max=60, divisions=50, value=10, label="{value}")
        
        self.skill1 = ft.Checkbox(label='Python')
        self.skill2 = ft.Checkbox(label='Django')
        self.skill3 = ft.Checkbox(label='Flet')

        self.level = ft.RadioGroup(
            content=ft.Column([
                ft.Radio(value='Jun', label='Junior'),
                ft.Radio(value='Mid', label='Middle'),
                ft.Radio(value='Sen', label='Senior'),
            ])
        )
        
        self.active = ft.Switch(label='Готов к работе')
        self.button = ft.ElevatedButton('Отправить резюме', icon=ft.icons.SEND)
        

        self.theme_btn = ft.IconButton(ft.icons.LIGHT_MODE, tooltip="Сменить тему")
        self.file_picker = ft.FilePicker()
        self.upload_btn = ft.ElevatedButton("Выбрать фото", icon=ft.icons.UPLOAD_FILE)
        self.selected_file = ft.Text() 
    
        self.result = ft.Text()
    
    def build(self):
        return [
            ft.Row([self.title, self.theme_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            self.name,
            self.city,
            self.age_text,
            self.age,
            ft.Text('Навыки:', weight="bold"),
            self.skill1, self.skill2, self.skill3,
            ft.Text('Уровень:', weight="bold"),
            self.level,
            self.active,
            ft.Row([self.upload_btn, self.selected_file]),
            self.button,
            self.result,
            self.file_picker 
        ]

