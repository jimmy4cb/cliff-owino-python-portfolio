
import tkinter as tk
from tkinter import messagebox
import webbrowser


# ==========================================
# WINDOW SETTINGS
# ==========================================

root = tk.Tk()
root.title("Cliff Owino | Portfolio")
root.geometry("1100x700")
root.minsize(800, 550)
root.configure(bg="#071426")


# ==========================================
# COLORS
# ==========================================

NAVY = "#071426"
PANEL = "#10243D"
CYAN = "#00D9FF"
WHITE = "#FFFFFF"
MUTED = "#A9B8C9"
CARD_BG = "#173451"
CARD_HOVER = "#205071"


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(
    root,
    bg=NAVY,
    padx=30,
    pady=20
)
header.pack(fill="x")

logo = tk.Label(
    header,
    text="CLIFF OWINO",
    font=("Segoe UI", 20, "bold"),
    fg=CYAN,
    bg=NAVY
)
logo.pack(side="left")


# ==========================================
# MAIN CONTENT
# ==========================================

content = tk.Frame(root, bg=NAVY)
content.pack(
    expand=True,
    fill="both",
    padx=60,
    pady=25
)


# ==========================================
# PORTFOLIO INFORMATION
# ==========================================

sections = {
    "Home": (
        "HELLO, I'M CLIFF OWINO",
        "Exploring Technology.\nLearning, Building & Growing.",
        "Computer Science Student | Aspiring Developer"
    ),

    "About": (
        "ABOUT ME",
        "I'm Cliff Owino.",
        "I am a Computer Science student at Kibabii University, "
        "passionate about technology, software development and innovation.\n\n"
        "I enjoy exploring how technology works, solving real-world "
        "problems and turning ideas into practical solutions.\n\n"
        "My journey is driven by curiosity, continuous learning and "
        "the desire to create meaningful digital experiences."
    ),

    "Education": (
        "MY EDUCATION",
        "Learning and Growing.",
        "Bachelor of Science in Computer Science\n"
        "Kibabii University\n\n"
        "Agoro Sare High School"
    ),

    "Projects": (
        "MY PROJECTS",
        "Ideas Into Solutions.",
        "MaeLowo Foods\nSchool Billing System\n"
        "Lakeside Adventures\n\nMore projects coming soon."
    ),

    "Skills": (
        "MY SKILLS",
        "Technologies I'm Exploring.",
        "Python Programming\nWeb Development\n"
        "Database Management\nGit and GitHub\n"
        "Computer Science Fundamentals\nData Annotation and AI"
    ),

    "Contact": (
        "GET IN TOUCH",
        "Let's Connect.",
        "Email: owinocliff328@gmail.com\n"
        "Phone: 0116518229\n"
        "GitHub: github.com/jimmy4cb"
    )
}


# ==========================================
# SKILLS HOVER EFFECTS
# ==========================================

def skill_hover(event, frame):
    frame.configure(bg=CARD_HOVER)

    for child in frame.winfo_children():
        child.configure(bg=CARD_HOVER)


def skill_leave(event, frame):
    frame.configure(bg=CARD_BG)

    for child in frame.winfo_children():
        child.configure(bg=CARD_BG)


# ==========================================
# SHOW PORTFOLIO SECTIONS
# ==========================================

