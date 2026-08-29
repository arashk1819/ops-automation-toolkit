import os, socket, platform, shutil
from datetime import datetime
from pathlib import Path

hostname = socket.gethostname()

operating_system = platform.system()

python_version = platform.python_version()

cpu_count = os.cpu_count()

current_directory = Path.cwd()

path = "/"
disk_info = shutil.disk_usage(path)

now = datetime.now()
current_date_time = now.strftime("%B %d %Y @ %H:%M:%S") 

print(f"Your device Host Name is {hostname}")
print(f"Your device Operating System is {operating_system}")
print(f"Your device current Python Version is {python_version}")
print(f"The CPU Count on this device is: {cpu_count}")
print(f"Your current Directory path is: {current_directory}")
print(f"Here's the Disk Usage Info: {disk_info}")
print(f"Current Date and Time: {current_date_time}")

#import os, platform, socket, shutil
#from datetime import datetime
#from pathlib import Path

#now = datetime.now()

#print(f"The name of this device is {socket.gethostname()}. It's running on a {platform.system()} operating system. The CPU on this device has {os.cpu_count()} cores.\n")
#print(f"The current Python version on this device is {platform.python_version()} and the current directory path is {Path.cwd()}\n")
#print(f"The current disk usage info: {shutil.disk_usage("/")}\n")
#print(f"Current date and time: {now.strftime("%B %d, %Y @ %H:%M:%S")}\n")

