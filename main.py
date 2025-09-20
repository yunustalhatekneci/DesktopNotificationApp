import time
from plyer import notification

if __name__ == "__main__":

    notification.notify(
        title = "TEBRİKLER",
        message = "İLK UYGULAMANI YAPTIN",

        timeout = 2
    )
    time.sleep(5)
