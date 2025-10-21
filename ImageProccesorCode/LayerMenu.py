import customtkinter as ctk
from CustomWidgets import ScrollableFrame , MenuTitleLabel
from PIL import Image
import time #will use for identifiers
import Settings
from EffectMenu import EffectMenu

class LayerEffectMenu(ctk.CTkFrame):
    def __init__(self, master,APP,layer_updated_callback):
        super().__init__(master,corner_radius=Settings.STYLING["corner-radius"])

        #data
        self.APP = APP
        self.layer_updated_callback = layer_updated_callback #callback when a change is made
        self.layer_dict = {} #layer_identifier : {layer object , layer index}
        self.layer_order_list = [] #layers will need an order
        self.selected_layer_identifier = None #layer that has been selected

        #widget data
        self.title_label = None
        self.scrollable_layer_container = None
        self.add_layer_button = None

        #layout
        self.columnconfigure((0),weight=1,uniform="a")
        self.rowconfigure((0),weight=1,uniform="a")
        self.rowconfigure((1),weight=5,uniform="a")

        #widgets
        self.create_widgets()

        #default layer
        self.add_layer("default")
        self.select_layer(self.layer_order_list[0])

        self.grid(column = 0,row = 0,sticky = "nesw" , padx = 8 ,pady = 8)

    def create_widgets(self):
        self.title_label = MenuTitleLabel(self,"LAYERS")
        self.title_label.grid(column = 0 ,row = 0,sticky = "nesw", padx = 8 ,pady = 8)

        self.add_layer_button = ctk.CTkButton(master=self,text="+",fg_color="red")
        self.add_layer_button.place(relx = 1,rely = 0.1,anchor = "nw")

        #will contain the layers that are created
        self.scrollable_layer_container = ScrollableFrame(master=self)
        self.scrollable_layer_container.grid(column = 0 ,row = 1,sticky = "nesw",padx = 8)

    def create_layer_identifier(self):
        layer_identifier = f"{len(self.layer_dict)}:{time.time()}"
        return layer_identifier
    
    def select_layer(self,layer_identifier):
        #select a layer to be current layer
        #error check
        if layer_identifier not in self.layer_dict:
            print(f"layer with identifer: {layer_identifier} doesnt exist")
            return
        
        #deselect past selected layer
        if self.selected_layer_identifier != None:
            selected_layer_info = self.layer_dict[self.selected_layer_identifier]
            selected_layer_object : Layer= selected_layer_info["object"]
            selected_layer_object.deselect()
        
        #set layer as selected layer
        layer_info = self.layer_dict[layer_identifier]
        layer_object : Layer= layer_info["object"]
        layer_object.select()
        self.selected_layer_identifier = layer_identifier

    def remove_selected_layer(self):
        if self.selected_layer_identifier == None:
            print(f"no layer selected")
            return None

        self.remove_layer(self.selected_layer_identifier)
    
    def remove_layer(self,layer_identifier):
        #error check
        if layer_identifier not in self.layer_dict:
            print(f"layer with identifer: {layer_identifier} doesnt exist")
            return
        if len(self.layer_dict) <= 1:
            print(f"cant remove only layer")
            return

        #variables
        layer_info = self.layer_dict[layer_identifier]
        layer_object : Layer = layer_info["object"]

        if layer_identifier == self.selected_layer_identifier:
            #select new layer if layer to remove is currently selected
            layer_index = self.layer_order_list.index(layer_identifier)
            new_selected_layer_index = None

            if layer_index <= 0:
                new_selected_layer_index = len(self.layer_order_list) - 1
            else:
                new_selected_layer_index = layer_index - 1

            new_selected_layer_identifier = self.layer_order_list[new_selected_layer_index]
            self.select_layer(new_selected_layer_identifier)

        del self.layer_dict[layer_identifier] #remove from dictionary
        self.layer_order_list.remove(layer_identifier) #remove from list
        layer_object.remove() #remove object

        #update display
        self.update_display()

        #update effects applied
        self.layer_updated_callback()

    def add_layer(self,name = "layer"):
        #make unique identifier for the layer
        layer_identifier =  self.create_layer_identifier()

        #if an instance for this layer doesnt already exist make it
        if layer_identifier not in self.layer_dict:
            self.layer_dict[layer_identifier] = {"name": name,"object" : None}
            self.layer_order_list.append(layer_identifier)
        

        #update the display
        self.update_display()

    def update_display(self):
        #create layer objects that are loaded based on logged info
        for layer_identifier , layer_info in self.layer_dict.items():
                #variables
                layer_name = layer_info["name"]

                #create object if not already made
                if layer_info["object"] == None:
                    self.create_layer_object(layer_identifier,layer_name)

                layer_object = layer_info["object"]

        #pack layers in correct order
        for layer_identifier in self.layer_order_list:
            layer_object : Layer = self.layer_dict[layer_identifier]["object"]
            layer_object.hide_visual()

        #pack layers in correct order
        for layer_identifier in self.layer_order_list:
            layer_object : Layer = self.layer_dict[layer_identifier]["object"]
            layer_object.show_visual()

    def select(self):
        print(f"selecting layer menu: {self}")
        self.grid(column = 0,row = 0,sticky = "nesw" , padx = 8 ,pady = 8)

        #select all layers
        for layer_identifier in self.layer_order_list:
            layer_object : Layer = self.layer_dict[layer_identifier]["object"]
            layer_object.show_visual()

    def deselect(self):
        print(f"deselecting layer menu: {self}")
        self.grid_forget()

        #deselect all layers
        for layer_identifier in self.layer_order_list:
            layer_object : Layer = self.layer_dict[layer_identifier]["object"]
            layer_object.hide_visual()


    def create_layer_object(self,layer_identifier,layer_name):
        created_layer = Layer(self.scrollable_layer_container.get_container_frame(),self.APP,layer_identifier,layer_name,self.layer_updated_callback,self.move_layer_order,self.remove_layer,self.select_layer)

        #log newly made object
        self.layer_dict[layer_identifier]["object"] = created_layer

        #select newley created layers as the selected layer
        self.select_layer(layer_identifier)
    
    def move_layer_order(self,layer_identifier,direction):
        if layer_identifier not in self.layer_dict:
            print(f"invalid layer identifier passed {layer_identifier}")
            return

        if layer_identifier not in self.layer_order_list:
            print(f"layer identifer: {layer_identifier} not inside layer order list: {self.layer_order_list}")
            return

        #logic error check
        valid_directions = ("up","down")
        if direction not in valid_directions:
            print(f"invalid direction passed: {direction}")
            return
        
        #move layer position in layer order list
        #weird because going down in the order makes list display higher
        current_layer_index = self.layer_order_list.index(layer_identifier)
        new_index = None
        if direction == "down":
            #check not at bottom of list
            if current_layer_index <= 0:
                print(f"layer: {layer_identifier}  already at bottom of list (highest priority already)")
                return
            
            new_index = current_layer_index - 1
        elif direction == "up":
            #check there is a layer ahead to swap with
            if current_layer_index + 1 >= len(self.layer_order_list):
                print(f"layer: {layer_identifier} already at top of list (lowest priority)")
                return
            
            new_index = current_layer_index + 1

        #swap elements
        self.layer_order_list[current_layer_index] , self.layer_order_list[new_index] = self.layer_order_list[new_index] ,  self.layer_order_list[current_layer_index]

        #update display
        self.update_display()
            

    def get_active_layer_effects_list(self):
        #gets a list of edit_var dictionaries to be applied
        layer_edit_vars_list = [] #{var_dict,var_dict...}

        #get a list of edit vars in order to apply
        for layer_identifier in self.layer_order_list:
            layer_info = self.layer_dict[layer_identifier]
            layer_object : Layer = layer_info["object"]

            layer_edit_vars = layer_object.get_edit_vars()
            layer_edit_vars_list.append(layer_edit_vars)

        return layer_edit_vars_list

          
