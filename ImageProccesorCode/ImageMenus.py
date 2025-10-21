import PIL.Image
import PIL.ImageEnhance
import PIL.ImageFilter
import PIL.ImageOps
import PIL.ImageTk
import customtkinter as ctk
from tkinter import Canvas
from TabEffectMenu import TabEffectMenu
from FileMethods import import_image_prompt , export_dir_prompt
from CustomWidgets import TitleLabel
import Settings
import PIL

#tab view doesnt have a good way to detect when tabs are clicked so overwride it
class CustomTabview(ctk.CTkTabview):
    def __init__(self, *args, tab_change_callback = None, **kwargs):
        super().__init__(*args, **kwargs)
        self.tab_change_callback = tab_change_callback

        self.default_monitor_time = 100

        self.last_selected_tab = self.get()

        #monitor for tab changes as ctk has no events for this
        self.monitor_tab_changes_loop()

    def monitor_tab_changes_loop(self):
        current_tab = self.get()
        if current_tab != self.last_selected_tab:
            self.last_selected_tab = current_tab

            if self.tab_change_callback:  # Trigger the callback
                self.tab_change_callback()

        #loop over again
        self.after(self.default_monitor_time,self.monitor_tab_changes_loop)
            

    def set(self, name):
        super().set(name)  # Call the original set method
        if self.tab_change_callback:  # Trigger the callback
            self.tab_change_callback()

