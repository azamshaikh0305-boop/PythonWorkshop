class Mobile:

    def calling(self):
        print("Mobile calling")

    def sms(self):
        print("Mobile sms")

    def games(self):
        print("Mobile games")

class iPhone(Mobile):
    def camera(self):
        print("Mobile camera")

    def music(self):
        print("Mobile music")

    def video_call(self):
        print("Mobile video call")

iPhone=iPhone()
iPhone.music()
iPhone.video_call()
iPhone.sms()
iPhone.games()
iPhone.calling()

Mobile=Mobile()
Mobile.calling()
Mobile.sms()
Mobile.games()


