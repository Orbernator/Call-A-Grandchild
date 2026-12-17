# Call a Grandchild - 15/12/2026 - Team Orbi

#Imports
import json
from python_ntfy import NtfyClient
import customtkinter as ctk

#Vars
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
client = NtfyClient(topic="cag-alerts")

#SET THESE BEFORE COMPILING!
# This will be removed in a later update
grandchild_name = "John Smith"
grandchild_gender = "0"
grandparent_name = "Jean Smith"
#The Actual Stuff

if grandchild_gender == "0":
    grandchild_gender = "Grandchild"
elif grandchild_gender == "1":
    grandchild_gender = "Grandson"
elif grandchild_gender == "2":
    grandchild_gender = "Granddaughter"


class CallAGrandchild(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title(f"Call a {grandchild_gender}")
        self.geometry("800x600")
        self.resizable(False, False)

        self._build_ui()

    def _build_ui(self):
        # Greeting
        self.greeting = ctk.CTkLabel(
            self,
            text=f"Hello, {grandparent_name}.",
            font=ctk.CTkFont(size=27, weight="normal"),
            text_color="#ffffff",
            anchor="w"
        )
        self.greeting.place(x=14, y=14)

        # Issue description
        self.label_2 = ctk.CTkLabel(
            self,
            text="Enter your issue here.",
            font=ctk.CTkFont(size=11),
            text_color="#ffffff",
            anchor="sw"
        )
        self.label_2.place(x=18, y=136)

        self.problem_entry = ctk.CTkTextbox(
            self,
            width=767,
            height=146,
            corner_radius=6,
            border_width=2,
            border_color="#565b5e",
            fg_color="#343638",
            text_color="#dce4ee",
        )
        self.problem_entry.place(x=14, y=170)

        # Question label
        self.label_4 = ctk.CTkLabel(
            self,
            text=f"What can your {grandchild_gender}, {grandchild_name} help you with?",
            font=ctk.CTkFont(size=16),
            text_color="#ffffff",
            anchor="w"
        )
        self.label_4.place(x=18, y=60)

        # Severity label
        self.label_3 = ctk.CTkLabel(
            self,
            text="Select the level of severity of your issue, from 1-5",
            text_color="#ffffff",
        )
        self.label_3.place(x=242, y=379)

        # Severity selection
        self.severity_entry = ctk.CTkSegmentedButton(
            self,
            width=240,
            height=32,
            corner_radius=6,
            values=["1", "2", "3", "4", "5"],
            fg_color="#4a4d50",
            selected_color="#6366f1",
            selected_hover_color="#4f46e5",
            unselected_color="#4a4d50",
            unselected_hover_color="#696969",
            text_color="#dce4ee",
            dynamic_resizing=False,
        )
        self.severity_entry.place(x=280, y=421)
        self.severity_entry.set("3")

        # Submit button
        self.Send = ctk.CTkButton(
            self,
            height=32,
            corner_radius=6,
            text="Submit",
            text_color="#ffffff",
            fg_color="#6366f1",
            hover_color="#4f46e5",
            command=self.submit,
        )
        self.Send.place(x=330, y=551)

    def submit(self):
        # Retrieve entered information
        issue = self.problem_entry.get("1.0", "end-1c").strip()
        severity = self.severity_entry.get()
        client.send(
            f"Hey, {grandchild_name}. Help is required with the issue: {issue}, and it has been classed as a level {severity} severity. Please contact them soon! - CAG")
        self.destroy()
        quit()


app = CallAGrandchild()
app.mainloop()