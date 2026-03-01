# =====================================
# ULTRA JARVIS - CHATGPT TWO SIDE UI
# =====================================

import tkinter as tk
from tkinter import ttk
import threading
import queue

from logger import set_callback
from Projectmain import ai_assistant, set_text_input_callback


class UltraJarvisUI:

    def __init__(self, root):

        self.root = root
        self.root.title("⚡ ULTRA JARVIS")
        self.root.geometry("980x700")
        self.root.configure(bg="#0b1120")

        self.running = False
        self.input_queue = queue.Queue()

        self.build_ui()

    # =====================================
    # UI BUILD
    # =====================================
    def build_ui(self):

        # ===== TITLE =====
        tk.Label(
            self.root,
            text="⚡ ULTRA JARVIS",
            font=("Segoe UI", 22, "bold"),
            fg="#38bdf8",
            bg="#0b1120"
        ).pack(pady=10)

        # ===== STATUS =====
        self.status_var = tk.StringVar(value="Status: Idle")

        tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Segoe UI", 11, "bold"),
            fg="#f97316",
            bg="#0b1120"
        ).pack()

        # ===== CHAT AREA =====
        container = tk.Frame(self.root, bg="#0b1120")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        self.canvas = tk.Canvas(
            container,
            bg="#020617",
            highlightthickness=0
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            container,
            orient="vertical",
            command=self.canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.chat_frame = tk.Frame(self.canvas, bg="#020617")
        self.canvas.create_window((0, 0), window=self.chat_frame, anchor="nw")

        self.chat_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        # ===== START BUTTON =====
        self.start_btn = tk.Button(
            self.root,
            text="🎤 Start Assistant",
            command=self.start_assistant,
            bg="#0ea5e9",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            padx=20,
            pady=6
        )
        self.start_btn.pack(pady=5)

        # ===== INPUT =====
        input_frame = tk.Frame(self.root, bg="#0b1120")
        input_frame.pack(fill="x", padx=15, pady=10)

        self.entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 12),
            bg="#1e293b",
            fg="white",
            insertbackground="white",
            relief="flat"
        )
        self.entry.pack(fill="x", ipady=8)

        self.entry.bind("<Return>", self.send_text)

    # =====================================
    # START ASSISTANT
    # =====================================
    def start_assistant(self):

        if self.running:
            return

        self.running = True
        self.status_var.set("Status: Listening...")

        threading.Thread(
            target=ai_assistant,
            daemon=True
        ).start()

    # =====================================
    # CHAT BUBBLE
    # =====================================
    def create_bubble(self, text, role):

        row = tk.Frame(self.chat_frame, bg="#020617")
        row.pack(fill="x", pady=4, padx=10)

        if role == "user":
            bubble = tk.Label(
                row,
                text=text,
                bg="#1e3a8a",
                fg="white",
                font=("Segoe UI", 11),
                wraplength=500,
                justify="left",
                padx=12,
                pady=8
            )
            bubble.pack(anchor="e")   # RIGHT SIDE

        elif role == "assistant":
            bubble = tk.Label(
                row,
                text=text,
                bg="#14532d",
                fg="white",
                font=("Segoe UI", 11),
                wraplength=500,
                justify="left",
                padx=12,
                pady=8
            )
            bubble.pack(anchor="w")   # LEFT SIDE

        else:
            bubble = tk.Label(
                row,
                text=text,
                bg="#7c2d12",
                fg="white",
                font=("Segoe UI", 10),
                wraplength=500,
                justify="left",
                padx=10,
                pady=6
            )
            bubble.pack(anchor="w")

        self.root.update_idletasks()
        self.canvas.yview_moveto(1.0)

    # =====================================
    # SEND TEXT
    # =====================================
    def send_text(self, event=None):

        text = self.entry.get().strip()
        if not text:
            return

        self.add_output(f"[User]: {text}")
        self.input_queue.put(text)

        self.entry.delete(0, tk.END)

    # =====================================
    # OUTPUT HANDLER
    # =====================================
    def add_output(self, text):
        self.root.after(0, lambda: self._append(text))

    def _append(self, text):

        if "[Assistant]" in text:
            role = "assistant"
        elif "[User]" in text or "[You]" in text:
            role = "user"
        elif "[System]" in text:
            role = "system"
        else:
            role = "assistant"

        clean = text.replace("[Assistant]: ", "") \
                    .replace("[User]: ", "") \
                    .replace("[System]: ", "")

        self.create_bubble(clean, role)

        if "Waiting for text input" in text:
            self.entry.focus_set()
            self.status_var.set("Status: Waiting for text...")

# =====================================
# MAIN
# =====================================
def main():

    root = tk.Tk()
    app = UltraJarvisUI(root)

    set_callback(app.add_output)
    set_text_input_callback(lambda: app.input_queue.get())

    root.mainloop()


if __name__ == "__main__":
    main()