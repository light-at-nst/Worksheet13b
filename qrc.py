import qrcode

img = qrcode.make("https://github.com/light-at-nst/Worksheet13b")
img.save("RepoLink.png") # type: ignore
