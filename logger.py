# logger.py

ui_callback = None

def set_callback(cb):
    global ui_callback
    ui_callback = cb

def log(message):
    if ui_callback:
        ui_callback(message)
    else:
        print(message)