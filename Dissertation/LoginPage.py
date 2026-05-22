import tkinter as tk
import LoginProcessing as lp

class LoginPage(tk.Frame):
    def __init__(self, parent, ShowPage, AdminPage, CustomerPage, AuditorPage):
        super().__init__(parent)

        #first label for page
        label = tk.Label(self,text="Login Page" , font=("Arial",30,"bold" ))
        label.pack(pady= 20)


        label = tk.Label(self,text="Username" , font=("Arial",15,"bold" ))
        label.pack()

        self.UsernameEntry =tk.Entry(self, width= 40)
        self.UsernameEntry.pack(pady= 10)

        label = tk.Label(self,text="Password" , font=("Arial",15,"bold" ))
        label.pack()
        self.PasswordEntry =tk.Entry(self, width= 40,show="*")
        self.PasswordEntry.pack(pady =10)

        LoginButton =tk.Button(self,width=40,text="Login",border=5 ,command=self.login)
        LoginButton.pack()

        tk.Button(self,width=40,text="Auto Login Admin",command=lambda: self.ShowPage(self.AdminPage)).pack(pady=5)

        tk.Button(self,width=40,text="Auto Login Customer",command=lambda: self.ShowPage(self.CustomerPage)).pack(pady=5)

        tk.Button(self,width=40,text="Auto Login Auditor",command=lambda: self.ShowPage(self.AuditorPage)).pack(pady=5)

        self.ShowPage = ShowPage
        self.AdminPage = AdminPage
        self.CustomerPage = CustomerPage
        self.AuditorPage = AuditorPage

    def login(self):
        Username =self.UsernameEntry.get()
        Password =self.PasswordEntry.get()

        authority= lp.loginProcessing(Username,Password)
        print(authority)
        if authority == "1" :
            self.ShowPage(self.AdminPage)

        elif authority == "2":
            self.ShowPage(self.CustomerPage)

        elif authority == "3":
            self.ShowPage(self.AuditorPage)

        else:
            print ("error")
