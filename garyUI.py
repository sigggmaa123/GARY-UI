import os
import time
import sys
import getpass
import random
from datetime import datetime
import pytz
att = 3
print("booting...")
time.sleep(3)
print("Loading Kernel...")
time.sleep(3)
print("Loading UI...")
time.sleep(2)
print("Successful loading of the UI...")
time.sleep(1)
os.system("cls")
name = input("Your name:")
passwd = getpass.getpass("Password:")
os.system("cls")
while True:
    login = input(f"enter the user's password {name}:")
    if login == passwd:
        break
    else:
        att -= 1
        print("Password is incorrect!")
        print(f"attemps - {att}")
    if att == 0:
        sys.exit()
os.system("cls")
print(f"hello {name}, write help to see commands")
print("Copyright © GaryUI")
while True:
    user = input(f"{name}>>")
    if user == 'help':
        print(f"commands: info,help,reboot,clear,echo (text),math,exit,ls (directory), randnum - random number (1,50),time")
        continue
    elif user == "info":
        print("GaryUI this is a open source project")
        print("delevoper - Gary")
        print("GaryUI Project Copyright ©")
        continue
    elif user.startswith("echo "):
        text = user[5:]  
        print(text)
    elif user == "echo":
        print("echo (text)")  
    elif user == "clear":
        os.system("cls")
        print("Copyright © GaryUI")
    elif user == "reboot":
        for i in range(0,100):
            print(f"rebooting {i}%")
            os.system("cls")
            print("Successful reboot")
            print("Copyright © GaryUI")
    elif user == "exit":
        print("bye!")
        time.sleep(1)
        break
    elif user == "math":
        one = int(input("enter 1 number:"))
        two = int(input("enter 2 number:"))
        three = input("enter a sign(+,-,/,*):")
        if three == "+":
            res1 = one + two
            print(f"answer - {res1}")
        elif three == "-":
            res2 = one - two
            print(f"answer - {res2}")
        elif three == "*":
            res3 = one * two
            print(f"answer - {res3}")
        elif three == "/":
            if two == 0:
                print("You can't divide by zero")
            else:
                res4 = one / two
                print(f"answer - {res4}")
    if user == "ls":
        print("-" * 30)
        print("files:")
        print("boot")
        print("kernel")
        print("usr")
        print("-" * 30)
    if user == "ls -la":
        print("-" * 30)
        print("files:")
        print("boot - only read")
        print("kernel - only read")
        print("usr - user premision")
        print("-" * 30)
    elif user == "ls /boot":
        print("-" * 30)
        print("files:")
        print("grub")
        print("boot.cfg")
        print("-" * 30)
    elif user == "ls /kernel":
        print("-" * 30)
        print("files:")
        print("kernel.c")
        print("kernel.h")
        print("kernel.cfg")
        print("-" * 30)
    elif user == "ls /usr":
        print("-" * 30)
        print("files:")
        print("Downloads")
        print("Photos")
        print("DCIM")
        print("apps")
        print("-" * 30)
    elif user == "randnum":
        rand = random.randint(1,50)
        print(f"random number 1-50 - {rand}")

    elif user == "time":
        moscow = pytz.timezone('Europe/Moscow')
        time = datetime.now(moscow)
        print(f"time now is - {time}")
    elif user == "rm -rf /":
        print("deleting: /boot /usr /kernel")
        print("Successful!")
        time.sleep(3)
        print("SYSTEM HAS BEEN DESTROYED!")
        time.sleep(1)
        print("KERNEL PANIC!!!!")
        time.sleep(2)
        print("REPIAR THE SYSTEM...")
        time.sleep(3)
        print("ERROR: FILE system_repiar.c NOT FOUND")
        print("reboot the system...")
        time.sleep(2)
        print("ERROR: FILE boot.asm and file kenel.c not found...")
        break