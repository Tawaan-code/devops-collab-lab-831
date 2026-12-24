APP_NAME = "DevOps Collaboration Lab"
VERSION = "1.0.0"

def get_welcome_message():
    return f"Welcome to {APP_NAME} version {VERSION}!"

if __name__ == "__main__":
    print(get_welcome_message())
