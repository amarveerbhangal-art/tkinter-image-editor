#pannels that will be used to apply the effects
import customtkinter as ctk
import Settings

#master class for pannels that will be used for applying effects
class Panel(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(
            master = master,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["slate-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["slate-gray"]["fg_color"]
        )

        self.pack(expand = True, fill = "both",**Settings.PANNEL_STYLING) #**Settings.PANNEL_STYLING xpos ypos

class ValuePanel(Panel):
    def __init__(self, master, type , variable : ctk.DoubleVar , min_value : float, max_value : float):
        super().__init__(master = master)

        #styling
        self.columnconfigure((0,1),weight=1,uniform="a")
        self.rowconfigure((0,1,2),weight=1,uniform="a")

        #data
        self.type = type
        self.variable = variable
        self.min_value = min_value
        self.max_value = max_value

        self.entry_string_var = ctk.StringVar(value=self.min_value)

        self.type_label = None
        self.value_slider = None
        self.value_entry = None
        self.value_label = None
        
        #tracing
        self.variable.trace_add(mode="write",callback=self.update_display)
        self.entry_changed_trace_id = self.entry_string_var.trace_add(mode="write",callback=self.validate_entry)

        #widgets
        self.create_widgets()

        #events
        self.value_entry.bind("<FocusOut>",self.entry_focus_out_event)
        self.value_entry.bind("<Return>",self.entry_focus_out_event)
        
    def create_widgets(self):
        pannel_font = ctk.CTkFont(**Settings.FONTS["pannel"])
        self.type_label = ctk.CTkLabel(
            master=self,
            text= self.type,
            font=pannel_font,
            text_color=Settings.COLOR_PRESETS["slate-gray"]["text_color"],
            anchor="w"
        )
        self.type_label.grid(column = 0,row = 0, padx = 8)

        self.value_label = ctk.CTkLabel(
            master= self,
            text=str(self.min_value),
            font=pannel_font,
            text_color=Settings.COLOR_PRESETS["slate-gray"]["text_color"],
            anchor="w"
        )
        self.value_label.grid(column = 1,row = 0, padx = 8)

        self.value_slider = ctk.CTkSlider(
            master= self,
            orientation="horizontal",
            from_= self.min_value,
            to=self.max_value,
            variable=self.variable,
            command=self.entry_focus_out_event #updates value so use here again
        )
        self.value_slider.grid(column = 0,columnspan = 2,row = 1,sticky = "we", padx = 8)

        self.value_entry = ctk.CTkEntry(
            master=self,
            textvariable=self.entry_string_var,
            font=pannel_font,
            text_color=Settings.COLOR_PRESETS["slate-gray"]["text_color"],
            border_color=Settings.COLOR_PRESETS["slate-gray"]["border_color"]
        )
        self.value_entry.grid(column = 0,columnspan = 2,row = 2,sticky = "we", padx = 16,pady=4)


    def entry_focus_out_event(self,event):
        #to display proper value when entry unfocused
        #change entry text hard so that it doesnt call this function by disabling trace
        self.entry_string_var.trace_remove(mode="write",cbname=self.entry_changed_trace_id)
        self.entry_string_var.set(value=round(self.variable.get(),2))
        self.entry_changed_trace_id = self.entry_string_var.trace_add(mode="write",callback=self.validate_entry)

    def validate_entry(self,*args):
        #validates that input from entry is correct
        entry_string_value = self.entry_string_var.get()

        #validate type
        entry_float_value = None
        try:
            entry_float_value = float(entry_string_value)
        except:
            print(f"value:{entry_string_value} must be numerical")
            return
        
        #validate size
        if entry_float_value < self.min_value:
            print(f"value:{entry_float_value} is too small {entry_float_value}<{self.min_value}")
            entry_float_value = self.min_value #set to smallest value
            return
        elif entry_float_value > self.max_value:
            print(f"value:{entry_float_value} is too big {entry_float_value}>{self.max_value}")
            entry_float_value = self.max_value #set to highest value
            return
        
        #valid variable set as main variable
        self.variable.set(value=entry_float_value)

    def update_display(self,*args):
        display_value = round(self.variable.get(),2)

        self.value_label.configure(text = str(display_value))


class BoolPanel(Panel):
    def __init__(self, master, type , variable : ctk.BooleanVar):
        super().__init__(master = master)

        #styling
        self.columnconfigure((0,1),weight=1,uniform="a")
        self.rowconfigure((0,1),weight=1,uniform="a")

        #data
        self.type = type
        self.variable = variable

        self.type_label = None
        self.value_checkbox = None
        self.value_label = None
        
        #tracing
        self.variable.trace_add(mode="write",callback=self.update_display)

        #widgets
        self.create_widgets()
        
    def create_widgets(self):
        pannel_font = ctk.CTkFont(**Settings.FONTS["pannel"])
        self.type_label = ctk.CTkLabel(
            master=self,
            text= self.type,
            font=pannel_font,
            text_color=Settings.COLOR_PRESETS["slate-gray"]["text_color"],
            anchor="w"
        )
        self.type_label.grid(column = 0,row = 0,columnspan = 2, padx = 8)

        self.value_label = ctk.CTkLabel(
            master= self,
            text=str(self.variable.get()),
            font=pannel_font,
            text_color=Settings.COLOR_PRESETS["slate-gray"]["text_color"],
            anchor="w"
        )
        self.value_label.grid(column = 1,row = 1, padx = 8 ,pady = 8)

        self.value_checkbox = ctk.CTkCheckBox(
            master=self,
            text="",
            corner_radius=Settings.STYLING["corner-radius"],
            variable=self.variable
        )
        self.value_checkbox.grid(column = 0,row = 1, padx = 24,pady = 8)

    def update_display(self,*args):
        display_value = self.variable.get()

        self.value_label.configure(text = str(display_value))


class DropdownPanel(Panel):
    def __init__(self, master, type , variable : ctk.StringVar,value_list):
        super().__init__(master = master)

        #styling
        self.columnconfigure((0,1),weight=1,uniform="a")
        self.rowconfigure((0,1),weight=1,uniform="a")

        #data
        self.type = type
        self.variable = variable
        self.value_list = value_list

        self.type_label = None
        self.value_dropdown = None

        #widgets
        self.create_widgets()
        
    def create_widgets(self):
        pannel_font = ctk.CTkFont(**Settings.FONTS["pannel"])
        self.type_label = ctk.CTkLabel(
            master=self,
            text= self.type,
            font=pannel_font,
            text_color=Settings.COLOR_PRESETS["slate-gray"]["text_color"],
            anchor="w"
        )
        self.type_label.grid(column = 0,row = 0,columnspan = 2, padx = 8)

        self.value_dropdown = ctk.CTkOptionMenu(
            master=self,
            values=self.value_list,
            variable=self.variable,
            text_color=Settings.COLOR_PRESETS["charcoal-gray"]["text_color"],
            dropdown_text_color=Settings.COLOR_PRESETS["charcoal-gray"]["text_color"],
            corner_radius=Settings.STYLING["corner-radius"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"],
            button_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"],
            button_hover_color=Settings.COLOR_PRESETS["charcoal-gray"]["hover"],
            dropdown_hover_color=Settings.COLOR_PRESETS["charcoal-gray"]["hover"],
            dropdown_fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"],
            dropdown_font=pannel_font,
            font=pannel_font
        )
        self.value_dropdown.grid(column = 0,row = 1,sticky = "we",columnspan = 2, padx = 16,pady = 8)