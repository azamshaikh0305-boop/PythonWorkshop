from wsgiref.util import application_uri


class Application:
    def __init__(self,applicatiom_name,category,company,app_size,no_of_users,ratings):
        self.applicatiom_name=applicatiom_name
        self.category=category
        self.company=company
        self.app_size=app_size
        self.no_of_users=no_of_users
        self.ratings=ratings

    def signup(self):
        print(f"signup done,{self.applicatiom_name}")
    def login(self):
        print(f"login done,{self.applicatiom_name}")
    def logout(self):
        print("logout done")
    def info(self):
        print(self.applicatiom_name,"\n",self.category,"\n",self.company,"\n",self.app_size,"\n",self.no_of_users,"\n",self.ratings)
app1=Application("Instagram","SocialMedia","Meta",14.4,144, 4)
app2=Application("Face Book","SocialMedia","Meta",14.4,14,3)
app3=Application("WhatsApp","Chating","Meta",14.4,44,1)
app1.signup()
app1.login()
app1.logout()
app1.info()


