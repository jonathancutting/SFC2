#!/usr/bin/env python3

import os   #file system and terminal commands

def clear_console():
    if os.name == "nt":     # for Windows
        os.system("cls")
    else:                   # for Linux/Mac
        os.system("clear")