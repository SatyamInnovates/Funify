from kivy.clock import Clock
from kivy.lang import Builder
from kivy.properties import StringProperty, BooleanProperty
from kivy.uix.screenmanager import Screen, ScreenManager, SlideTransition
from kivy.core.window import Window
from kivymd.app import MDApp
from kivymd.uix.spinner import MDSpinner
from threading import Thread
import json
import random
import requests
from kivy.config import Config
from PIL import Image, ImageEnhance, ImageFilter
import pytesseract
from spellchecker import SpellChecker
import requests
import json

Config.set('graphics', 'width', '360')
Config.set('graphics', 'height', '640')
Config.write()

class QuestionIterator:
    def __init__(self, questions):
        self.questions = questions
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.questions):
            q = self.questions[self.index]
            self.index += 1
            return q
        else:
            raise StopIteration

KV = ''' 
ScreenManager:
    PremainScreen:
    MainScreen:
    LoginScreen:
    QuestionScreen:

<PremainScreen>:
    name: 'premain'
    MDFloatLayout:
        Image:
            source: "main_background.png"
            allow_stretch: True
            keep_ratio: False
            size_hint: 1, 1
            pos_hint: {"center_x": 0.5, "center_y":0.5}

        Image:
            source: "MAIN_LOGO.png"
            size_hint: 0.4, 0.4
            pos_hint: {"center_x": 0.5, "center_y": 0.78}
            allow_stretch: True

        MDLabel:
            text: "Funify"
            pos_hint: {"center_x": 0.5, "center_y": 0.44}
            font_size: "50sp"
            halign: 'center'
            theme_text_color: "Custom"
            text_color: 0.8, 0.9, 1, 1
            bold : True

        MDLabel:
            text: "Welcome To"
            pos_hint: {"center_x": 0.5, "center_y": 0.54}
            font_size: "50sp"
            halign: 'center'
            theme_text_color: "Custom"
            text_color: 0.8, 0.9, 1, 1
            bold : True

        MDCard:
            size_hint: None, None
            size: "160dp", "50dp"
            pos_hint: {"center_x": 0.5, "center_y": 0.3}
            md_bg_color: 0.2, 0.3, 0.7, 1
            radius: [25, 25, 25, 25]
            ripple_behavior: True
            on_release: app.go_to_login()
            elevation: 4

            AnchorLayout:
                MDBoxLayout:
                    orientation: "horizontal"
                    size_hint: None, None
                    height: "50dp"
                    width: self.minimum_width
                    padding: "10dp"
                    spacing: "8dp"

                    MDLabel:
                        text: "Let's go"
                        size_hint_x: None
                        width: self.texture_size[0]
                        text_size: None, None
                        theme_text_color: "Custom"
                        text_color: 1, 1, 1, 1

                    Image:
                        source: "1f680.png"
                        size_hint: None, None
                        size: "24dp", "24dp"


<LoginScreen>:
    name: 'login'
    MDFloatLayout:
        Image:
            source: "main_background.png"
            allow_stretch: True
            keep_ratio: False
            size_hint: 1, 1
            pos_hint: {"center_x": 0.5, "center_y":0.5}

        MDLabel:
            text: "Sign In"
            pos_hint: {"center_x": 0.5, "center_y": 0.85}
            halign: "center"
            font_size :  "50sp"
            bold : True
            theme_text_color : "Custom"
            text_color : 0.8, 0.9, 1, 1

        MDTextField:
            id: email_field
            hint_text: "Enter email id"
            helper_text: "Email must be valid"
            helper_text_mode: "on_focus"
            size_hint_x: 0.5
            fill_color: 0, 0, 1, 0.2
            mode: "rectangle"
            pos_hint: {"center_x": 0.5, "center_y": 0.7}
            text_color_normal : 0,0,0,1
            text_color_focus : 0,0,0,1
            helper_text_color_normal : 0,0,0,1
            helper_text_color_focus : 0,0,0,1

        MDTextField:
            id: username_field
            hint_text : "Enter username"
            helper_text:"Username must be unique"
            helper_text_mode:"on_focus"
            size_hint_x: 0.5
            mode:"rectangle"
            pos_hint:{"center_x":0.5,"center_y":0.55}
            text_color_normal : 0,0,0,1
            text_color_focus : 0,0,0,1
            helper_text_color_normal : 0,0,0,1
            helper_text_color_focus : 0,0,0,1

        MDTextField:
            id: password_field
            hint_text: "Enter password"
            helper_text: "Must contain 8 characters"
            helper_text_mode: "on_focus"
            mode: "rectangle"
            size_hint_x: 0.5
            pos_hint: {"center_x": 0.5, "center_y": 0.4}
            password: True
            on_text_validate:
                app.save_user_data()
                app.root.current = 'main'
            text_color_normal : 0,0,0,1
            text_color_focus : 0,0,0,1
            helper_text_color_normal : 0,0,0,1
            helper_text_color_focus : 0,0,0,1

        MDLabel:
            id: error_label
            text: ""
            pos_hint: {"center_x": 0.8, "center_y": 0.1}

        MDIconButton:
            id: eye_button
            icon: "eye-off"
            pos_hint: {"center_x": 0.7, "center_y": 0.39}
            on_release: app.toggle_password_visibility()

        MDRaisedButton:
            text: "Sign Up"
            pos_hint: {"center_x": 0.5, "center_y": 0.25}
            md_bg_color: 0, 0, 0, 1
            text_color: 1, 1, 1, 1
            on_release: app.validate_and_login()


<MainScreen>:
    name: 'main'
    Image:
        id : bg_image
        source : "main_background.png"
        allow_stretch : True
        size_hint: 1,1
        pos_hint : {"center_x":0.5,"center_y":0.5}
        keep_ratio: False

    MDNavigationLayout:
        ScreenManager:
            Screen:
                name: 'main_screen'
                MDBoxLayout:
                    orientation : 'vertical'

                    Button:
                        size_hint: None, None
                        size: "48dp", "48dp"
                        background_color: 0, 0, 0, 0
                        on_release: nav_drawer.set_state("open")

                        Image:
                            source: "MENU_LOGO.png"
                            allow_stretch: True
                            keep_ratio: True
                            size: self.parent.size
                            pos: self.parent.pos

                    MDLabel:
                        text: ""
                        font_style: "H4"
                        pos_hint: {"center_x": 0.5, "center_y": 0.7}
                        halign: 'center'

                    MDBoxLayout:
                        size_hint: 0.95, None
                        height: dp(50)
                        pos_hint: {"center_x": 0.5, "y": 0.1}
                        spacing: dp(10)
                        padding: dp(10)
                        canvas.before:
                            Color:
                                rgba: 0.2, 0.2, 0.2, 1
                            RoundedRectangle:
                                pos: self.pos
                                size: self.size
                                radius: [20]

                        TextInput:
                            id: user_input
                            hint_text: "Search for topic..."
                            foreground_color: 1, 1, 1, 1
                            hint_text_color: 0.7, 0.7, 0.7, 1
                            background_normal: ''
                            background_active: ''
                            background_color: 0, 0, 0, 0
                            font_size: "16sp"
                            size_hint_x: 0.8
                            multiline: False
                            padding: [10, (self.height - self.line_height) / 2]
                            on_text_validate: app.perform_search()

                        MDRaisedButton:
                            text: "Go"
                            md_bg_color: 1, 1, 1, 1
                            text_color: 0.2, 0.2, 0.2, 1
                            size_hint_x: 0.2
                            pos_hint: {"center_x": 0.9, "center_y": 0.5}
                            on_release: app.perform_search()

                RelativeLayout:
                    MDRaisedButton:
                        text: "Generate Question"
                        md_bg_color: 0.2, 0.2, 0.2, 1
                        text_color: 1, 1, 1, 1
                        size_hint: 0.4, None
                        height: dp(45)
                        pos_hint: {"center_x": 0.5, "center_y": 0.13}
                        on_release:
                            app.generate_questions()
                            app.root.current = 'question'
                    
                    MDSpinner:
                        id: loading_spinner
                        size_hint: None, None
                        size: dp(30), dp(30)
                        pos_hint: {"center_x": 0.5, "center_y": 0.5}
                        active: False
                        color: 1, 1, 1, 1

                    MDLabel:
                        id : welcome_label
                        text: root.welcome_message
                        font_size: "40sp"
                        pos_hint: {"center_x": 0.5, "center_y": 0.7}
                        halign: 'center'
                        theme_text_color: "Primary"
                        opacity : 1

                    ScrollView:
                        size_hint: 0.8, 0.7
                        pos_hint: {"center_x": 0.5, "center_y": 0.5}
                        id: scroll_view

                        MDLabel:
                            id: ai_answer_label
                            text: root.ai_answer_text
                            halign: 'left'
                            theme_text_color: 'Primary'
                            size_hint_y: None
                            height: self.texture_size[1]
                            font_size: '20sp'
                            text_color: 1, 1, 1, 1
                            text_size: self.width, None
                            opacity: 1 if root.question_asked else 0

                    MDSpinner:
                        id: spinner
                        size_hint: None, None
                        size: dp(30), dp(30)
                        pos_hint: {"center_x": 0.75, "center_y": 0.13}
                        active: False
                        color: 1, 1, 1, 1

        MDNavigationDrawer:
            id: nav_drawer
            BoxLayout:
                orientation: 'vertical'
                spacing: dp(8)
                padding: dp(8)

                BoxLayout:
                    orientation: 'horizontal'
                    size_hint_y: None
                    height: dp(150)
                    spacing: dp(10)
                    padding: dp(10)


                ScrollView:
                    MDList:
                        OneLineListItem:
                            text: "Main Screen"
                            on_release:
                                nav_drawer.set_state("close")
                                app.root.current = 'main'

                        OneLineListItem:
                            text: "Back to Premain"
                            on_release:
                                nav_drawer.set_state("close")
                                app.root.current = 'premain'

                        OneLineListItem:
                            text: "Logout"
                            on_release:
                                nav_drawer.set_state("close")
                                app.root.current = 'login'
                        
                        # OneLineIconListItem:
                        #     text: "Toggle Light/Dark"
                        #     on_press:
                        #         app.toggle_theme()
                        #         nav_drawer.set_state("close")
                        #     IconLeftWidget:
                        #         icon: "theme-light-dark"
<QuestionScreen>:
    name: 'question'
    BoxLayout:
        orientation: "vertical"
        padding: dp(20)
        spacing: dp(20)

        BoxLayout:
            size_hint_y: None
            height: dp(50)
            padding: dp(10)
            MDIconButton:
                icon: "arrow-left"
                on_release: app.root.current = 'main'

        MDLabel:
            id: question_label
            text: "Your question will show here"
            halign: "center"
            theme_text_color: "Primary"
            font_style: "H6"
            size_hint_y: None
            height: self.texture_size[1] + dp(20)

        GridLayout:
            cols: 1
            spacing: dp(10)
            size_hint_y: None
            height: self.minimum_height

            MDRaisedButton:
                id: option1
                md_bg_color: 0.2, 0.2, 0.2, 1
                text_color: 1, 1, 1, 1
                text: "Option 1"
                on_release: app.check_answer(self.text)

            MDRaisedButton:
                id: option2
                text: "Option 2"
                md_bg_color: 0.2, 0.2, 0.2, 1
                text_color: 1, 1, 1, 1
                on_release: app.check_answer(self.text)

            MDRaisedButton:
                id: option3
                text: "Option 3"
                md_bg_color: 0.2, 0.2, 0.2, 1
                text_color: 1, 1, 1, 1
                on_release: app.check_answer(self.text)

            MDRaisedButton:
                id: option4
                text: "Option 4"
                md_bg_color: 0.2, 0.2, 0.2, 1
                text_color: 1, 1, 1, 1
                on_release: app.check_answer(self.text)

        MDLabel:
            id: result
            text: ""
            halign: "center"
            theme_text_color: "Primary"
            font_style: "H6"
            size_hint_y: None
            height: self.texture_size[1]
        FloatLayout:
            MDRaisedButton:
                id : next_mcq
                text : "next"
                on_release:
                    app.next_question()
                pos_hint : {"center_x":0.5 , "center_y":0.8}

 '''


