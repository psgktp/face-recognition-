import tkinter as tk
from tkinter import messagebox
import bcrypt
from datetime import datetime

from db import users
from face_utils import capture_face_encoding, verify_face


class FaceAuthApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Authentication System")
        self.root.geometry("360x320")
        self.show_home()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ---------------- HOME ----------------
    def show_home(self):
        self.clear()
        tk.Label(self.root, text="Face Authentication", font=("Arial", 16)).pack(pady=20)

        tk.Button(self.root, text="Login", width=20, command=self.show_login).pack(pady=10)
        tk.Button(self.root, text="Register", width=20, command=self.show_register).pack(pady=10)

    # ---------------- REGISTER ----------------
    def show_register(self):
        self.clear()
        tk.Label(self.root, text="Register", font=("Arial", 14)).pack(pady=10)

        self.reg_username = tk.Entry(self.root)
        self.reg_password = tk.Entry(self.root, show="*")
        self.reg_name = tk.Entry(self.root)
        self.reg_email = tk.Entry(self.root)

        for label, entry in [
            ("Username", self.reg_username),
            ("Password", self.reg_password),
            ("Name", self.reg_name),
            ("Email", self.reg_email),
        ]:
            tk.Label(self.root, text=label).pack()
            entry.pack()

        tk.Button(
            self.root,
            text="Capture Face & Register",
            command=self.register_user
        ).pack(pady=10)

        tk.Button(self.root, text="Back", command=self.show_home).pack()

    def register_user(self):
        username = self.reg_username.get()
        password = self.reg_password.get()
        name = self.reg_name.get()
        email = self.reg_email.get()

        if not all([username, password, name, email]):
            messagebox.showerror("Error", "All fields are required")
            return

        if users.find_one({"username": username}):
            messagebox.showerror("Error", "User already exists")
            return

        messagebox.showinfo("Face Capture", "Look at the camera.\nPress Q to cancel.")
        face_encoding = capture_face_encoding()

        if face_encoding is None:
            messagebox.showerror("Error", "Face capture failed")
            return

        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        users.insert_one({
            "username": username,
            "password": hashed,
            "name": name,
            "email": email,
            "face_encoding": face_encoding,
            "created_at": datetime.utcnow()
        })

        messagebox.showinfo("Success", "Registration successful")
        self.show_home()

    # ---------------- LOGIN ----------------
    def show_login(self):
        self.clear()
        tk.Label(self.root, text="Login", font=("Arial", 14)).pack(pady=10)

        self.login_username = tk.Entry(self.root)
        self.login_password = tk.Entry(self.root, show="*")

        tk.Label(self.root, text="Username").pack()
        self.login_username.pack()
        tk.Label(self.root, text="Password").pack()
        self.login_password.pack()

        tk.Button(self.root, text="Login", command=self.login_user).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.show_home).pack()

    def login_user(self):
        username = self.login_username.get()
        password = self.login_password.get()

        user = users.find_one({"username": username})

        if not user:
            messagebox.showerror("Error", "User not found")
            return

        if not bcrypt.checkpw(password.encode(), user["password"]):
            messagebox.showerror("Error", "Incorrect password")
            return

        messagebox.showinfo("Face Verification", "Look at the camera.\nPress Q to cancel.")

        # 🔴 IMPORTANT FIX
        self.root.withdraw()          # hide Tkinter window
        face_ok = verify_face(user["face_encoding"])
        self.root.deiconify()         # show Tkinter window again

        if face_ok:
            messagebox.showinfo("Success", f"Welcome {user['name']}")
        else:
            messagebox.showerror("Error", "Face not recognized")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = FaceAuthApp(root)
    root.mainloop()
