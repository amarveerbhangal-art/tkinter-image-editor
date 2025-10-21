#effect menus for specific image tabs such as history or layer
import customtkinter as ctk
import Settings
from CustomWidgets import ScrollableFrame , MenuTitleLabel
from LayerMenu import LayerEffectMenu

#effect menu for specific tab
class TabEffectMenu(ctk.CTkFrame):
    def __init__(self, APP : ctk.CTk , layer_updated_callback):
        super().__init__(master=APP,corner_radius=Settings.STYLING["corner-radius"])

        #layout
        self.columnconfigure((0),weight=1,uniform="a")
        self.rowconfigure((0,1),weight=1,uniform="a")

        #sub-menus
        self.layer_menu = LayerEffectMenu(self,APP,layer_updated_callback)
        HistoryEffectMenu(self)

        self.grid(column = 2 , row = 1 , sticky = "nesw" , padx = 8 ,pady = 8)

    def add_layer(self):
        self.layer_menu.add_layer()

    def deselect(self):
        #self.layer_menu.deselect()
        #hide this menu

        print(f"DESELECTED TAB MENU: {self}")
        self.layer_menu.deselect() #uses app so deselect here
        self.grid_forget()

    def select(self):
        #show this menu

        print(f"SELECTED TAB MENU: {self}")
        self.layer_menu.select() #uses app so select here
        self.grid(column = 2 , row = 1 , sticky = "nesw" , padx = 8 ,pady = 8)


    def remove_selected_layer(self):
        self.layer_menu.remove_selected_layer()

    def get_active_layer_effects_list(self):
        return self.layer_menu.get_active_layer_effects_list()

class HistoryEffectMenu(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master,corner_radius=Settings.STYLING["corner-radius"])

        #data
        self.title_label = None

        #layout
        self.columnconfigure((0),weight=1,uniform="a")
        self.rowconfigure((0),weight=1,uniform="a")
        self.rowconfigure((1),weight=5,uniform="a")

        #widgets
        self.create_widgets()

        self.grid(column = 0,row = 1,sticky = "nesw" , padx = 8 ,pady = 8)

    def create_widgets(self):
        self.title_label = MenuTitleLabel(self,"HISTORY")
        self.title_label.grid(column = 0 ,row = 0,sticky = "nesw", padx = 8 ,pady = 8)
