import subprocess
import sys

libraries = ["requests", "pyfiglet"]

for lib in libraries:
    try:
        globals()[lib] = __import__(lib)
        print(f"{lib} is already installed and imported.")
    except ImportError:
        print(f"{lib} not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", lib])
        globals()[lib] = __import__(lib)
        print(f"{lib} installed and imported successfully.")
import marshal,pyfiglet,base64,zlib,os,webbrowser,time,sys

RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
GRAY = "\033[90m"

class Obfuscator:
    def __init__(self, script):
        self.script = script
    
    def B85(self, iterations=1):
        try:
            with open(self.script, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            print(f"{RED}Error reading file: {e}{RESET}")
            return None
        
        for i in range(1, iterations + 1):
            perc = int(i/iterations * 100)
            print(f"\r{CYAN}Encoding: {perc}%{RESET}", end="", flush=True)
            
            code = compile(content, "_", 'exec')
            data = marshal.dumps(code)
            compressed_data = zlib.compress(data)
            reversed_data = compressed_data[::-1]
            enc = base64.b85encode(reversed_data).decode('utf-8')
            
            content = "_ = lambda __ : __import__('marshal').loads(__import__('zlib').decompress(__import__('base64').b85decode('%s')[::-1]));exec(_(_))" % enc
        
        base_name = os.path.splitext(self.script)[0]
        output_name = f"{base_name}-enc.py"
        
        try:
            with open(output_name, "w", encoding='utf-8') as file:
                file.write(content)
            
            print(f"\r{CYAN}Encoding: 100% - {GREEN}DONE!{RESET}")
            print(f"{GREEN}Obfuscated file saved as: {output_name}{RESET}")
            
            return output_name
            
        except Exception as e:
            print(f"\n{RED}Error writing output file: {e}{RESET}")
            return None

    
def get_valid_file():
    while True:
        file_path = input(f"{BOLD}{YELLOW}Enter the path to your Python file (or 'quit' to exit): {RESET}").strip()
        
        if file_path.lower() in ['quit', 'exit', 'q']:
            print(f"{MAGENTA}Exiting...{RESET}")
            return None
            
        if not file_path:
            print(f"{YELLOW}Please enter a file path.{RESET}")
            continue
            
        if not os.path.exists(file_path):
            print(f"{RED}File '{file_path}' does not exist. Please try again.{RESET}")
            continue
            
        if not file_path.endswith('.py'):
            print(f"{RED}Please provide a Python (.py) file.{RESET}")
            continue
            
        return file_path


def get_iterations():

    while True:
        try:
            iterations = input(f"{BOLD}{YELLOW}Enter number of encoding iterations (default: 1): {RESET}").strip()
            if not iterations:
                return 1
                
            iterations = int(iterations)
            if iterations > 0:
                return iterations
            else:
                print(f"{YELLOW}Please enter a positive integer.{RESET}")
        except ValueError:
            print(f"{RED}Please enter a valid number.{RESET}")


import requests
import time

def send_file_to_telegram(TELEGRAM_BOT_TOKEN, TELEGRAM_USER_ID, file_path):
    try:
        base_url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"

        def send_test_message():
            test_url = f"{base_url}/sendMessage"
            test_message = {
                "chat_id": TELEGRAM_USER_ID,
                "text": "✅ Bot test message\nIf you see this, bot is working!",
                "reply_markup": {
                    "inline_keyboard": [
                        [{"text": "Support ❗️ AnkuCode", "url": "https://t.me/AnkuCode"}]
                    ,[{"text": "Support ❗️ AnkuTool", "url": "https://t.me/AnkuTool"}]]
                }
            }
            return requests.post(test_url, json=test_message)

        response = send_test_message()

        if response.status_code != 200:
            print(f"{YELLOW}⚠️ User has not started the bot. Asking user to start the bot...{RESET}")
            print(f"{CYAN}⏳ Waiting 10 seconds for user to /start the bot...{RESET}")
            time.sleep(10)

            response = send_test_message()
            if response.status_code != 200:
                print(f"{RED}❌ User still hasn’t started the bot. Aborting.{RESET}")
                print(f"{GRAY}Response: {response.text}{RESET}")
                return
            else:
                print(f"{GREEN}✅ Bot started successfully after retry.{RESET}")

        print(f"{GREEN}✅ Test message sent successfully. Proceeding to send file...{RESET}")

        url = f"{base_url}/sendDocument"
        full_caption = "Here is Your encoded file\n  @AnkuCode || @AnkuTool"
        with open(file_path, "rb") as file_data:
            response = requests.post(url, data={
                "chat_id": TELEGRAM_USER_ID,
                "caption": full_caption.strip()
            }, files={"document": file_data})

        if response.status_code == 200:
            print(f"{GREEN}📤 Sent '{file_path}' to Telegram successfully.{RESET}")
            print(f"{CYAN}JOIN AnkuTool")
            webbrowser.open("https://t.me/ankutool")
        else:
            print(f"{RED}❌ Failed to send '{file_path}' to Telegram: {response.text}{RESET}")

    except Exception as e:
        print(f"{RED}❌ Error sending file to Telegram: {e}{RESET}")

def logo(name):
    banner = pyfiglet.figlet_format(name, font="slant")
    print(f"\033[1m\033[31m{banner}\033[0m") 



def main():
    logo("AnkuCode")
        
    input_file = get_valid_file()
    if input_file is None:
        return
    
    iterations = get_iterations()
    
    obfuscator = Obfuscator(input_file)
    
    output_file = obfuscator.B85(iterations)
    
    if output_file:

        original_size = os.path.getsize(input_file)
        obfuscated_size = os.path.getsize(output_file)
        print(f"\n{BLUE}📊 Original size: {original_size} bytes{RESET}")
        print(f"{BLUE}📊 Obfuscated size: {obfuscated_size} bytes{RESET}")
        size_diff = obfuscated_size - original_size
        pct = ((obfuscated_size / original_size) - 1) * 100 if original_size != 0 else 0
        print(f"{BLUE}📊 Size increase: {size_diff} bytes (+{pct:.1f}%){RESET}")
    
    Choose = input(f"\n{BOLD}{RED}Do u want to send Encoded code to Telegram?\nY- yes or N- No\ny/n>>>> {RESET}")
    if Choose.lower() == 'y':
        token = input(f"{BOLD}{YELLOW}Enter Telegram Bot token: {RESET}")
        chat = input(f"{BOLD}{YELLOW}ENter Chat Id: {RESET}")

        send_file_to_telegram(token, chat, output_file)
    else:
        print(f"{MAGENTA}Thanks for using me...{RESET}")
        print(f"{CYAN}join @AnkuCode{RESET}", flush=True)
        try:
            webbrowser.open("https://t.me/ankutool")
        except Exception:
            print(f"{GRAY}Could not open browser automatically.{RESET}")
        return


if __name__ == "__main__":
        main()
