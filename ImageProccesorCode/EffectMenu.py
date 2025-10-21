#menu that is to be used for applying effects
import customtkinter as ctk
from EffectPanels import ValuePanel , BoolPanel , DropdownPanel
from CustomWidgets import ScrollableFrame , MenuTitleLabel
import Settings

#menu that will be used for should be scrollable
class EffectMenu(ctk.CTkFrame):
    def __init__(self, APP : ctk.CTk,pos_vars,effect_vars,color_vars):
        super().__init__(
            master = APP,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"],
        )

        #variable data
        self.pos_vars = pos_vars
        self.effect_vars = effect_vars
        self.color_vars = color_vars
        
        #widget data
        self.title_label = None
        self.effect_tabview : ctk.CTkTabview= None

        #layout
        self.columnconfigure(0,weight=1,uniform="a")
        self.rowconfigure(0,weight=1,uniform="a")
        self.rowconfigure(1,weight=10,uniform="a")

        #widgets
        self.create_widgets()

        #tabs
        self.effect_tabview.add("Position")
        self.effect_tabview.add("Effect")
        self.effect_tabview.add("Color")

        #tab frames
        PosFrame(self.effect_tabview.tab("Position"),pos_vars)
        EffectFrame(self.effect_tabview.tab("Effect"),effect_vars)
        ColorFrame(self.effect_tabview.tab("Color"),color_vars)

        """
        self.container = ScrollableFrame(self)
        self.container.grid(column = 0 ,row = 1 , sticky = "nesw")
        self.test_var = ctk.DoubleVar(value=0)
        for i in range(3):
            ValuePanel(self.container.get_container_frame(),"Color",self.test_var,0,10)
        """

    def select(self):
        self.grid(column = 0 , row = 1 ,sticky = "nesw", padx = 8 ,pady = 8)

    def deselect(self):
        self.grid_forget()

    def create_widgets(self):
        self.title_label = MenuTitleLabel(self,"EFFECTS")
        self.title_label.grid(column = 0 ,row = 0 , sticky = "nesw" , padx = 8 ,pady = 8)

        self.effect_tabview = ctk.CTkTabview(master=self)
        self.effect_tabview.grid(column = 0 ,row = 1 , sticky = "nesw" , padx = 8 ,pady = 8)

class PosFrame(ctk.CTkFrame):
    def __init__(self,master_tab,pos_vars):
        super().__init__(master=master_tab)

        #data
        self.container_scroll_frame = None
        self.container_frame = None
        self.pos_vars = pos_vars

        #widgets
        self.create_widgets()

        #pannels
        ValuePanel(self.container_frame,"Rotate",pos_vars["rotate"],0,360)
        ValuePanel(self.container_frame,"Zoom",pos_vars["zoom"],0,100)
        DropdownPanel(self.container_frame,"Flip",pos_vars["flip"],Settings.DEFAULT_POS_VARS["FLIP_OPTIONS"])

        #pack
        self.pack(expand = True,fill = "both")

    def create_widgets(self):
        self.container_scroll_frame = ScrollableFrame(self)
        self.container_frame = self.container_scroll_frame.get_container_frame()
        self.container_scroll_frame.pack(expand = True,fill = "both")

class EffectFrame(ctk.CTkFrame):
    def __init__(self,master_tab,effect_vars):
        super().__init__(master=master_tab)

        #data
        self.container_scroll_frame = None
        self.container_frame = None
        self.effect_vars = effect_vars

        #widgets
        self.create_widgets()

        #pannels
        ValuePanel(self.container_frame,"Blur",effect_vars["blur"],0,100)
        ValuePanel(self.container_frame,"Contrast",effect_vars["contrast"],0,100)
        DropdownPanel(self.container_frame,"Effect",effect_vars["effect"],Settings.DEFAULT_EFFECT_VARS["EFFECT_OPTIONS"])

        #pack
        self.pack(expand = True,fill = "both")

    def create_widgets(self):
        self.container_scroll_frame = ScrollableFrame(self)
        self.container_frame = self.container_scroll_frame.get_container_frame()
        self.container_scroll_frame.pack(expand = True,fill = "both")

class ColorFrame(ctk.CTkFrame):
    def __init__(self,master_tab,color_vars):
        super().__init__(master=master_tab)

        #data
        self.container_scroll_frame = None
        self.container_frame = None
        self.color_vars = color_vars

        #widgets
        self.create_widgets()

        #pannels
        ValuePanel(self.container_frame,"Brightness",color_vars["brightness"],0,100)
        BoolPanel(self.container_frame,"Grayscale",color_vars["grayscale"])
        BoolPanel(self.container_frame,"Invert",color_vars["invert"])
        ValuePanel(self.container_frame,"Vibrance",color_vars["vibrance"],0,100)

        #pack
        self.pack(expand = True,fill = "both")

    def create_widgets(self):
        self.container_scroll_frame = ScrollableFrame(self)
        self.container_frame = self.container_scroll_frame.get_container_frame()
        self.container_scroll_frame.pack(expand = True,fill = "both")