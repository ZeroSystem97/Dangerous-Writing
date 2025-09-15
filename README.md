# Dangerous Writing

A minimal Tkinter text editor that encourages continuous writing by clearing the editor after inactivity.

## Features
- Inactivity timer: clears text after 10 seconds without input
- Visible, thicker blinking caret
- New, Open, Save, Exit menu actions
- Scrollbar support

## Requirements
- Python 3.8+
- Tkinter (bundled with most Python installations)

## Run
```bash
python3 main.py
```

## Configure
Adjust the inactivity timeout in `main.py`:
```python
INACTIVITY_TIMEOUT_MS = 10000  # milliseconds
```

## Notes
- On macOS, ensure your Python build includes Tk support if you encounter Tk-related errors.

## License
MIT