def show_section(section):

    # Clear the previous section
    for widget in content.winfo_children():
        widget.destroy()

    small_title, heading_text, description_text = sections[section]

    card = tk.Frame(
        content,
        bg=PANEL,
        padx=40,
        pady=30,
        highlightbackground="#16445F",
        highlightthickness=1
    )

    card.pack(fill="both", expand=True)


    # ======================================
    # HOME SECTION
    # ======================================

    if section == "Home":

        home_layout = tk.Frame(card, bg=PANEL)
        home_layout.pack(fill="both", expand=True)

        # LEFT SIDE: PROFILE IMAGE

        left = tk.Frame(home_layout, bg=PANEL)
        left.pack(side="left", padx=(0, 35))

        # Load image and create animated border
        try:
            photo = tk.PhotoImage(
                file="images/cliff-owino-bw.png"
            )

            photo = photo.subsample(3, 3)

            border_frame = tk.Frame(
                left,
                bg="#00FFFF",
                padx=4,
                pady=4
            )
            border_frame.pack()

            image_label = tk.Label(
                border_frame,
                image=photo,
                bg=PANEL,
                bd=0
            )

            image_label.image = photo
            image_label.pack()

            # Animated border colors
            border_colors = [
                "#00FFFF",
                "#0088FF",
                "#00FFFF",
                "#0066CC"
            ]

            animation_index = [0]

            def animate_border():

                try:
                    if not border_frame.winfo_exists():
                        return

                    border_frame.configure(
                        bg=border_colors[animation_index[0]]
                    )

                    animation_index[0] = (
                        animation_index[0] + 1
                    ) % len(border_colors)

                    root.after(400, animate_border)

                except tk.TclError:
                    return

            animate_border()

        except Exception as error:
            print(
                "Could not load profile image:",
                error
            )

            tk.Label(
                left,
                text="PROFILE IMAGE",
                font=("Segoe UI", 14, "bold"),
                fg=CYAN,
                bg=PANEL
            ).pack()

        # RIGHT SIDE: INTRODUCTION

        right = tk.Frame(home_layout, bg=PANEL)
        right.pack(
            side="left",
            fill="both",
            expand=True
        )

        tk.Label(
            right,
            text=small_title,
            font=("Segoe UI", 13, "bold"),
            fg=CYAN,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(15, 10)
        )

        tk.Label(
            right,
            text=heading_text,
            font=("Segoe UI", 27, "bold"),
            fg=WHITE,
            bg=PANEL,
            justify="left",
            wraplength=400
        ).pack(
            anchor="w",
            pady=10
        )

        tk.Label(
            right,
            text=description_text,
            font=("Segoe UI", 14),
            fg=MUTED,
            bg=PANEL,
            justify="left",
            wraplength=400
        ).pack(
            anchor="w",
            pady=10
        )

        tk.Button(
            right,
            text="EXPLORE MY PROJECTS",
            font=("Segoe UI", 11, "bold"),
            fg=NAVY,
            bg=CYAN,
            activebackground=WHITE,
            relief="flat",
            bd=0,
            padx=22,
            pady=12,
            cursor="hand2",
            command=lambda: show_section("Projects")
        ).pack(
            anchor="w",
            pady=25
        )


    # ======================================
    # ABOUT SECTION
    # ======================================

    elif section == "About":

        tk.Label(
            card,
            text=small_title,
            font=("Segoe UI", 13, "bold"),
            fg=CYAN,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(10, 15)
        )

        tk.Label(
            card,
            text=heading_text,
            font=("Segoe UI", 30, "bold"),
            fg=WHITE,
            bg=PANEL,
            justify="left",
            wraplength=750
        ).pack(
            anchor="w",
            pady=10
        )

        tk.Label(
            card,
            text=description_text,
            font=("Segoe UI", 14),
            fg=MUTED,
            bg=PANEL,
            justify="left",
            wraplength=750
        ).pack(
            anchor="w",
            pady=15
        )

        tk.Button(
            card,
            text="VISIT MY GITHUB",
            font=("Segoe UI", 11, "bold"),
            fg=NAVY,
            bg=CYAN,
            activebackground=WHITE,
            relief="flat",
            bd=0,
            padx=22,
            pady=12,
            cursor="hand2",
            command=lambda: webbrowser.open(
                "https://github.com/jimmy4cb"
            )
        ).pack(
            anchor="w",
            pady=20
        )


    # ======================================
    # SKILLS SECTION
    # ======================================

    elif section == "Skills":

        tk.Label(
            card,
            text="MY TECHNICAL TOOLKIT",
            font=("Segoe UI", 13, "bold"),
            fg=CYAN,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(5, 15)
        )

        tk.Label(
            card,
            text="Skills & Learning.",
            font=("Segoe UI", 28, "bold"),
            fg=WHITE,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(0, 20)
        )

        skills = [
            (
                "Python",
                "Learning programming and application development."
            ),
            (
                "Web Development",
                "Exploring how websites and web applications work."
            ),
            (
                "Databases",
                "Learning data storage and database management."
            ),
            (
                "Git & GitHub",
                "Exploring version control and collaboration."
            ),
            (
                "Computer Science",
                "Building foundations in computing and problem solving."
            ),
            (
                "AI & Data Annotation",
                "Exploring AI-related tasks and data annotation."
            )
        ]

        skills_grid = tk.Frame(card, bg=PANEL)
        skills_grid.pack(
            fill="both",
            expand=True
        )

        for index, (name, description) in enumerate(skills):

            skill_card = tk.Frame(
                skills_grid,
                bg=CARD_BG,
                padx=18,
                pady=15,
                highlightbackground="#24516D",
                highlightthickness=1
            )

            skill_card.grid(
                row=index // 3,
                column=index % 3,
                padx=8,
                pady=8,
                sticky="nsew"
            )

            tk.Label(
                skill_card,
                text=name,
                font=("Segoe UI", 13, "bold"),
                fg=CYAN,
                bg=CARD_BG
            ).pack(
                anchor="w",
                pady=(0, 8)
            )

            tk.Label(
                skill_card,
                text=description,
                font=("Segoe UI", 10),
                fg=WHITE,
                bg=CARD_BG,
                wraplength=190,
                justify="left"
            ).pack(anchor="w")

            skill_card.bind(
                "<Enter>",
                lambda event, frame=skill_card:
                skill_hover(event, frame)
            )

            skill_card.bind(
                "<Leave>",
                lambda event, frame=skill_card:
                skill_leave(event, frame)
            )

            for child in skill_card.winfo_children():

                child.bind(
                    "<Enter>",
                    lambda event, frame=skill_card:
                    skill_hover(event, frame)
                )

                child.bind(
                    "<Leave>",
                    lambda event, frame=skill_card:
                    skill_leave(event, frame)
                )

        for column in range(3):
            skills_grid.columnconfigure(
                column,
                weight=1
            )

        for row in range(2):
            skills_grid.rowconfigure(
                row,
                weight=1
            )


    # ======================================
    # PROJECTS SECTION
    # ======================================

    elif section == "Projects":

        tk.Label(
            card,
            text="SELECTED PROJECTS & CONCEPTS",
            font=("Segoe UI", 13, "bold"),
            fg=CYAN,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(5, 15)
        )

        tk.Label(
            card,
            text="Things I'm Building.",
            font=("Segoe UI", 28, "bold"),
            fg=WHITE,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(0, 20)
        )

        projects = [
            (
                "MaeLowo Foods",
                "Food ecommerce platform supporting local food products."
            ),
            (
                "School Billing System",
                "A software project exploring school fee management."
            ),
            (
                "Lakeside Adventures",
                "A tourism and travel platform concept."
            ),
            (
                "Kisumu Traffic Escape Routes",
                "A GIS concept exploring alternative traffic routes."
            ),
            (
                "Kisumu Second-Hand Market",
                "A marketplace concept for second-hand products."
            ),
            (
                "Capture 1 Motion",
                "A photography brand and creative project."
            )
        ]

        projects_grid = tk.Frame(card, bg=PANEL)
        projects_grid.pack(
            fill="both",
            expand=True
        )

        for index, (name, description) in enumerate(projects):

            project_card = tk.Frame(
                projects_grid,
                bg=CARD_BG,
                padx=18,
                pady=15,
                highlightbackground="#24516D",
                highlightthickness=1
            )

            project_card.grid(
                row=index // 3,
                column=index % 3,
                padx=8,
                pady=8,
                sticky="nsew"
            )

            tk.Label(
                project_card,
                text=name,
                font=("Segoe UI", 12, "bold"),
                fg=CYAN,
                bg=CARD_BG,
                wraplength=190
            ).pack(
                anchor="w",
                pady=(0, 10)
            )

            tk.Label(
                project_card,
                text=description,
                font=("Segoe UI", 10),
                fg=WHITE,
                bg=CARD_BG,
                wraplength=190,
                justify="left"
            ).pack(anchor="w")

        for column in range(3):
            projects_grid.columnconfigure(
                column,
                weight=1
            )

        for row in range(2):
            projects_grid.rowconfigure(
                row,
                weight=1
            )


    # ======================================
    # EDUCATION SECTION
    # ======================================

    elif section == "Education":

        tk.Label(
            card,
            text="MY ACADEMIC JOURNEY",
            font=("Segoe UI", 13, "bold"),
            fg=CYAN,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(5, 15)
        )

        tk.Label(
            card,
            text="Education & Growth.",
            font=("Segoe UI", 28, "bold"),
            fg=WHITE,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(0, 25)
        )

        education = [
            (
                "01",
                "Kibabii University",
                "Bachelor of Science in Computer Science",
                "Building knowledge in programming, computing and technology."
            ),
            (
                "02",
                "Agoro Sare High School",
                "Secondary Education",
                "Developed the academic foundation for my continued learning."
            )
        ]

        for number, institution, qualification, description in education:

            item = tk.Frame(
                card,
                bg=CARD_BG,
                padx=20,
                pady=18,
                highlightbackground="#24516D",
                highlightthickness=1
            )

            item.pack(
                fill="x",
                pady=10
            )

            tk.Label(
                item,
                text=number,
                font=("Segoe UI", 16, "bold"),
                fg=CYAN,
                bg=CARD_BG
            ).pack(anchor="w")

            tk.Label(
                item,
                text=institution,
                font=("Segoe UI", 17, "bold"),
                fg=WHITE,
                bg=CARD_BG
            ).pack(
                anchor="w",
                pady=5
            )

            tk.Label(
                item,
                text=qualification,
                font=("Segoe UI", 12, "bold"),
                fg=CYAN,
                bg=CARD_BG
            ).pack(anchor="w")

            tk.Label(
                item,
                text=description,
                font=("Segoe UI", 11),
                fg=MUTED,
                bg=CARD_BG,
                wraplength=700,
                justify="left"
            ).pack(
                anchor="w",
                pady=(8, 0)
            )


    # ======================================
    # CONTACT SECTION
    # ======================================

    elif section == "Contact":

        tk.Label(
            card,
            text="LET'S CONNECT",
            font=("Segoe UI", 13, "bold"),
            fg=CYAN,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(5, 10)
        )

        tk.Label(
            card,
            text="Send Me a Message.",
            font=("Segoe UI", 27, "bold"),
            fg=WHITE,
            bg=PANEL
        ).pack(
            anchor="w",
            pady=(0, 20)
        )

        form = tk.Frame(card, bg=PANEL)
        form.pack(fill="x")

        tk.Label(
            form,
            text="Your Name",
            fg=WHITE,
            bg=PANEL,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w")

        name_entry = tk.Entry(
            form,
            font=("Segoe UI", 12),
            bg=CARD_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        name_entry.pack(
            fill="x",
            ipady=9,
            pady=(5, 12)
        )

        tk.Label(
            form,
            text="Your Email",
            fg=WHITE,
            bg=PANEL,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w")

        email_entry = tk.Entry(
            form,
            font=("Segoe UI", 12),
            bg=CARD_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        email_entry.pack(
            fill="x",
            ipady=9,
            pady=(5, 12)
        )

        tk.Label(
            form,
            text="Your Message",
            fg=WHITE,
            bg=PANEL,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w")

        message_entry = tk.Text(
            form,
            height=5,
            font=("Segoe UI", 12),
            bg=CARD_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        message_entry.pack(
            fill="x",
            pady=(5, 15)
        )

        # Save contact messages locally
        def submit_message():

            name = name_entry.get().strip()
            email = email_entry.get().strip()
            message = message_entry.get(
                "1.0",
                "end"
            ).strip()

            if not name or not email or not message:

                messagebox.showwarning(
                    "Missing information",
                    "Please complete all fields."
                )

                return

            if "@" not in email or "." not in email:

                messagebox.showwarning(
                    "Invalid email",
                    "Please enter a valid email address."
                )

                return

            try:

                with open(
                    "contact_messages.txt",
                    "a",
                    encoding="utf-8"
                ) as file:

                    file.write(
                        f"Name: {name}\n"
                        f"Email: {email}\n"
                        f"Message: {message}\n"
                        f"{'-' * 40}\n"
                    )

                messagebox.showinfo(
                    "Success",
                    "Your message has been saved successfully."
                )

                name_entry.delete(0, tk.END)
                email_entry.delete(0, tk.END)
                message_entry.delete(
                    "1.0",
                    tk.END
                )

            except OSError as error:

                messagebox.showerror(
                    "Error",
                    f"Could not save your message: {error}"
                )

        tk.Button(
            form,
            text="SEND MESSAGE",
            font=("Segoe UI", 11, "bold"),
            fg=NAVY,
            bg=CYAN,
            activebackground=WHITE,
            relief="flat",
            bd=0,
            padx=25,
            pady=12,
            cursor="hand2",
            command=submit_message
        ).pack(
            anchor="w",
            pady=10
        )


# ==========================================
# NAVIGATION
# ==========================================

navigation = tk.Frame(header, bg=NAVY)
navigation.pack(side="right")

for section in sections:

    tk.Button(
        navigation,
        text=section,
        font=("Segoe UI", 10, "bold"),
        fg=WHITE,
        bg=NAVY,
        activebackground=PANEL,
        activeforeground=CYAN,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=lambda name=section: show_section(name)
    ).pack(
        side="left",
        padx=8
    )


# ==========================================
# FOOTER
# ==========================================

footer = tk.Frame(
    root,
    bg=NAVY,
    pady=12
)
footer.pack(
    fill="x",
    side="bottom"
)

footer_label = tk.Label(
    footer,
    text="© 2026 Cliff Owino | Kisumu, Kenya | Built with Python",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=NAVY
)
footer_label.pack()


# ==========================================
# START APPLICATION
# ==========================================

show_section("Home")

root.mainloop()