class Layer(ctk.CTkFrame):
    #layers will each have their own unique options to edit an image
    def __init__(self,master,APP : ctk.CTk,layer_identifier,layer_name,layer_updated_callback,move_layer_callback,remove_layer_callback,select_layer_callback):
        super().__init__(
            master=master,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"]
        )

        #layout
        self.columnconfigure(0,weight=1,uniform="a")
        self.columnconfigure(1,weight=2,uniform="a")
        self.columnconfigure(2,weight=8,uniform="a")
        self.columnconfigure(3,weight=2,uniform="a")
        self.rowconfigure(0,weight=1,uniform="a")

        #layer data
        self.layer_identifier = layer_identifier
        self.layer_name = layer_name
        self.active = True #so can hide layer

        #callback data
        self.layer_updated_callback = layer_updated_callback #for when a value is updated

        self.move_layer_callback = move_layer_callback
        self.move_layer_down_callback = lambda: self.move_layer_callback(self.layer_identifier,"down")
        self.move_layer_up_callback = lambda: self.move_layer_callback(self.layer_identifier,"up")

        self.remove_layer_callback = remove_layer_callback
        self.remove_self_callback = lambda: remove_layer_callback(layer_identifier)

        self.select_layer_callback = select_layer_callback
        self.select_self_callback = lambda: select_layer_callback(layer_identifier)

        #widget data
        self.visible_button = None
        self.remove_button = None
        self.up_button = None
        self.down_button = None
        self.main_button = None

        #edit var data
        self.pos_vars = None
        self.effect_vars = None
        self.color_vars = None

        #initialise effect parameters
        self.innit_edit_vars()

        #trace the effect parameters to call updated_callback
        self.trace_edit_vars()

        #widgets
        self.create_widgets()

        #sub menus
        self.effect_menu = EffectMenu(APP,self.pos_vars,self.effect_vars,self.color_vars)

        self.pack(expand = True,fill ="both")

    def create_widgets(self):
        self.remove_button = ctk.CTkButton(
            master=self,
            text="X",
            bg_color=Settings.COLOR_PRESETS["fiery-red"]["fg_color"],
            hover_color=Settings.COLOR_PRESETS["fiery-red"]["hover"],
            text_color="black",
            fg_color="transparent",
            corner_radius=Settings.STYLING["corner-radius"],
            command=self.remove_self_callback
        )
        self.remove_button.grid(row = 0 ,column =0,sticky = "nesw")
        
        visible_button_image = ctk.CTkImage(
            light_image=Image.open(r"Images\211739_eye_icon.png"),
            dark_image=Image.open(r"Images\211739_eye_icon.png"),
            size=(30,30)
        )
        self.visible_button = ctk.CTkButton(
            master=self,
            image=visible_button_image,
            text="",
            bg_color=Settings.COLOR_PRESETS["cool-blue"]["fg_color"],
            hover_color=Settings.COLOR_PRESETS["cool-blue"]["hover"],
            fg_color="transparent",
            corner_radius=Settings.STYLING["corner-radius"],
            command=self.visible_button_command
        )
        self.visible_button.grid(row = 0 ,column =1,sticky = "nesw")

        self.main_button = ctk.CTkButton(
            master=self,
            text=self.layer_name,
            bg_color="transparent",
            fg_color="transparent",
            hover_color=Settings.COLOR_PRESETS["charcoal-gray"]["hover"],
            corner_radius=Settings.STYLING["corner-radius"],
            command=self.select_self_callback
        )
        self.main_button.grid(row = 0 ,column = 2,sticky = "nesw")

        #move buttons
        move_button_frame_holder = ctk.CTkFrame(master=self,bg_color="transparent",fg_color="transparent")
        move_button_frame_holder.grid(row = 0,column = 3,sticky = "nesw")

        #layout
        move_button_frame_holder.columnconfigure(0,weight=1,uniform="b")
        move_button_frame_holder.rowconfigure(0,weight=1,uniform="b")
        move_button_frame_holder.rowconfigure(1,weight=1,uniform="b")

        up_button_image = ctk.CTkImage(
            light_image=Image.open(r"Images\103304_sans_arrow_up_icon.png"),
            dark_image=Image.open(r"Images\103304_sans_arrow_up_icon.png"),
            size=(10,10)
        )
        self.up_button = ctk.CTkButton(
            master=move_button_frame_holder,
            image=up_button_image,
            text="",
            fg_color="transparent",
            bg_color=Settings.COLOR_PRESETS["cool-blue"]["fg_color"],
            hover_color=Settings.COLOR_PRESETS["cool-blue"]["hover"],
            corner_radius=Settings.STYLING["corner-radius"],
            command=self.move_layer_down_callback
        )
        self.up_button.grid(row = 0 ,column = 0,sticky = "nesw")

        down_button_image = ctk.CTkImage(
            light_image=Image.open(r"Images\326521_arrow_down_drop_icon.png"),
            dark_image=Image.open(r"Images\326521_arrow_down_drop_icon.png"),
            size=(10,10)
        )
        self.down_button = ctk.CTkButton(
            master=move_button_frame_holder,
            image=down_button_image,
            text="",
            fg_color="transparent",
            bg_color=Settings.COLOR_PRESETS["cool-blue"]["fg_color"],
            hover_color=Settings.COLOR_PRESETS["cool-blue"]["hover"],
            corner_radius=Settings.STYLING["corner-radius"],
            command=self.move_layer_up_callback
        )
        self.down_button.grid(row = 1 ,column = 0,sticky = "nesw")

    def innit_edit_vars(self):
        #initialises all vars needed for effects
        self.pos_vars = {
            "rotate" : ctk.DoubleVar(value=Settings.DEFAULT_POS_VARS["ROTATE_DEFAULT"]),
            "zoom" : ctk.DoubleVar(value=Settings.DEFAULT_POS_VARS["ZOOM_DEFAULT"]),
            "flip" : ctk.StringVar(value=Settings.DEFAULT_POS_VARS["FLIP_OPTIONS"][0])
        }

        self.color_vars = {
            "brightness" : ctk.DoubleVar(value=Settings.DEFAULT_COLOR_VARS["BRIGHTNESS_DEFAULT"]),
            "grayscale" : ctk.BooleanVar(value=Settings.DEFAULT_COLOR_VARS["GRAYSCALE_DEFAULT"]),
            "invert" : ctk.BooleanVar(value=Settings.DEFAULT_COLOR_VARS["INVERT_DEFAULT"]),
            "vibrance" : ctk.DoubleVar(value=Settings.DEFAULT_COLOR_VARS["VIBRANCE_DEFAULT"])
        }

        self.effect_vars = {
            "blur" : ctk.DoubleVar(value=Settings.DEFAULT_EFFECT_VARS["BLUR_DEFAULT"]),
            "contrast" : ctk.IntVar(value=Settings.DEFAULT_EFFECT_VARS["CONTRAST_DEFAULT"]),
            "effect" : ctk.StringVar(value=Settings.DEFAULT_EFFECT_VARS["EFFECT_OPTIONS"][0])
        }

    def trace_edit_vars(self):
        #trace edit vars to change made callback
        edit_vars = {**self.effect_vars,**self.color_vars,**self.pos_vars}

        for edit_var in edit_vars.values():
            edit_var.trace_add(mode="write",callback=self.layer_updated_callback)

    def select(self):
        #layers need to be selected to be edited

        #disable linked menus
        self.effect_menu.select()

        #visual feeback
        self.main_button.configure(bg_color = Settings.COLOR_PRESETS["cool-blue"]["fg_color"])
        self.main_button.configure(hover_color = Settings.COLOR_PRESETS["cool-blue"]["hover"])

    def deselect(self):
        #layers need to be unselected when another layer is clicked

        #disable linked menus
        self.effect_menu.deselect()

        #visual feedback
        self.main_button.configure(bg_color = Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"])
        self.main_button.configure(hover_color = Settings.COLOR_PRESETS["charcoal-gray"]["hover"])

    def visible_button_command(self):
        #active being off will mean that layer will not be visible
        self.active = not self.active

        #visual feedback
        if self.active == False:
            self.visible_button.configure(bg_color = Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"])
            self.visible_button.configure(hover_color = Settings.COLOR_PRESETS["charcoal-gray"]["hover"])
        else:
            self.visible_button.configure(bg_color = Settings.COLOR_PRESETS["cool-blue"]["fg_color"])
            self.visible_button.configure(hover_color = Settings.COLOR_PRESETS["cool-blue"]["hover"])

        #update effects
        self.layer_updated_callback()

    def hide_visual(self):
        self.effect_menu.deselect()
        self.pack_forget()
    def show_visual(self):
        self.effect_menu.select()
        self.pack(expand = True,fill = "both")
        
    def remove(self):
        self.active = False
        self.pack_forget()

    #will be used to calculate how the display image should look
    def get_edit_vars(self):#  
        edit_vars = {**self.effect_vars,**self.color_vars,**self.pos_vars}

        #return default values if active is false
        if self.active == False:
            edit_vars = {
                "rotate" : ctk.DoubleVar(value=Settings.DEFAULT_POS_VARS["ROTATE_DEFAULT"]),
                "zoom" : ctk.DoubleVar(value=Settings.DEFAULT_POS_VARS["ZOOM_DEFAULT"]),
                "flip" : ctk.StringVar(value=Settings.DEFAULT_POS_VARS["FLIP_OPTIONS"][0]),
                "brightness" : ctk.DoubleVar(value=Settings.DEFAULT_COLOR_VARS["BRIGHTNESS_DEFAULT"]),
                "grayscale" : ctk.BooleanVar(value=Settings.DEFAULT_COLOR_VARS["GRAYSCALE_DEFAULT"]),
                "invert" : ctk.BooleanVar(value=Settings.DEFAULT_COLOR_VARS["INVERT_DEFAULT"]),
                "vibrance" : ctk.DoubleVar(value=Settings.DEFAULT_COLOR_VARS["VIBRANCE_DEFAULT"]),
                "blur" : ctk.DoubleVar(value=Settings.DEFAULT_EFFECT_VARS["BLUR_DEFAULT"]),
                "contrast" : ctk.IntVar(value=Settings.DEFAULT_EFFECT_VARS["CONTRAST_DEFAULT"]),
                "effect" : ctk.StringVar(value=Settings.DEFAULT_EFFECT_VARS["EFFECT_OPTIONS"][0])
            }

        #convert big dictionary to contain values not tkinter variables
        for edit_name , edit_variable in edit_vars.items():
            edit_vars[edit_name] = edit_variable.get()

        return edit_vars


