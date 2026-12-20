#!/usr/bin/env python3
import pyfiglet
import qrcode
import sys

def inp():
    args = sys.argv
    text = args[1] if len(args) > 1 else input('Enter text to convert : \n')
    file = args[2] if len(args) > 2 else input('Enter filename : ') or 'qrcode.png'
    return text,file

def out(text,file):
    asc = pyfiglet.figlet_format(text)
    img = qrcode.make(asc)
    img.save(file)

if __name__ == '__main__': out(*inp())
