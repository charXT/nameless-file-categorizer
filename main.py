import os
import colorama
import shutil
import subprocess
import time
import math

colorama.init(autoreset=True)

# vvvvv subprocess.run example vvvvv
# subprocess.run(["cat", "/etc/os-release"])

# ----- variables and functions

IsDuped = False
DupeCounter = 0

DirCount = 0
FileCount = 0
LinkCount = 0

VidFormats = [".mp4",".webm",".mov",".mkv",".avi"]
ImgFormats = [".jpg",".jpeg",".png",".svg",".webp",".tiff",".bmp",".avif",".cr2",".nef",".dng"]

def FindExtension(name):
    Found = False
    length = len(name)
    char = 0
    while not Found:
        CurrentChar = name[char]
        char += 1
        if CurrentChar == ".":
            Found = True
            break
    extension = name[char:]
    return extension
            
def CheckForDupes(file, path):
    Contents = os.listdir(path)
    for i in Contents:
        if file == i:
            return True
    return False

# ----- execute once -----

print("""Welcome to my shitty file organizator :D
I hope you like the lack of functionality of this, yay!
Also I'm only doing this to practice so don't expect any support lol, though suggestions are always welcome and probably read...""" + colorama.Fore.RED + colorama.Style.BRIGHT + "PROBABLY..." + colorama.Style.RESET_ALL)

# ----- loop from here -----

while True:
    
    UserCommand = input(":")
    UserCommand = UserCommand.lower()
    CurrentDirectory = os.getcwd()
    DirectoryContents = os.listdir()

    if UserCommand == "dir":
        print(colorama.Style.BRIGHT + "\nCurrent directory: ", end="")
        print(colorama.Fore.YELLOW + f"{CurrentDirectory}\n")

    elif UserCommand == "sel":
        TempSel = input("\nType a valid path: ")
        if os.path.exists(TempSel) == True:
            os.chdir(TempSel)
        else:
            print(colorama.Fore.RED + colorama.Style.BRIGHT + "ERROR! non-existent folder!")

    elif UserCommand == "exit":
        break
    
    elif UserCommand == "ls":
        #print(DirectoryContents)
        print(colorama.Style.BRIGHT + "\n\nContents of the directory:\n\n" + colorama.Fore.BLUE + "BLUE = directory\n" + colorama.Fore.YELLOW + "YELLOW = file\n" + colorama.Fore.GREEN + "GREEN = link\n")
        for item in DirectoryContents:
            if os.path.isdir(item) == True:
                print(colorama.Fore.BLUE + f"- {item}")
                DirCount += 1
            elif os.path.isfile(item) == True:
                print(colorama.Fore.YELLOW + f"- {item}")
                FileCount += 1
            elif os.path.islink(item) == True:
                print(colorama.Fore.GREEN + f"- {item}")
                LinkCount += 1
        print("Total directories: " + colorama.Style.BRIGHT + colorama.Fore.BLUE + f"{DirCount}.\n" + colorama.Style.RESET_ALL + "Total files: " + colorama.Style.BRIGHT + colorama.Fore.YELLOW + f"{FileCount}.\n" + colorama.Style.RESET_ALL + "Total links: " + colorama.Style.BRIGHT + colorama.Fore.GREEN + f"{LinkCount}." + colorama.Style.RESET_ALL)
        DirCount = 0
        FileCount = 0
        LinkCount = 0

    elif UserCommand == "help" or UserCommand == "?":
        print(f"List of commands:\n\n· help(?):shows this text.\n· dir: shows current directory.\n· sel: selects a directory of choice (Usage: sel path)\n· exit: exits the program\n· ls: regular ls command lol (shows the current directory's contents)\n· org: organizes the files in specific directories (currently mp4, mp3, png, jpg and jpeg)")

    elif UserCommand == "org":

        

        if not os.path.exists("./videos"):
                print("making videos folder")
                os.mkdir("./videos")

        if not os.path.exists("./images"):
                print("making images folder")
                os.mkdir("./images")

        for item in DirectoryContents:
            name, ext = os.path.splitext(item)
            if os.path.isfile(item) == True:
                for format in VidFormats:
                    if ext == format and CheckForDupes(item, "./videos") == False:
                        subprocess.run(["mv", f"{item}", "./videos"])
                    elif ext == format and CheckForDupes(item, "./videos") == True:
                        IsDuped = True
                        while IsDuped == True:
                            DupeCounter += 1
                            item1 = f"{name}({DupeCounter}){ext}"
                            if CheckForDupes(item1, "./videos") == False:
                                subprocess.run(["mv", f"{item}", f"./videos/{item1}"])
                                DupeCounter = 0
                                break

        for item in DirectoryContents:
            name, ext = os.path.splitext(item)
            if os.path.isfile(item) == True:
                for format in ImgFormats:
                    if ext == format and CheckForDupes(item, "./images") == False:
                        subprocess.run(["mv", f"{item}", "./images"])
                    elif ext == format and CheckForDupes(item, "./images") == True:
                        IsDuped = True
                        while IsDuped == True:
                            DupeCounter += 1
                            item1 = f"{name}({DupeCounter}){ext}"
                            if CheckForDupes(item1, "./images") == False:
                                subprocess.run(["mv", f"{item}", f"./images/{item1}"])
                                DupeCounter = 0
                                break

    elif UserCommand == "secret":
        print(colorama.Fore.YELLOW + colorama.Style.BRIGHT + "♥ UNDERTALE YELLOW ♥")
    
    else:
        print(colorama.Fore.RED + colorama.Style.BRIGHT + "\nUnknown command.\n")