#when user wants to save their image
class ExportImagePopup(ctk.CTkToplevel):
    def __init__(self,image):
        super().__init__(fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"])
        self.title("Save Image")
        self.geometry("300x300")
        self.minsize(300,300)

        #layout
        self.columnconfigure(0,weight=1,uniform="a")
        self.rowconfigure((0,1,2,3),weight=1,uniform="a")

        #data
        self.image = image
        self.full_save_path = None

        self.valid_file_extensions = ("bmp", "gif", "ico", "jpeg", "jpg", "png", "tiff", "tif", "webp", "ppm", "pgm", "pbm", "heif", "heic")

        self.file_extension_string_var = ctk.StringVar(value=self.valid_file_extensions[4])
        self.dir_path_string_var = ctk.StringVar(value="")
        self.file_name_string_var = ctk.StringVar(value="")

        self.file_name_entry_string_var = ctk.StringVar(value="")

        #widget data
        self.path_frame = None
        self.path_prompt_button = None
        self.path_label = None

        self.name_frame = None
        self.name_label = None
        self.name_entry = None

        self.extension_frame = None
        self.extension_label = None
        self.extension_dropdown = None

        self.save_frame = None
        self.save_label = None
        self.save_button = None

        #validation tracing
        self.file_name_entry_string_var.trace_add(mode="write",callback=self.validate_entry_var_trace)

        #display tracing
        self.file_extension_string_var.trace_add(mode="write",callback=self.update_full_save_path)
        self.dir_path_string_var.trace_add(mode="write",callback=self.update_full_save_path)
        self.file_name_string_var.trace_add(mode="write",callback=self.update_full_save_path)

        #widgets
        self.create_widgets()

    def validate_entry_var_trace(self,*args):
        #validates users input to see if we can change name var based on it
        entry_value = self.file_name_entry_string_var.get()

        entry_value_string = None
        try:
            entry_value_string = str(entry_value)
        except:
            print(f"name {entry_value} cant be converted to string")
            return
        
        self.file_name_string_var.set(value=entry_value_string) #set name as this string

    def path_prompt_button_command(self):
        #when user clicks path button ask for a directory
        dir_path = export_dir_prompt()

        if dir_path != None:
            self.dir_path_string_var.set(value=str(dir_path))

    def create_widgets(self):
        #path frame
        self.path_frame = ctk.CTkFrame(
            master=self,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"]
        )

        #layout
        self.path_frame.columnconfigure(0,weight=1,uniform="b")
        self.path_frame.rowconfigure((0,1),weight=1,uniform="b")

        self.path_label = ctk.CTkLabel(
            master=self.path_frame,
            textvariable = self.dir_path_string_var
        )
        self.path_label.grid(column = 0 ,row = 0 ,sticky = "nesw",padx = 8 ,pady =8)

        self.path_prompt_button = ctk.CTkButton(
            master=self.path_frame,
            text="Select Folder",
            command= self.path_prompt_button_command
        )
        self.path_prompt_button.grid(column = 0 ,row = 1 ,sticky = "nesw",padx = 8 ,pady =8)

        self.path_frame.grid(column = 0 , row = 0 ,sticky = "nesw" , padx = 8)

        #name frame
        self.name_frame = ctk.CTkFrame(
            master=self,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"]
        )

        #layout
        self.name_frame.columnconfigure(0,weight=1,uniform="c")
        self.name_frame.columnconfigure(1,weight=2,uniform="c")
        self.name_frame.rowconfigure(0,weight=1,uniform="c")

        self.name_label = ctk.CTkLabel(
            master=self.name_frame,
            text="Name:"
        )
        self.name_label.grid(column = 0,row = 0,sticky = "nesw",padx = 8 ,pady =8)

        self.name_entry = ctk.CTkEntry(
            master=self.name_frame,
            corner_radius=Settings.STYLING["corner-radius"],
            textvariable=self.file_name_entry_string_var
        )
        self.name_entry.grid(column = 1,row = 0,sticky = "we",padx = 8 ,pady =8)

        self.name_frame.grid(column = 0 , row = 1 ,sticky = "nesw" , padx = 8)

        #extension frame
        self.extension_frame = ctk.CTkFrame(
            master=self,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"]
        )

        #layout
        self.extension_frame.columnconfigure(0,weight=1,uniform="d")
        self.extension_frame.rowconfigure((0,1),weight=1,uniform="d")

        self.extension_label = ctk.CTkLabel(
            master=self.extension_frame,
            text="Extension:"
        )
        self.extension_label.grid(column = 0,row=0,sticky = "nesw",padx = 8,pady = 8)

        self.extension_dropdown = ctk.CTkOptionMenu(
            master=self.extension_frame,
            values = self.valid_file_extensions,
            variable= self.file_extension_string_var
        )
        self.extension_dropdown.grid(column = 0,row=1,sticky = "nesw",padx = 8,pady = 8)

        self.extension_frame.grid(column = 0 , row = 2 ,sticky = "nesw" , padx = 8)

        #save frame
        self.save_frame = ctk.CTkFrame(
            master=self,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"]
        )

        #layout
        self.save_frame.columnconfigure(0,weight=1,uniform="b")
        self.save_frame.rowconfigure((0,1),weight=1,uniform="b")

        self.save_label = ctk.CTkLabel(
            master=self.save_frame,
            text="FULL PATH HERE"
        )
        self.save_label.grid(column = 0 ,row = 0 ,sticky = "nesw",padx = 8 ,pady =8)

        self.save_button = ctk.CTkButton(
            master=self.save_frame,
            text="SAVE",
            command=self.save_image
        )
        self.save_button.grid(column = 0 ,row = 1 ,sticky = "nesw",padx = 8 ,pady =8)

        self.save_frame.grid(column = 0 , row = 3 ,sticky = "nesw" , padx = 8)
    
    def update_full_save_path(self,*args):
        file_extension = self.file_extension_string_var.get()
        dir_path = self.dir_path_string_var.get()
        file_name = self.file_name_string_var.get()
        
        self.full_save_path = f"{dir_path}/{file_name}.{file_extension}"

        self.update_display()

    def save_image(self):
        self.image.save(self.full_save_path)

    def update_display(self):
        self.save_label.configure(text = self.full_save_path)


#menu when user has not yet imported an image
class ImportImageFrame(ctk.CTkFrame):
    def __init__(self, master , import_callback):
        super().__init__(
            master = master,
            border_width=1,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"]
        )

        #data
        self.import_callback = import_callback

        #widgets
        self.create_widgets()

        self.grid(row = 1 , column = 1 , sticky = "nesw" , pady = 20 , padx = 20)

    def create_widgets(self):
        title_label = TitleLabel(self,"IMAGE EDITOR")
        title_label.place(relx = 0.5 ,rely = 0.1, anchor = "center")

        import_image = PIL.Image.open(r"Images\185023_imac_computer_icon.png")
        import_image_ctk = ctk.CTkImage(
            light_image=import_image,
            dark_image=import_image
        )
        import_font = ctk.CTkFont(**Settings.FONTS["button"])
        import_button = ctk.CTkButton(
            master=self,
            text="Import Image",
            fg_color=Settings.COLOR_PRESETS["slate-gray"]["fg_color"],
            text_color=Settings.COLOR_PRESETS["slate-gray"]["text_color"],
            border_color=Settings.COLOR_PRESETS["slate-gray"]["border_color"],
            hover_color=Settings.COLOR_PRESETS["slate-gray"]["hover"],
            command = self.import_button_command,
            font=import_font,
            image=import_image_ctk
        )
        import_button.place(relx = 0.5 ,rely = 0.2, anchor = "center")

    def import_button_command(self):
        image_path = import_image_prompt()

        #no image path -> dont activate callback
        if not image_path:
            return
        
        self.import_callback(image_path)

    def Hide(self):
        #Hides Import Menu when needed
        self.grid_forget()

#holds tabs of menus that are to be displayed
class ImageTabHolder(ctk.CTkFrame):
    def __init__(self, APP : ctk.CTk,import_callback):
        super().__init__(master = APP,bg_color="transparent")

        #data
        self.APP = APP
        self.import_callback = import_callback
        self.image_tab_info_dict = {} #used to store details about the opened tabs
        self.selected_tab_identifier = None #make tab selection system so that we can use selected tab from main

        #widget data
        self.image_tab_view : ctk.CTkTabview= None
        
        #widgets
        self.create_widgets()

        #display
        self.update_display()

    def get_selected_tab_image(self):
        selected_tab_info = self.image_tab_info_dict[self.selected_tab_identifier]
        selected_tab_object : ImageTab = selected_tab_info["object"]

        return selected_tab_object.get_image()

    def add_layer_to_selected_tab(self):
        #adds a layer to the selected tab
        if self.selected_tab_identifier == None:
            print(f"no tab selected")
            return
        
        selected_tab_info = self.image_tab_info_dict[self.selected_tab_identifier]
        selected_tab_object : ImageTab = selected_tab_info["object"]

        selected_tab_object.add_layer()

    def remove_selected_layer_from_selected_tab(self):
        if self.selected_tab_identifier == None:
            print(f"no tab selected")
            return
        
        selected_tab_info = self.image_tab_info_dict[self.selected_tab_identifier]
        selected_tab_object : ImageTab = selected_tab_info["object"]

        selected_tab_object.remove_selected_layer()

    def create_tab_identifier(self,path : str):
        #creates a unique identifier for tabs
        image_tab_name = path[path.rfind("/") + 1:]
        image_tab_identifier =  f"{image_tab_name}:{len(self.image_tab_info_dict)}"
        return image_tab_identifier

    def create_widgets(self):
        self.image_tab_view = CustomTabview(master=self,tab_change_callback=self.select_clicked_tab)
        self.image_tab_view.pack(fill = "both",expand = True)

    #TO WORK ON
    def remove_image_tab(self,identifier : str):
        #removes an image tab when given an identifier 
        if identifier in self.image_tab_info_dict:
            #vars
            image_tab_object = self.image_tab_info_dict[identifier]["object"]
            del self.image_tab_info_dict[identifier] #remove entry

    def create_tab(self,tab_identifier,path : str):
         #create tab
        self.image_tab_view.add(name=tab_identifier)

        #create object
        image_tab_object = ImageTab(self.image_tab_view.tab(name=tab_identifier),self.APP,path,tab_identifier)
        
        #log created object
        self.image_tab_info_dict[tab_identifier]["object"] = image_tab_object

        #change selected tab when a new tab is created
        self.image_tab_view.set(tab_identifier)


    def select_clicked_tab(self):
        tab_identifier = self.image_tab_view.get()
        print(f"SELECTED {tab_identifier}")
        #select a layer to be current layer
        #error check
        if tab_identifier not in self.image_tab_info_dict:
            print(f"tab with identifer: {tab_identifier} doesnt exist")
            return
        
        #deselect past selected layer
        if self.selected_tab_identifier != None:
            selected_tab_info = self.image_tab_info_dict[self.selected_tab_identifier]
            selected_tab_object : ImageTab = selected_tab_info["object"]
            print(f"DESELECTED TAB: {self.selected_tab_identifier}")
            selected_tab_object.deselect()
        
        #set layer as selected layer
        tab_info = self.image_tab_info_dict[tab_identifier]
        tab_object : ImageTab = tab_info["object"]
        tab_object.select()
        self.selected_tab_identifier = tab_identifier

    def update_display(self):
        #display this menu when atleast 1 image path is loaded
        if len(self.image_tab_info_dict) > 0:
            self.grid(row = 1,column = 1,sticky = "nesw")
        else:
            self.grid_forget()

        #create image tab objects that are loaded based on logged info
        for image_tab_identifier , image_tab_info in self.image_tab_info_dict.items():
                #variables
                image_tab_path = image_tab_info["path"]
                image_tab_object = image_tab_info["object"]

                #create object if not already made
                if image_tab_object == None:
                    self.create_tab(image_tab_identifier,image_tab_path)
                   
    def add_image_tab(self,path : str):
        #make unique identifier for the tab
        image_tab_identifier =  self.create_tab_identifier(path)

        #if an instance for this image tab doesnt already exist make it
        if image_tab_identifier not in self.image_tab_info_dict:
            self.image_tab_info_dict[image_tab_identifier] = {"path" : path,"object" : None}
        
        #update the display
        self.update_display()

    def prompt_new_image_tab(self):
        image_path = import_image_prompt()

        #no image path -> dont activate callback
        if not image_path:
            return
        
        self.import_callback(image_path)


class ImageOutput(ctk.CTkFrame):
    def __init__(self, master , path):
        super().__init__(master = master)
        
        #data
        self.path = path
        self.original_image = None
        self.image = None #image with effects applied
        self.image_tk = None #images have to be handled in global scope

        #widget data
        self.image_canvas = None

        #canvas data
        self.image_display_mode = "fit"
        self.image_width = 0
        self.image_height = 0
        self.canvas_width = 0
        self.canvas_height = 0
        self.canvas_ratio = 0
        self.image_ratio = 0

        #widgets
        self.create_widgets()

        #load image
        self.load_image()

        #resize event
        self.image_canvas.bind("<Configure>",self.resize_image)

        self.pack(expand = True,fill = "both")

    def get_image(self):
        return self.image

    def load_image(self):
        self.original_image = PIL.Image.open(self.path)
        self.image = self.original_image
        self.image_ratio = self.image.size[0]/self.image.size[1]

    def resize_image(self,event):
        print(event)
        self.canvas_width = event.width
        self.canvas_height = event.height

        self.canvas_ratio = self.canvas_width / self.canvas_height

        #resize
        if self.canvas_ratio > self.image_ratio: #canvas wider than image -> strech touch top bottom
            self.image_height = self.canvas_height
            self.image_width = int(self.image_height * self.image_ratio)
        else: #canvas taller than image -> strech touch left right
            self.image_width = self.canvas_width
            self.image_height = int(self.image_width / self.image_ratio)

        #place image with updated dimensions
        self.place_image()

    def place_image(self):
        #updates display with image var and current dimensions
        image_posx = self.canvas_width/2
        image_posy = self.canvas_height/2
        resized_image = self.image.resize((self.image_width,self.image_height))
        self.image_tk = PIL.ImageTk.PhotoImage(resized_image)
        #remove past image from image canvas and place updated image
        self.image_canvas.delete("all")
        self.image_canvas.create_image(image_posx,image_posy,image = self.image_tk)

    def create_widgets(self):
        print("IMAGE CANVAS")
        self.image_canvas = Canvas(master=self,bg = Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"][0],borderwidth=0,highlightthickness=0)
        self.image_canvas.pack(fill="both",expand=True)

    def apply_layer_effect_dict(self,layer_effect_dict):
        #applies layer effects of a layer dict

        #apply all settings save resources by checking if any change was made

        #rotate
        rotation_value = layer_effect_dict["rotate"]
        default_rotation_value  = Settings.DEFAULT_POS_VARS["ROTATE_DEFAULT"]
        if rotation_value != default_rotation_value:
            self.image = self.image.rotate(rotation_value) 

        #zoom
        zoom_value = layer_effect_dict["zoom"]
        default_zoom_value = Settings.DEFAULT_POS_VARS["ZOOM_DEFAULT"]
        if zoom_value != default_zoom_value:
            self.image = PIL.ImageOps.crop(image=self.image,border=zoom_value)

        #flip string var
        flip_value = layer_effect_dict["flip"]
        if flip_value == "X":
            self.image = PIL.ImageOps.mirror(self.image)
        if flip_value == "Y":
           self.image = PIL.ImageOps.flip(self.image)
        if flip_value == "Both":
            self.image = PIL.ImageOps.flip(self.image)
            self.image = PIL.ImageOps.mirror(self.image)

        #brightness
        brightness_value = layer_effect_dict["brightness"]
        default_brightness_value = Settings.DEFAULT_COLOR_VARS["BRIGHTNESS_DEFAULT"]
        if brightness_value != default_brightness_value:
            brightness_enhancer = PIL.ImageEnhance.Brightness(self.image)
            self.image = brightness_enhancer.enhance(brightness_value)
        
        #vibrance
        vibrance_value = layer_effect_dict["vibrance"]
        default_vibrance_value = Settings.DEFAULT_COLOR_VARS["VIBRANCE_DEFAULT"]
        if vibrance_value != default_vibrance_value:
            vibrance_enhancer = PIL.ImageEnhance.Color(self.image)
            self.image = vibrance_enhancer.enhance(vibrance_value)

        #grayscale and inver
        if layer_effect_dict["grayscale"] == True:
            self.image = PIL.ImageOps.grayscale(self.image)
        if layer_effect_dict["invert"] == True:
            self.image = PIL.ImageOps.invert(self.image)

        #blur and contrast
        blur_value = layer_effect_dict["blur"]
        default_blur_value = Settings.DEFAULT_EFFECT_VARS["BLUR_DEFAULT"]
        if blur_value != default_blur_value:
            self.image = self.image.filter(PIL.ImageFilter.GaussianBlur(blur_value))
        contrast_value = layer_effect_dict["contrast"]
        default_contrast_value = Settings.DEFAULT_EFFECT_VARS["CONTRAST_DEFAULT"]
        if contrast_value != default_contrast_value:
            self.image = self.image.filter(PIL.ImageFilter.UnsharpMask(contrast_value))
        
        #effects use a match case for each outcome
        match layer_effect_dict["effect"]:
            case "Emboss": #if emboss is the current value
                self.image = self.image.filter(PIL.ImageFilter.EMBOSS)
            case "FindEdges": #if emboss is the current value
                self.image = self.image.filter(PIL.ImageFilter.FIND_EDGES)
            case "Contour": #if emboss is the current value
                self.image = self.image.filter(PIL.ImageFilter.CONTOUR)
            case "EdgeEnhance": #if emboss is the current value
                self.image = self.image.filter(PIL.ImageFilter.EDGE_ENHANCE)


    def apply_layer_effects_list(self,layer_effects_list):
        self.image = self.original_image #so effects dont stack over and over

        #apply layer effect dicts in order
        for layer_effect_dict in layer_effects_list:
            self.apply_layer_effect_dict(layer_effect_dict)

        self.place_image()


class ImageTab(ctk.CTkFrame):
    def __init__(self,master : ImageTabHolder,APP : ctk.CTk, path : str, identifier : str):
        super().__init__(master = master)

        #data
        self.identifier = identifier #will be used to remove itself
        self.path = path #path to image that it is displaying

        #sub menus
        self.tab_effect_menu = TabEffectMenu(APP,self.apply_layer_effects)
        self.image_output = ImageOutput(self,self.path)

        self.pack(expand = True,fill = "both")

    def get_image(self):
        return self.image_output.get_image()

    def add_layer(self):
        self.tab_effect_menu.add_layer()

    def remove_selected_layer(self):
        self.tab_effect_menu.remove_selected_layer()

        #apply effects
        self.apply_layer_effects()

    def display_image(self):
        ImageOutput(self,self.path)

    def deselect(self):
        #when a new tab is selected hide info to do with this tab
        
        #hide tab effect menu
        self.tab_effect_menu.deselect()

    def select(self):
        #when selected as the new tab show info to do with this tab

        #show tab effect menu
        self.tab_effect_menu.select()
        


    def apply_layer_effects(self,*args):
        #applies the effects that the layers will need to put onto the image
        #this function is traced to all edit vars
        layer_effects_list = self.tab_effect_menu.get_active_layer_effects_list()
        self.image_output.apply_layer_effects_list(layer_effects_list)

    def get_tab_name(self):
        #getter method for tab name
        return self.tab_name

class ImageTabExitButton(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)