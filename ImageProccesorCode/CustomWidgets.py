import customtkinter as ctk
from tkinter import Canvas
import Settings

class ScrollableFrame(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master = master, bg_color="transparent",corner_radius=Settings.STYLING["corner-radius"])

        #data
        self.scrollable_canvas = None
        self.scroll_bar = None
        self.container_frame = None

        self.scroll_callback = lambda event: self.scrollable_canvas.yview_scroll(int(event.delta/60 * -1),"units")

        #widgets
        self.create_widgets()

        #scroll visuals
        self.scrollable_canvas.configure(yscrollcommand = self.scroll_bar.set)

        #--events--
        #sizing events
        self.container_frame.bind("<Configure>",self.on_frame_configure)
        self.scrollable_canvas.bind("<Configure>",self.on_canvas_configure)
        #----


    def create_widgets(self):
        #canvas that contains scroll region to be updated with frame size
        self.scrollable_canvas = Canvas(master=self,highlightthickness=0,bg="red")
        self.scrollable_canvas.place(relx=0.96,rely=0,relheight=1,relwidth=0.96,anchor="ne")

        #scroll bar visual
        self.scroll_bar = ctk.CTkScrollbar(master=self,orientation="vertical",command=self.scrollable_canvas.yview)
        self.scroll_bar.place(relx=1,rely=0,relheight=1,anchor="ne")

        #frame that contains items
        self.container_frame = ctk.CTkFrame(
            master=self.scrollable_canvas,
            corner_radius=Settings.STYLING["corner-radius"],
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"]
        )
        self.container_frame_window_id = self.scrollable_canvas.create_window(
            (0,0),
            window=self.container_frame,
            width = self.scrollable_canvas.winfo_width(),
            anchor="nw"
        )

    def enable_scroll_functionality(self):
        self.scrollable_canvas.place(relx=0.96,rely=0,relheight=1,relwidth=0.96,anchor="ne")
        self.scroll_bar.place(relx=1,rely=0,relheight=1,anchor="ne")

        #bind scroll events
        self.bind("<MouseWheel>",self.scroll_callback)
        self.scrollable_canvas.bind("<MouseWheel>",self.scroll_callback)
        self.container_frame.bind("<MouseWheel>",self.scroll_callback)

    def disable_scroll_functionality(self,frame_height):
        self.scroll_bar.place_forget()
        self.scrollable_canvas.place_forget()
        
        #make small enough so background not visible
        self.scrollable_canvas.place(relx=1,rely=0,height=frame_height,relwidth=1,anchor="ne")

        #unbind scroll events
        try:
            self.unbind("<MouseWheel>")
            self.scrollable_canvas.unbind("<MouseWheel>")
            self.container_frame.unbind("<MouseWheel>")
        except:
            print("no events binded")


    def on_frame_configure(self,event):
        #when frames size is changed change scroll region size to match
        frame_width = event.width
        frame_height = event.height

        #wether to implement scrolling functionality or not
        if frame_height < self.winfo_height():
            #frame is small enough not to need scrolling
            self.disable_scroll_functionality(frame_height)
        else:
            #frame needs scrolling functionality
            self.enable_scroll_functionality()

            #update scroll region
            self.scrollable_canvas.configure(scrollregion=(0,0,frame_width,frame_height))

    def on_canvas_configure(self,event):
        #maintains full width by always ensuring that canvas size is size of frame width
        canvas_width = event.width
        self.scrollable_canvas.itemconfig(self.container_frame_window_id,width = canvas_width) #config the frame inside the canvas to match its width

    def get_container_frame(self):
        return self.container_frame
    
#title label
class MenuTitleLabel(ctk.CTkFrame):
    def __init__(self, master ,text):
        super().__init__(
            master,
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"]
        )

        #data
        self.text = text

        #widgets
        self.create_widgets()

    def create_widgets(self):
        title_label_font = ctk.CTkFont(**Settings.FONTS["menu-title"])
        title_label = ctk.CTkLabel(
            master=self,
            text=self.text,
            font=title_label_font,
            text_color=Settings.COLOR_PRESETS["cool-blue"]["text_color"],
            corner_radius=Settings.STYLING["corner-radius"]
        )
        title_label.pack(fill = "both" , expand = True)

#main title label
class TitleLabel(ctk.CTkFrame):
    def __init__(self, master ,text):
        super().__init__(
            master,
            border_color=Settings.COLOR_PRESETS["charcoal-gray"]["border_color"],
            fg_color=Settings.COLOR_PRESETS["charcoal-gray"]["fg_color"]
        )

        #data
        self.text = text

        #widgets
        self.create_widgets()

    def create_widgets(self):
        title_label_font = ctk.CTkFont(**Settings.FONTS["title"])
        title_label = ctk.CTkLabel(
            master=self,
            text=self.text,
            font=title_label_font,
            text_color=Settings.COLOR_PRESETS["cool-blue"]["text_color"],
            corner_radius=Settings.STYLING["corner-radius"]
        )
        title_label.pack(fill = "both" , expand = True)