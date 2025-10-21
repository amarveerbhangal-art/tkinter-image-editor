import customtkinter as ctk
from tkinter import filedialog , PhotoImage
from PIL import Image

def import_image_prompt():
    #prompts a user to import an image and checks this image
    image_details = filedialog.askopenfile()

    #no file selected
    if not image_details:
        return

    image_path = image_details.name

    #check that file path is valid
    try:
        open(image_path)
    except:
        print(f"INVALID PATH: {image_path}")
        return

    image_extension = image_path[image_path.rfind(".") + 1:].lower() #find position of last . then remove up to dot

    supported_extensions =  ("bmp", "gif", "ico", "jpeg", "jpg", "png", "tiff", "tif", "webp", "ppm", "pgm", "pbm", "heif", "heic")

    #check file extension is supported format
    if (image_extension in supported_extensions) == False:
        #FORMAT NOT SUPPORTED ERROR
        print(f"FILE FORMAT: {image_extension} NOT SUPPORTED")
        return
    
    #check image will open with PIL
    try:
        Image.open(image_path)
    except:
        print(f"IMAGE {image_path} NOT SUPPORTED BY PIL")
        return

    #check image will open with tkinter
    try:
        PhotoImage(Image.open(image_path))
    except:
        print(f"IMAGE {image_path} NOT SUPPORTED BY TKINTER")
        return
    
    return image_path

def export_dir_prompt():
    #prompts a user to export an image to a given directory with a given name
    dir_path = filedialog.askdirectory()

    return dir_path