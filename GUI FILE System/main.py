import tkinter as tk

root = tk.Tk()
root.title("Secure File Communication System")
root.geometry("700x450")
root.resizable(False, False)
root.configure(bg="#2B0B14")  # Deep Wine Maroon Backdrop

# Warm Beige Elevated Card
card = tk.Frame(root, bg="#F5EFE6", highlightbackground="#D6C7B2", highlightthickness=1, padx=45, pady=40)
card.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(card, text="🔒 END-TO-END ENCRYPTED", font=("Segoe UI", 8, "bold"), bg="#E8DFD1", fg="#6B1D2F", padx=12, pady=4).pack(pady=(0, 14))
tk.Label(card, text="Secure File Communication", font=("Segoe UI", 20, "bold"), bg="#F5EFE6", fg="#2B0B14").pack()
tk.Label(card, text="Select an endpoint to establish a tunnel", font=("Segoe UI", 10), bg="#F5EFE6", fg="#7A6A58").pack(pady=(6, 28))

def make_btn(text, color, hover, text_color):
    b = tk.Button(card, text=text, font=("Segoe UI", 11, "bold"), bg=color, fg=text_color, activebackground=hover,
                  activeforeground=text_color, relief="flat", bd=0, cursor="hand2", width=26, pady=10)
    b.bind("<Enter>", lambda e: b.config(bg=hover))
    b.bind("<Leave>", lambda e: b.config(bg=color))
    b.pack(pady=7)
    return b

sender_button = make_btn("📤  Sender Interface", "#6B1D2F", "#4E1220", "#FAF6F0")    # Rich Maroon
receiver_button = make_btn("📥  Receiver Interface", "#E2D6C3", "#D1C1A8", "#2B0B14") # Sand Beige

root.mainloop()
