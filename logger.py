import keyboard


buffer = []
# Funkcija, ki se sproži ob pritisku tipke
def on_key_press(event):
   
    print(event.name)
    buffer.append(event.name)
    if len(buffer)>=10:
        print(buffer)
        buffer.clear()

   

# Registriramo funkcijo, ki "posluša" tipke
keyboard.on_press(on_key_press)

# Program teče dokler ne pritisnemo ESC
keyboard.wait('esc')