class PremainScreen(Screen):
    pass

class LoginScreen(Screen):
    pass

class MainScreen(Screen):
    welcome_message = StringProperty("")
    ai_answer_text = StringProperty("")
    question_asked = BooleanProperty(False)

    def on_pre_enter(self):
        if not self.question_asked:
            options = [
                "How can I help you?",
                "Let's learn something new!",
                "Ready when you are!",
                "Ask me anything!",
                "What's on your mind today?",
            ]
            self.welcome_message = random.choice(options)

    def update_ai_answer(self, new_text):
        if self.ai_answer_text:
            self.ai_answer_text += "\n" + new_text
        else:
            self.ai_answer_text = new_text
        self.question_asked = True
        label = self.ids.ai_answer_label
        label.height = label.texture_size[1]

    def clear_chat(self):
        self.ai_answer_text = ""
        self.question_asked = False


class QuestionScreen(Screen):
    pass


class project3funifyApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.q_iterator = None

    def build(self):
        self.theme_cls.primary_palette = "Purple"
        self.theme_cls.primary_hue = "500"
        self.theme_cls.theme_style = "Dark"


        self.screen = Builder.load_string(KV)

        return self.screen

    def on_generate_click(self):
        screen = self.root.get_screen('question')
        screen.ids.loading_spinner.active = True  
        Thread(target=self.generate_questions).start() 

    def generate_questions(self):
        screen = self.root.get_screen('main')
        screen.ids.loading_spinner.active = True
        try:
        
            pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

        
            with open("api_details2.txt", "r") as file:
                api1_details = json.load(file)
        
            img = Image.open("sample.png")
            img = img.resize((512, 512))
            img = img.convert("L")
            img = ImageEnhance.Contrast(img).enhance(2.0)
            img = img.filter(ImageFilter.SHARPEN)

            text = pytesseract.image_to_string(img)
 
            Spell = SpellChecker()
            words = text.strip().replace("\n", " ").split()
            corrected_word = [Spell.correction(word) if word.isalpha() else word for word in words]
            corrected_text = " ".join(corrected_word)

            prompt = f"""
            You are an expert teacher. From the following text, create exactly 4 multiple-choice questions.
            Each question should have:
            - Question: ...
            - A) ...
            - B) ...
            - C) ...
            - D) ...
            - Answer: (write correct option letter only)
            Text:
                {corrected_text}
        """

            url = "https://openrouter.ai/api/v1/chat/completions"
            headers = {
            "Authorization": f"Bearer {api1_details['api_key']}",
            "Content-Type": "application/json"
            }
            data = {
            "model": "openai/gpt-3.5-turbo",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
            }
            response = requests.post(url, headers=headers, json=data)

            result = response.json()
            mcqs_text = result["choices"][0]["message"]["content"]

            raw_mcqs = mcqs_text.strip().split("\n\n")
            self.questions_list = []

            for mcq in raw_mcqs:
                lines = mcq.strip().split("\n")
                if len(lines) >= 6:
                    question = lines[0].replace("Question: ", "").strip()
                    options = [line.split(") ", 1)[1] for line in lines[1:5]]
                    answer_letter = lines[5].replace("Answer: ", "").strip().upper()
                    answer_index = ord(answer_letter) - ord("A")
                    correct_answer = options[answer_index] if 0 <= answer_index < len(options) else ""

                    self.questions_list.append({
                    "text": question,
                    "options": options,
                    "answer": correct_answer
                    })

            self.q_iterator = iter(QuestionIterator(self.questions_list))
            self.next_question() 

        except Exception as e:
            self.root.get_screen('question').ids.question_label.text = f"error : {str(e)}"

        finally:
            screen.ids.loading_spinner.active = False

    def display_question(self, q):
        screen = self.root.get_screen('question')
        screen.ids.question_label.text = q["text"]
        screen.ids.option1.text = q["options"][0]
        screen.ids.option2.text = q["options"][1]
        screen.ids.option3.text = q["options"][2]
        screen.ids.option4.text = q["options"][3]
        screen.ids.result.text = ""

    def next_question(self):
        try:
            q = next(self.q_iterator)  
            self.display_question(q)
            self.current_question = q
        except StopIteration:
            screen = self.root.get_screen('question')
            screen.ids.question_label.text = "✅ All questions completed!"
            for i in range(1, 5):
                screen.ids[f"option{i}"].text = ""
            screen.ids.result.text = ""

    def check_answer(self, selected_option):
        correct = self.current_question.get("answer", "")
        result_label = self.root.get_screen("question").ids.result

        if selected_option == correct:
            result_label.text = "✅ Correct!"
        else:
            result_label.text = f"❌ Incorrect! Correct: {correct}"
    
    def perform_search(self):
        main_screen = self.root.get_screen("main")

        main_screen.ids.spinner.active = True
        
        main_screen.ids.ai_answer_label.opacity = 1
        
        main_screen.ids.welcome_label.opacity = 0

        Thread(target=self.query_ai).start()

    def query_ai(self):
        try:
            api1_details = {}
            with open("api_details2.txt", "r") as file:
                api1_details = json.load(file)
        except Exception as e:
            print("Error loading API details:", e)

        user_input = self.root.get_screen("main").ids.user_input.text.strip()

        try:
            headers = {
                "Authorization": f"Bearer {api1_details['api_key']}",
                "Content-Type": "application/json",
            }

            data = {
                "model": "openai/gpt-3.5-turbo",  # OpenRouter specific
                "messages": [{"role": "user", "content": user_input}],
            }

            response = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers=headers,
                json=data,
                timeout=10,
            )

            res_json = response.json()

            if "error" in res_json:
                error_msg = res_json["error"].get("message", "Unknown error occurred")
                Clock.schedule_once(
                    lambda dt: self.start_typing_effect("❌ API Error: " + error_msg), 0
                )
            else:
                answer = res_json["choices"][0]["message"]["content"]
                Clock.schedule_once(lambda dt: self.start_typing_effect(answer), 0)

        except Exception as e:
            Clock.schedule_once(
                lambda dt, err=str(e): self.start_typing_effect("⚠️ Error: " + err), 0
            )

        Clock.schedule_once(
            lambda dt: self.root.get_screen("main").ids.spinner.__setattr__("active", False),
            0,
        )

    def start_typing_effect(self, full_text):
        main_screen = self.root.get_screen("main")
        main_screen.ids.ai_answer_label.opacity = 1
        main_screen.ids.welcome_label.opacity = 0

        self.previous_text = main_screen.ids.ai_answer_label.text
        self.words = full_text.split()
        self.word_index = 0
        Clock.schedule_interval(self.show_next_word, 0.1)

    def show_next_word(self, dt):
        label = self.root.get_screen("main").ids.ai_answer_label
        if self.word_index < len(self.words):
            if self.word_index == 0:
                label.text = self.previous_text + "\n" "\n""-----------------------------"  "\n" 
        
            label.text +=   self.words[self.word_index] + "  "

            self.word_index += 1
        else:
            return False




    def on_start(self):
        self.load_user_data()
        self.generate_questions()

    def toggle_password_visibility(self):
        screen = self.root.get_screen("login")
        field = screen.ids.password_field
        eye = screen.ids.eye_button
        if field.password:
            field.password = False
            eye.icon = "eye"
        else:
            field.password = True
            eye.icon = "eye-off"

    def save_user_data(self):
        email = self.root.get_screen("login").ids.email_field.text
        password = self.root.get_screen("login").ids.password_field.text
        username = self.root.get_screen("login").ids.username_field.text

        user_data = {
            "email": email,
            "password": password,
            "username": username,
        }

        with open("login_details.txt", "w") as login_file:
            json.dump(user_data, login_file)

    def load_user_data(self):
        try:
            with open("login_details.txt", "r") as loading_file:
                user_data = json.load(loading_file)
                username = user_data["username"]
                email = user_data["email"]
                password = user_data["password"]

                self.root.get_screen("login").ids.username_field.text = username
                self.root.get_screen("login").ids.email_field.text = email
                self.root.get_screen("login").ids.password_field.text = password
        except FileNotFoundError:
            print("file not found")

    def validate_signup(self):
        email = self.root.get_screen("login").ids.email_field.text

        username = self.root.get_screen("login").ids.username_field.text

        password = self.root.get_screen("login").ids.password_field.text

        error = self.root.get_screen("login").ids.error_label

        if not email or not username or not password:
            error.text = "Fill all the fields"
            return False
        if len(password) < 8:
            error.text = "Password must be at least 8 characters"
            return False
        return True

    def validate_and_login(self):
        if self.validate_signup():
            self.save_user_data()
            self.go_to_main()

    def go_to_login(self):
        self.root.transition = SlideTransition(duration=0.8, direction="left")
        self.root.current = "login"

    def go_to_main(self):
        self.root.transition = SlideTransition(duration=0.8, direction="left")
        self.root.current = "main"

    def get_drawer_height(self):
        return Window.height * 0.01

    def update_drawer_height(self, *args):
        if hasattr(self, "root") and self.root:
            self.root.ids.nav_drawer.height = self.get_drawer_height()


if __name__ == "__main__":
    project3funifyApp().run()
