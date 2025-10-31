import tkinter as tk
from tkinter import ttk
import time

class QuizGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Quiz Game")
        self.root.geometry("900x600")
        self.root.configure(bg="#f0f0f0")
        
        # Quiz data from main.py
        self.questions = {
            'India': [
                {"q": "Q1. What is India's National flag called in Hindi?", "a": "Tiranga"},
                {"q": "Q2. Who is India's Prime Minister", "a": "Narendra Modi"},
                {"q": "Q3. Which festival is known as the 'Festival of Lights'?", "a": "Diwali"},
                {"q": "Q4. Which city is known as the 'City of Lakes'?", "a": "Udaipur"},
                {"q": "Q5. What is the full form of 'GST'?", "a": "Goods And Services Tax"},
                {"q": "Q6. The 'Tiger of Mysore' refers to which historical figure?", "a": "Tipu Sultan"},
                {"q": "Q7. Which city is known as the 'Queen of the Arabian Sea'?", "a": "Kochi"},
                {"q": "Q8. In which state is the Khasi language primarily spoken?", "a": "Meghalaya"},
                {"q": "Q9. Which river is known as the longest river in India, though part of its course is outside the country?", "a": "Indus"},
                {"q": "Q10. Which city is known as the 'Silicon Valley of India'?", "a": "Bengaluru"},
                {"q": "Q11. What is the name of the new parliament building inaugurated in 2023?", "a": "Central Vista"},
                {"q": "Q12. The 'Retired Sportsperson Empowerment Training' (RESET) Programme was launched by which ministry?", "a": "Ministry of Youth Affairs and Sports"},
            ],
            'Technology': [
                {"q": "Q1. Which of the following is a type of system software?\nA. Word processor\nB. Operating system\nC. Web browser", "a": "B"},
                {"q": "Q2. What does RAM stand for?\nA. Read-Access Memory\nB. Read-Access Machine\nC. Random-Access Machine\nD. Random-Access Memory", "a": "D"},
                {"q": "Q3. What is the purpose of a firewall?\nA. Speed up internet\nB. Protect against unauthorized access\nC. Store data in cloud\nD. Display GUI", "a": "B"},
                {"q": "Q4. What is the World Wide Web (WWW)?\nA. A single central computer\nB. Global system of interconnected documents\nC. A programming language\nD. A physical network", "a": "B"},
                {"q": "Q5. What proprietary technology did Apple introduce in 1991?\nA. AppleTalk\nB. QuickTime\nC. PowerPC\nD. PostScript", "a": "B"},
                {"q": "Q6. What is the full form of Wi-Fi?\nA. Wireless Fidelity\nB. Wireless File Transfer\nC. Wireless Format\nD. Wired Fidelity", "a": "A"},
            ]
        }
        
        self.current_category = None
        self.current_question = 0
        self.score = 0
        self.total_questions = 0
        
        self.setup_ui()
        self.show_welcome()



    def setup_ui(self):
        # Header with gradient effect
        self.header_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        self.header_frame.pack(fill="x", padx=0, pady=0)
        self.header_frame.pack_propagate(False)
        
        self.title_label = tk.Label(
            self.header_frame, 
            text="🎮 Quiz Game", 
            font=("Arial", 20, "bold"), 
            fg="white", 
            bg="#2c3e50"
        )
        self.title_label.pack(pady=20)
        
        # Main content area
        self.main_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Welcome screen
        self.welcome_frame = tk.Frame(self.main_frame, bg="#f0f0f0")
        
        self.welcome_label = tk.Label(
            self.welcome_frame,
            text="Hello! This is a quiz game",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0"
        )
        self.welcome_label.pack(pady=10)
        
        self.rule_label = tk.Label(
            self.welcome_frame,
            text="Before starting please follow 1 rule: write 1st letter of each word in capital letter\nAll the best!",
            font=("Arial", 12),
            bg="#f0f0f0",
            justify="center"
        )
        self.rule_label.pack(pady=10)

        # Credit on welcome screen
        self.credit_welcome = tk.Label(
            self.welcome_frame,
            text="App made By Parth Shastri",
            font=("Arial", 16, "bold"),
            bg="#fffbe6",
            fg="#b23a48",
            padx=14,
            pady=6,
            relief="groove",
            bd=2
        )
        # Will place this under the category buttons later
        
        self.category_label = tk.Label(
            self.welcome_frame,
            text="Choose the category to continue:",
            font=("Arial", 14, "bold"),
            bg="#f0f0f0"
        )
        self.category_label.pack(pady=20)
        
        # Category buttons with hover effects
        self.button_frame = tk.Frame(self.welcome_frame, bg="#f0f0f0")
        self.button_frame.pack(pady=20)
        
        self.india_btn = tk.Button(
            self.button_frame,
            text="🇮🇳 India",
            font=("Arial", 14, "bold"),
            bg="#3498db",
            fg="white",
            padx=30,
            pady=15,
            relief="raised",
            bd=3,
            command=lambda: self.start_quiz("India")
        )
        self.india_btn.pack(side="left", padx=20)
        
        self.tech_btn = tk.Button(
            self.button_frame,
            text="💻 Technology",
            font=("Arial", 14, "bold"),
            bg="#e74c3c",
            fg="white",
            padx=30,
            pady=15,
            relief="raised",
            bd=3,
            command=lambda: self.start_quiz("Technology")
        )
        self.tech_btn.pack(side="left", padx=20)
        # Place credit under the category buttons
        self.credit_welcome.pack(pady=(12, 0))
        
        # Add hover effects
        self.add_hover_effect(self.india_btn, "#2980b9")
        self.add_hover_effect(self.tech_btn, "#c0392b")
        
        # Quiz screen
        self.quiz_frame = tk.Frame(self.main_frame, bg="#f0f0f0")
        
        # Level indicator
        self.level_label = tk.Label(
            self.quiz_frame,
            text="",
            font=("Arial", 14, "bold"),
            bg="#f0f0f0",
            fg="#8e44ad"
        )
        self.level_label.pack(pady=10)
        
        # Question display with typewriter effect
        self.question_label = tk.Label(
            self.quiz_frame,
            text="",
            font=("Arial", 12),
            bg="#f0f0f0",
            wraplength=800,
            justify="left"
        )
        self.question_label.pack(pady=20, padx=20)
        
        # Answer input
        self.answer_var = tk.StringVar()
        self.answer_entry = tk.Entry(
            self.quiz_frame,
            textvariable=self.answer_var,
            font=("Arial", 12),
            width=50,
            relief="sunken",
            bd=2
        )
        self.answer_entry.pack(pady=10)
        
        # Feedback with animation
        self.feedback_label = tk.Label(
            self.quiz_frame,
            text="",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        )
        self.feedback_label.pack(pady=10)
        
        # Control buttons
        self.button_control_frame = tk.Frame(self.quiz_frame, bg="#f0f0f0")
        self.button_control_frame.pack(pady=20)
        
        self.submit_btn = tk.Button(
            self.button_control_frame,
            text="Submit Answer",
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            padx=20,
            pady=10,
            relief="raised",
            bd=3,
            command=self.submit_answer
        )
        self.submit_btn.pack(side="left", padx=10)
        
        self.next_btn = tk.Button(
            self.button_control_frame,
            text="Next Question",
            font=("Arial", 12, "bold"),
            bg="#f39c12",
            fg="white",
            padx=20,
            pady=10,
            relief="raised",
            bd=3,
            command=self.next_question,
            state="disabled"
        )
        self.next_btn.pack(side="left", padx=10)
        
        # Add hover effects
        self.add_hover_effect(self.submit_btn, "#229954")
        self.add_hover_effect(self.next_btn, "#d68910")
        
        # Progress bar (Canvas for smooth animation)
        self.progress_frame = tk.Frame(self.quiz_frame, bg="#f0f0f0")
        self.progress_frame.pack(fill="x", pady=20, padx=20)
        tk.Label(self.progress_frame, text="Progress:", font=("Arial", 10), bg="#f0f0f0").pack(anchor="w")
        self.progress_canvas = tk.Canvas(self.progress_frame, height=20, background="#ecf0f1", highlightthickness=0)
        self.progress_canvas.pack(fill="x")
        self.progress_width = 1
        self.progress_rect = self.progress_canvas.create_rectangle(0, 0, 0, 20, fill="#3498db", width=0)
        
        # Score display
        self.score_label = tk.Label(
            self.quiz_frame,
            text="Score: 0/0",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        self.score_label.pack(pady=10)
        
        # Completion screen (use solid white for visibility)
        self.completion_frame = tk.Frame(self.main_frame, bg="#ffffff")
        
        self.completion_label = tk.Label(
            self.completion_frame,
            text="",
            font=("Arial", 18, "bold"),
            bg="#ffffff",
            fg="#0a6d35",
            justify="center"
        )
        self.completion_label.pack(pady=20)
        
        self.final_score_label = tk.Label(
            self.completion_frame,
            text="",
            font=("Arial", 14),
            bg="#ffffff",
            fg="#333333"
        )
        self.final_score_label.pack(pady=10)

        # Credit on completion screen
        self.credit_complete = tk.Label(
            self.completion_frame,
            text="App made By Parth Shastri",
            font=("Arial", 16, "bold"),
            bg="#fffbe6",
            fg="#b23a48",
            padx=14,
            pady=6,
            relief="groove",
            bd=2
        )
        self.credit_complete.pack(pady=(0, 10))
        
        self.restart_btn = tk.Button(
            self.completion_frame,
            text="🔄 Play Again",
            font=("Arial", 14, "bold"),
            bg="#8e44ad",
            fg="white",
            padx=30,
            pady=15,
            relief="raised",
            bd=3,
            command=self.restart_quiz
        )
        self.restart_btn.pack(pady=(10, 6))
        
        # Move credit to be directly under Play Again
        self.credit_complete.lift(self.restart_btn)
        self.credit_complete.pack(after=self.restart_btn, pady=(6, 4))
        
        self.add_hover_effect(self.restart_btn, "#7d3c98")

        # Pinned hint at bottom-left (contextual per category)
        self.pin_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 9),
            fg="#555",
            bg="#f0f0f0"
        )
        self.pin_label.place(relx=0.0, rely=1.0, x=10, y=-10, anchor="sw")
    
    def add_hover_effect(self, button, hover_color):
        def on_enter(e):
            button.config(bg=hover_color)
        def on_leave(e):
            original_color = button.cget("bg")
            if original_color != hover_color:
                button.config(bg=original_color)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
    
    def show_welcome(self):
        self.welcome_frame.pack(fill="both", expand=True)
        self.quiz_frame.pack_forget()
        self.completion_frame.pack_forget()
        # Clear pin on welcome screen
        self.pin_label.config(text="")
    
    def start_quiz(self, category):
        self.current_category = category
        self.current_question = 0
        self.score = 0
        self.total_questions = len(self.questions[category])
        
        self.welcome_frame.pack_forget()
        self.quiz_frame.pack(fill="both", expand=True)
        self.completion_frame.pack_forget()
        
        self.show_question()
    
    def show_question(self):
        if self.current_question >= self.total_questions:
            self.show_completion()
            return
        
        # Update level for India category
        if self.current_category == "India":
            if self.current_question < 3:
                level = "Level 1 Easy"
            elif self.current_question < 8:
                level = "Level 2 Medium"
            else:
                level = "Level 3 Hard"
            self.level_label.config(text=level)
            self.pin_label.config(text="")
        else:
            self.level_label.config(text=f"{self.current_category} Quiz")
            # Pin MCQ hint for Technology
            self.pin_label.config(text="Hint: Choose only A, B, C or D")
        
        # Typewriter effect for question
        question_text = self.questions[self.current_category][self.current_question]["q"]
        self.typewriter_effect(self.question_label, question_text)
        
        # Clear previous answer and feedback
        self.answer_var.set("")
        self.feedback_label.config(text="")
        
        # Update progress
        progress = (self.current_question / self.total_questions) * 100
        self.update_progress(progress)
        
        # Update score display
        self.score_label.config(text=f"Score: {self.score}/{self.total_questions}")
        
        # Enable/disable buttons
        self.submit_btn.config(state="normal")
        self.next_btn.config(state="normal")
        
        # Focus on answer entry
        self.answer_entry.focus()
    
    def typewriter_effect(self, label, text):
        label.config(text="")
        self.typewriter_text = text
        self.typewriter_index = 0
        
        def type_next_char():
            if self.typewriter_index <= len(self.typewriter_text):
                label.config(text=self.typewriter_text[:self.typewriter_index])
                self.typewriter_index += 1
                self.root.after(30, type_next_char)
        
        type_next_char()

    def _normalize(self, text: str) -> str:
        # Trim, collapse internal whitespace, and compare case-insensitively
        return " ".join(text.strip().split()).casefold()
    
    def update_progress(self, percentage):
        # Smoothly animate progress rectangle width to target percentage of canvas width
        canvas_width = self.progress_canvas.winfo_width() or self.progress_canvas.winfo_reqwidth()
        target = int((percentage / 100) * max(1, canvas_width))
        current = self.progress_canvas.coords(self.progress_rect)[2]

        step = 6 if target >= current else -8

        def animate():
            nonlocal current
            done = (step > 0 and current >= target) or (step < 0 and current <= target)
            if done:
                self.progress_canvas.coords(self.progress_rect, 0, 0, target, 20)
                return
            current += step
            self.progress_canvas.coords(self.progress_rect, 0, 0, current, 20)
            self.root.after(10, animate)

        animate()
    
    def submit_answer(self):
        user_answer = self.answer_var.get()
        correct_answer = self.questions[self.current_category][self.current_question]["a"]
        
        # Case-insensitive, space-normalized matching for all categories
        is_correct = self._normalize(user_answer) == self._normalize(correct_answer)
        
        if is_correct:
            self.score += 1
            self.feedback_label.config(text="✅ Correct! Right answer", fg="#27ae60")
            self.animate_feedback(True)
            self._glow_widget(self.answer_entry, "#d4efdf")
            self._pulse_header()
            self._cracker_blast()
        else:
            self.feedback_label.config(
                text=f"❌ Wrong! The right answer is '{correct_answer}'. Better luck next time!",
                fg="#e74c3c"
            )
            self.animate_feedback(False)
            self._shake_widget(self.quiz_frame)
        
        # Update score display
        self.score_label.config(text=f"Score: {self.score}/{self.total_questions}")
        
        # Disable submit, enable next
        self.submit_btn.config(state="disabled")
        self.next_btn.config(state="normal")
    
    def animate_feedback(self, is_correct):
        # Simple flash animation
        colors = ["#ffffff", "#27ae60"] if is_correct else ["#ffffff", "#e74c3c"]
        
        def flash(count):
            if count > 0:
                self.feedback_label.config(bg=colors[count % 2])
                self.root.after(100, lambda: flash(count - 1))
            else:
                self.feedback_label.config(bg="#f0f0f0")
        
        flash(6)
    
    def next_question(self):
        self.current_question += 1
        self._fade_transition(self.show_question)
    
    def show_completion(self):
        self.quiz_frame.pack_forget()
        self.completion_frame.pack(fill="both", expand=True)
        # Ensure window opacity is fully visible
        try:
            self.root.attributes("-alpha", 1.0)
        except Exception:
            pass
        
        # Completion message with animation
        completion_text = "🎉 You have completed the quiz. Thank you for playing!\n🎉🎉 Congratulations! Well done! 🏅🏅"
        self.typewriter_effect(self.completion_label, completion_text)
        
        # Final score
        percentage = (self.score / self.total_questions) * 100
        self.final_score_label.config(
            text=f"Final Score: {self.score}/{self.total_questions} ({percentage:.1f}%)"
        )
        
        # Update progress to 100% and celebrate
        self.update_progress(100)
        self._start_confetti()

    # ---------------- Animations ----------------
    def _shake_widget(self, widget: tk.Widget, distance: int = 8, shakes: int = 6, speed_ms: int = 30) -> None:
        try:
            x = widget.winfo_x()
            y = widget.winfo_y()
            parent = widget.master

            def do_shake(n: int):
                if n <= 0:
                    widget.place_forget()
                    widget.pack(fill="both", expand=True)
                    return
                offset = distance if n % 2 == 0 else -distance
                widget.pack_forget()
                widget.place(x=x + offset, y=y)
                self.root.after(speed_ms, lambda: do_shake(n - 1))

            # Temporarily switch to place geometry for shake
            widget.pack_forget()
            widget.place(x=x, y=y)
            do_shake(shakes)
        except Exception:
            pass

    def _glow_widget(self, widget: tk.Widget, color: str, duration_ms: int = 500) -> None:
        original = widget.cget("bg") if hasattr(widget, "cget") else None
        try:
            widget.configure(bg=color)
        except Exception:
            return

        def restore():
            try:
                widget.configure(bg=original)
            except Exception:
                pass

        self.root.after(duration_ms, restore)

    def _fade_transition(self, then_call) -> None:
        try:
            alpha = self.root.attributes("-alpha") if "-alpha" in self.root.attributes() else 1.0
        except Exception:
            alpha = 1.0

        def fade_out(a: float):
            a = max(0.0, a)
            try:
                self.root.attributes("-alpha", a)
            except Exception:
                then_call()
                return
            if a <= 0.05:
                then_call()
                self.root.after(10, lambda: fade_in(0.1))
            else:
                self.root.after(10, lambda: fade_out(a - 0.08))

        def fade_in(a: float):
            a = min(1.0, a)
            try:
                self.root.attributes("-alpha", a)
            except Exception:
                return
            if a < 1.0:
                self.root.after(10, lambda: fade_in(a + 0.08))

        fade_out(alpha)

    def _start_confetti(self) -> None:
        width = self.main_frame.winfo_width() or 800
        height = self.main_frame.winfo_height() or 400
        self.confetti_canvas = tk.Canvas(self.main_frame, bg="", highlightthickness=0)
        self.confetti_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)
        colors = ["#e74c3c", "#f1c40f", "#2ecc71", "#3498db", "#9b59b6"]
        self._confetti_items = []
        import random
        for _ in range(80):
            x = random.randint(0, width)
            size = random.randint(4, 10)
            color = random.choice(colors)
            oval = self.confetti_canvas.create_oval(x, -20, x + size, -20 + size, fill=color, outline="")
            speed = random.uniform(2.5, 6.0)
            drift = random.uniform(-1.5, 1.5)
            self._confetti_items.append({"id": oval, "y": -20, "speed": speed, "drift": drift})

        def fall():
            alive = False
            for item in self._confetti_items:
                item["y"] += item["speed"]
                coords = self.confetti_canvas.coords(item["id"])
                dx = item["drift"]
                dy = item["speed"]
                self.confetti_canvas.move(item["id"], dx, dy)
                if coords and coords[1] < height + 30:
                    alive = True
            if alive:
                self.root.after(16, fall)
            else:
                self.confetti_canvas.destroy()

        fall()

    def _cracker_blast(self) -> None:
        # Radial particle burst behind content for correct answers
        width = self.main_frame.winfo_width() or 800
        height = self.main_frame.winfo_height() or 400
        cx = width // 2
        cy = height // 3  # a bit above center to avoid covering buttons
        canvas = tk.Canvas(self.main_frame, bg="", highlightthickness=0)
        canvas.place(relx=0, rely=0, relwidth=1, relheight=1)

        colors = ["#ffd54f", "#ffb74d", "#ff8a65", "#ff5252", "#ffeb3b"]
        import random, math
        particles = []
        for _ in range(40):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(4, 9)
            size = random.randint(3, 6)
            color = random.choice(colors)
            pid = canvas.create_oval(cx, cy, cx + size, cy + size, fill=color, outline="")
            particles.append({"id": pid, "vx": math.cos(angle) * speed, "vy": math.sin(angle) * speed, "life": random.randint(16, 28), "size": size})

        rings = []
        for r in (40, 70, 100):
            ring = canvas.create_oval(cx - 1, cy - 1, cx + 1, cy + 1, outline="#ffd54f", width=2)
            rings.append({"id": ring, "r": r, "step": 0})

        def animate():
            alive = False
            # particles
            for p in particles:
                if p["life"] <= 0:
                    continue
                p["life"] -= 1
                alive = True
                canvas.move(p["id"], p["vx"], p["vy"])
                # little gravity
                p["vy"] += 0.25
                # slight expansion
                x1, y1, x2, y2 = canvas.coords(p["id"])
                canvas.coords(p["id"], x1 - 0.2, y1 - 0.2, x2 + 0.2, y2 + 0.2)

            # rings expansion and fade
            for ring in rings:
                ring["step"] += 4
                rr = ring["step"]
                canvas.coords(ring["id"], cx - rr, cy - rr, cx + rr, cy + rr)
                # fade by toggling outline colors
                if ring["step"] > ring["r"]:
                    canvas.itemconfigure(ring["id"], state="hidden")

            if alive:
                self.root.after(16, animate)
            else:
                canvas.destroy()

        animate()

    def _pulse_header(self) -> None:
        # Pulse the header background briefly on correct answer
        orig = self.header_frame.cget("bg")
        colors = ["#34495e", "#2c3e50", "#1f2d3a", "#2c3e50"]
        idx = 0

        def step():
            nonlocal idx
            if idx >= len(colors):
                self.header_frame.configure(bg=orig)
                self.title_label.configure(bg=orig)
                return
            c = colors[idx]
            self.header_frame.configure(bg=c)
            self.title_label.configure(bg=c)
            idx += 1
            self.root.after(80, step)

        step()
    
    def restart_quiz(self):
        self.show_welcome()

# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizGUI(root)
    root.mainloop()