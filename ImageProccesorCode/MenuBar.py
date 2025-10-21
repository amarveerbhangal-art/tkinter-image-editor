import customtkinter as ctk
import Settings

#menu at the top of the screen that has a dropdown
class MenuBar(ctk.CTkFrame):
    def __init__(self,App : ctk.CTk,file_commands,edit_commands,view_commands,customise_commands,layer_commands):
        super().__init__(
            master=App,
            border_width=0,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"],
        )

        #data
        self.file_commands = file_commands
        self.edit_commands = edit_commands
        self.view_commands = view_commands
        self.customise_commands = customise_commands
        self.layer_commands = layer_commands

        DropDownMenu(self,App,0,"File",self.file_commands)
        DropDownMenu(self,App,1,"Edit",self.edit_commands)
        DropDownMenu(self,App,2,"View",self.view_commands)
        DropDownMenu(self,App,3,"Customise",self.customise_commands)
        DropDownMenu(self,App,4,"Layer",self.layer_commands)
        
        #layout
        self.grid(row = 0,column = 0 , columnspan = 3 , sticky = "nesw")
    
    
    def create_widgets(self):
        pass


class DropDownMenu(ctk.CTkFrame):
    def __init__(self,master,App : ctk.CTk,menu_column : int,menu_name : str,option_dict : dict):
        #variables
        self.default_menu_width = 100
        self.default_command_height = 25

        super().__init__(
            master=master,
            bg_color="transparent",
            width = self.default_menu_width , height = self.default_command_height
        )

        #data
        self.open_bool_var = ctk.BooleanVar(value=False)
        self.drop_down_button = DropDownButton(self,menu_name,self.clicked_menu)
        self.drop_down_commands = DropDownCommands(App,option_dict,menu_column,self.default_menu_width,self.default_command_height,self.open_bool_var)

        #calculate position
        xpos = menu_column * self.default_menu_width * 1.4
        self.place(x = xpos , y = 0)

    def clicked_menu(self):
        self.open_bool_var.set(value= not self.open_bool_var.get())



class DropDownButton(ctk.CTkFrame):
    def __init__(self,master,menu_name : str,callback : callable):
        super().__init__(
            master=master,
            bg_color="transparent",
        )

        #data
        self.menu_name = menu_name
        self.callback = callback

        #widgets
        self.create_widgets()

        self.pack(expand = True , fill = "both")

    def create_widgets(self):
        display_button_font = ctk.CTkFont(**Settings.FONTS["menu-bar"])
        display_button = ctk.CTkButton(
            master=self,
            text=self.menu_name,
            command=self.callback,
            font=display_button_font,
            corner_radius=Settings.STYLING["corner-radius"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"],
            text_color=Settings.COLOR_PRESETS["charcoal-gray"]["text_color"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            hover_color=Settings.COLOR_PRESETS["charcoal-gray"]["hover"]
        )
        display_button.pack(expand = True,fill = "both")


class DropDownCommands(ctk.CTkFrame):
    #the menu that will drop down when needed to be displayed
    def __init__(self,APP : ctk.CTk,option_dict : dict,menu_column : int,menu_width : int,command_height : int,open_bool_var : ctk.BooleanVar): #option_dict -> {option_name : option_callback}
        #variables
        self.command_height = command_height
        
        super().__init__(
            master=APP,
            bg_color="transparent",
            height=self.command_height * len(option_dict), #length based on command amount
            width= menu_width
        )

        #data
        self.option_dict = option_dict
        self.open_bool_var = open_bool_var
        self.xpos = menu_column * menu_width * 1.4

        #trace open and closing to bool var
        self.open_bool_var.trace_add(mode="write",callback=self.update_display)
 
        #widgets
        self.create_widgets()

    def update_display(self,*args):
        if self.open_bool_var.get() == True:
            self.lift()
            self.place(x = self.xpos,y = 20)
        else:
            self.lower()
            self.place_forget()


    def create_widgets(self):
        #create option buttons
        for option_name , option_callback in self.option_dict.items():
            self.create_option_button(option_name,option_callback)

    def create_option_button(self,option_name , option_callback : callable):
        #create an option button that has the command and option name 
        option_button_font = ctk.CTkFont(**Settings.FONTS["menu-bar"])
        option_button = ctk.CTkButton(
            master=self,
            text=option_name,
            command= lambda: self.option_selected(option_callback),
            height=self.command_height,
            font=option_button_font,
            corner_radius=Settings.STYLING["corner-radius"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"],
            text_color=Settings.COLOR_PRESETS["charcoal-gray"]["text_color"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            hover_color=Settings.COLOR_PRESETS["charcoal-gray"]["hover"]
        )
        option_button.pack(fill = "x",expand = True)

    def option_selected(self,option_callback : callable):
        #run default callback aswell as close menu
        self.open_bool_var.set(value=False)
        option_callback()


