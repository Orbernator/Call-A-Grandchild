# Call a Grandchild - 15/12/2026 - Team Orbi

#Imports
import customtkinter
from python_ntfy import NtfyClient

#Vars
customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("blue")
client = NtfyClient(topic="JSON CONFIG!")

#The Actual Stuff

app = customtkinter.CTk()
app.geometry("400x200")
app.title(f"Call a Grandchild")

def submit_to_grandchild(severity):
    issue = entry.get()
    client.send(f"Hey, {grandchild}. Help is required with {issue}, and it has been classed as a level {severity}. Please contact them soon! - CAG")


entry = customtkinter.CTkEntry(app, placeholder_text="Your issue...")
entry.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
button = customtkinter.CTkButton(master=app, text="Submit", command=submit_to_grandchild)
button.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

app.mainloop()