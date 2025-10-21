import tkinter as tk
import customtkinter as ctk
import darkdetect
import Settings
try:
    from ctypes import windll , byref , sizeof , c_int 
except:
    pass
from ImageMenus import ImageTabHolder , ImportImageFrame , ExportImagePopup
from MenuBar import MenuBar

#main application
class APP(ctk.CTk):
    def __init__(self, fg_color = None, **kwargs):
        #config
        super().__init__(fg_color, **kwargs)
        self.geometry("1200x600")
        self.minsize(1200,600)
        self.title("Photo Editor")

        #data
        self.current_image_tab_index = None
        self.themename_string_var = ctk.StringVar(value = "dark" if (darkdetect.isDark() == True) else "light")

        #menu bar data
        self.file_commands = None
        self.edit_commands = None
        self.view_commands = None
        self.customise_commands = None
        self.layer_commands = None

        #tracing
        self.themename_string_var.trace_add(mode="write",callback=self.apply_theme)

        #layout
        self.columnconfigure(0,weight = 2,uniform="a")
        self.columnconfigure(1,weight = 3,uniform="a")
        self.columnconfigure(2,weight = 2,uniform="a")
        self.rowconfigure(0,weight=1,uniform="a")
        self.rowconfigure(1,weight=30,uniform="a")

        #widgets
        self.import_image_frame = ImportImageFrame(self,self.open_image)
        self.image_tab_holder = ImageTabHolder(self,self.open_image)

        #sub menus
        #menubar
        self.innit_menu_bar_commands()
        MenuBar(self,self.file_commands,self.edit_commands,self.view_commands,self.customise_commands,self.layer_commands)

        #styling
        self.apply_theme()

        #run
        self.mainloop()

    def innit_menu_bar_commands(self):
        self.file_commands = {
            "Open" : self.image_tab_holder.prompt_new_image_tab,
            "Save_tab" : self.prompt_save_menu
        }
        self.edit_commands = {

        }
        self.view_commands = {

        }
        self.customise_commands = {
            "light_theme" : lambda: self.change_theme("light"),
            "dark_theme" : lambda: self.change_theme("dark")
        }
        self.layer_commands = {
            "add_layer" : self.image_tab_holder.add_layer_to_selected_tab,
            "remove_selected_layer" : self.image_tab_holder.remove_selected_layer_from_selected_tab
        }

    def prompt_save_menu(self):
        #get image that would be saved
        selected_image = self.image_tab_holder.get_selected_tab_image()

        #prompts the menu for saving images
        ExportImagePopup(selected_image)

    def open_image(self,path):
        #opens up an image to use as the current image
        self.import_image_frame.Hide()

        self.image_tab_holder.add_image_tab(path)
        print(path)


    def change_title_bar_color(self):
        #change color of the title bar 
        try:
            HWND = windll.user32.GetParent(self.winfo_id())
            title_bar_color = Settings.TITLE_BAR_HEX_COLORS[self.themename_string_var.get()]
            windll.dwmapi.DwmSetWindowAttribute(HWND,35,byref(c_int(title_bar_color)),sizeof(c_int))
        except:
            pass

    def change_theme(self,theme_name):
        valid_themes = ("dark","light")
        if theme_name in valid_themes:
            self.themename_string_var.set(value=theme_name)
            return
        
        print(f"invalid theme to change to: {theme_name}")


    def apply_theme(self,*args):
        #changes theme
        print(f"Changing theme to: {self.themename_string_var.get()}")
        ctk.set_appearance_mode(self.themename_string_var.get())
        self.change_title_bar_color()


#only run if this is the main script
if __name__ == "__main__":
    APP()