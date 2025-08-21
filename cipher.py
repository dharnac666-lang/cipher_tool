from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner

# --------- Cipher Functions ---------
def caesar_cipher(text, key, decrypt=False):
    result = ""
    offset = -int(key) if decrypt else int(key)
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + offset) % 26
            result += chr(base + shifted)
        else:
            result += char
    return result

def vigenere_cipher(text, key, decrypt=False):
    result = ""
    key = key.lower()
    key_index = 0
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            k = ord(key[key_index % len(key)]) - ord('a')
            if decrypt:
                k = -k
            shifted = (ord(char) - base + k) % 26
            result += chr(base + shifted)
            key_index += 1
        else:
            result += char
    return result

# --------- GUI Layout ---------
class CipherApp(App):
    def build(self):
        self.layout = BoxLayout(orientation="vertical", padding=10, spacing=10)

        # Cipher selection
        self.cipher_type = Spinner(text="Caesar", values=["Caesar", "Vigenere"])
        self.layout.add_widget(self.cipher_type)

        # Input field
        self.input_text = TextInput(hint_text="Enter text here", multiline=True)
        self.layout.add_widget(self.input_text)

        # Key field
        self.key_input = TextInput(hint_text="Enter key", multiline=False)
        self.layout.add_widget(self.key_input)

        # Buttons
        self.encrypt_button = Button(text="Encrypt", on_press=self.encrypt_text)
        self.decrypt_button = Button(text="Decrypt", on_press=self.decrypt_text)
        self.layout.add_widget(self.encrypt_button)
        self.layout.add_widget(self.decrypt_button)

        # Output label
        self.output_label = Label(text="Result will appear here", halign="center")
        self.layout.add_widget(self.output_label)

        return self.layout

    def encrypt_text(self, instance):
        text = self.input_text.text
        key = self.key_input.text
        if self.cipher_type.text == "Caesar":
            result = caesar_cipher(text, key, decrypt=False)
        else:
            result = vigenere_cipher(text, key, decrypt=False)
        self.output_label.text = "Encrypted: " + result

    def decrypt_text(self, instance):
        text = self.input_text.text
        key = self.key_input.text
        if self.cipher_type.text == "Caesar":
            result = caesar_cipher(text, key, decrypt=True)
        else:
            result = vigenere_cipher(text, key, decrypt=True)
        self.output_label.text = "Decrypted: " + result


if __name__ == "__main__":
    CipherApp().run()