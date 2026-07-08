import tkinter as tk
from PIL import ImageGrab
import os
import json
import subprocess
from pynput import keyboard
class PaintApp:
    def __init__(self, root,settingsWindow):
        self.config = {}
        self.loadConfig()
        self.root = root
        self.settingsWindow = settingsWindow
        self.listener = keyboard.Listener(
            
        )
        self.editingConfig = False
        path = tk.Label(self.settingsWindow,text=app.PATH)
        path.pack()
        reset = tk.Label(self.settingsWindow,text=app.resetShortcut)
        reset.pack()
        save = tk.Label(self.settingsWindow,text=app.saveShortcut)
        save.pack()
        changeMode = tk.Label(self.settingsWindow,text=app.changeModeShortcut)
        changeMode.pack()
        openFolder = tk.Label(self.settingsWindow,text=app.openFolderShortcut)
        openFolder.pack()
        setTransparencyWidget = tk.Label(self.settingsWindow,text=app.setTransparencyShortcut)
        setTransparencyWidget.pack()
        openself.settingsWindowWidget = tk.Label(self.settingsWindow,text=app.openSettingsShortcut)
        openSettingsWidget.pack()
        exitWidget = tk.Button(self.settingsWindow,text=app.exitShortcut,command = lambda : )
        exitWidget.pack()
        self.root.title("Drawing App")
        self.root.geometry("1920x1080")
        self.settingsWindow.title("Settings")
        self.settingsWindow.geometry('540x540')
        self.root.attributes('-fullscreen',True)
        self.last_x = None
        self.last_y = None
        self.canvas = tk.Canvas(self.root, width=1920, height=1080, bg="black",highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.PATH = config['savePath']
        self.resetShortcut = config['resetShortcut']
        self.saveShortcut = config['saveShortcut']
        self.changeModeShortcut = config['changeModeShortcut']
        self.openFolderShortcut = config['openFolderShortcut']
        self.setTransparencyShortcut = config['setTransparencyShortcut']
        self.exitShortcut = config['exitApp']
        self.openSettingsShortcut = config['openSettingsShortcut']
        self.root.bind(f'<{self.resetShortcut}>',self.reset)
        self.root.bind(f'<{self.saveShortcut}>',self.save)
        self.root.bind(f'<{self.changeModeShortcut}>',self.setMode)
        self.root.bind(f'<{self.openFolderShortcut}>',self.openFolder)
        self.root.bind(f'<{self.setTransparencyShortcut}>',self.setTransparency)
        self.root.bind(f'<{self.openSettingsShortcut}>',self.openSettings)
        self.root.bind(f'<{self.exitShortcut}>',self.exit)
        self.imageCount = 1
        self.mode = 'WRITE'
        self.transparency = False
        self.setImageCount()
    def configureSettings(self,)
    def openSettings(self):
        self.settingsWindow.mainloop()
    def setTransparency(self,event):
        if self.transparency == False:
            self.root.attributes('-alpha',0.5)
        else:
            self.root.attributes("-alpha",1.0)
        self.transparency = not self.transparency
    def openFolder(self,event):
        subprocess.Popen(r"explorer " + f'{self.PATH}')
    def setMode(self,event):
        if self.mode == 'WRITE':
            self.mode = 'ERASE'
        else:
            self.mode = 'WRITE'
    def setImageCount(self):
        for x in os.listdir(self.PATH):
            if x[:5] == 'image':
                self.imageCount += 1
    def loadConfig(self):
        with open("config.json",'r') as f:
            return json.loads(f.read())
    def reset(self,event):
        self.canvas.delete("all")
    def exit(self,event):
        self.root.destroy()
    def save(self,event):
        image = ImageGrab.grab(bbox=(0,0,1920,1080))
        image.save(self.PATH + '/' + f'image{self.imageCount}.png')
        self.imageCount += 1
    def start_draw(self, event):
        self.last_x = event.x
        self.last_y = event.y
    def draw(self, event):
        if self.last_x and self.last_y:
            self.canvas.create_line(
                self.last_x, self.last_y, event.x, event.y, 
                width=3 if self.mode == 'WRITE' else 40, fill='white' if self.mode == 'WRITE' else 'black', capstyle=tk.ROUND, smooth=True
            )
        self.last_x = event.x
        self.last_y = event.y

if __name__ == "__main__":
    root = tk.Tk()
    settings = tk.Tk()
    app = PaintApp(root,settings)

    root.mainloop()
#python -m PyInstaller --onefile --noconsole a.py