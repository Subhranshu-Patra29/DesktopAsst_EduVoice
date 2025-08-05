import tkinter as tk
from PIL import Image, ImageTk, ImageSequence
import threading

class AnimatedCharacter:
    def __init__(self, root, gif_path):
        self.root = root
        self.label = tk.Label(root)
        self.label.pack(side="bottom")

        # Open the GIF and extract frames and durations
        self.gif = Image.open(gif_path)
        self.frames = [ImageTk.PhotoImage(img) for img in ImageSequence.Iterator(self.gif)]
        self.durations = [frame.info['duration'] for frame in ImageSequence.Iterator(self.gif)]  # Duration of each frame
        self.frame_count = len(self.frames)
        self.current_frame = 0

        # Update animation frame
        self.update_animation()

    def update_animation(self):
        # Set the next frame to be displayed
        self.label.config(image=self.frames[self.current_frame])

        # Get the duration of the current frame
        frame_duration = self.durations[self.current_frame]

        # Update the current frame index
        self.current_frame = (self.current_frame + 1) % self.frame_count

        # Schedule the next frame update using the original frame duration
        self.root.after(frame_duration, self.update_animation)

def start_animated_character(gif_path):
    # Create a separate thread to keep the GUI running alongside the main program
    def run_animation():
        root = tk.Tk()
        root.geometry("200x200")
        root.attributes("-topmost", True)
        root.attributes("-transparentcolor","black")
        root.overrideredirect(True)

        # Adjust the window position to the bottom of the screen
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        root.geometry(f"+{screen_width - 275}+{screen_height - 300}")  # Place at the bottom right corner

        character = AnimatedCharacter(root, gif_path)
        root.mainloop()

    animation_thread = threading.Thread(target=run_animation)
    animation_thread.daemon = True
    animation_thread.start()
