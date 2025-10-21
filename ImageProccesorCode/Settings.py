#STYLING
TITLE_BAR_HEX_COLORS = {
    "dark" : 0x001C1C1C,
    "light" : 0x00444444
}

FONTS = {
    "title" : {"family" : "Arial" , "size" : 40 , "weight" : "bold"},
    "menu-title" : {"family" : "Arial" , "size" : 32 , "weight" : "bold"},
    "button" : {"family" : "Arial" , "size" : 24 , "weight" : "bold"},
    "menu-bar" : {"family" : "Arial" , "size" : 12 , "weight" : "bold"},
    "pannel" : {"family" : "Arial" , "size" : 16 , "weight" : "bold"}
}

COLOR_PRESETS = {
    #menus
    "cool-gray" : {
        "fg_color" : ("#B0B0B0", "#3A3A3A"),  # Light gray for light mode, dark gray for dark mode (foreground, general UI elements like icons or text)
        "hover" : ("#A0A0A0", "#505050"),  # Slightly darker gray for hover (button backgrounds, etc.)
        "text_color" : ("#333333", "#E0E0E0"),  # Dark text for light mode, light text for dark mode (body text, general content)
        "border_color" : ("#D0D0D0", "#707070")  # Light border for light mode, darker border for dark mode (borders around input fields or cards)
    },
    #buttons
    "slate-gray" : {
        "fg_color" : ("#708090", "#2F4F4F"),  # Slate gray (gray with a hint of blue) for light and dark modes (foreground, headers or buttons)
        "hover" : ("#6A7F7F", "#3C6363"),  # Slightly darker slate for hover (secondary buttons, hover areas)
        "text_color" : ("#2E2E2E", "#D3D3D3"),  # Dark text for light mode, lighter gray text for dark mode (subtitles, secondary text)
        "border_color" : ("#A0A0A0", "#4F4F4F")  # Light border for light mode, darker border for dark mode (borders around input fields or cards)
    },
    #SUB FRAMES
    "charcoal-gray" : {
        "fg_color" : ("#444444", "#1C1C1C"),  # Charcoal gray (darker gray) for both modes (foreground, text or icons in dark themes)
        "hover" : ("#666666", "#2E2E2E"),  # Lighter charcoal gray for hover effect (navigation menus, toolbars, or interactive elements)
        "text_color" : ("#E0E0E0", "#B8B8B8"),  # Light text for light mode, medium gray text for dark mode (headings, buttons, labels)
        "border_color" : ("#585858", "#353535")  # Darker border for light mode, even darker for dark mode (borders around input fields or cards)
    },
     "cool-blue" : {
        "fg_color" : ("#A1C6EA", "#1A3D67"),  # Light blue for light mode, dark blue for dark mode (foreground, general UI elements like icons or text)
        "hover" : ("#7DA7C6", "#274B6D"),  # Slightly darker blue for hover (button backgrounds, etc.)
        "text_color" : ("#2F4F6C", "#A1B7C9"),  # Darker blue text for light mode, lighter blue text for dark mode (body text, general content)
        "border_color" : ("#A1C6EA", "#1A3D67")  # Light blue border for light mode, dark blue border for dark mode (borders around input fields or cards)
    },
    "fiery-red": {
        "fg_color": ("#FF6F61", "#8B0000"),  # Vibrant red for light mode, deep red for dark mode (foreground, general UI elements like icons or text)
        "hover": ("#E65C50", "#A40000"),  # Slightly darker red for hover (button backgrounds, etc.)
        "text_color": ("#5A1F1F", "#FFB3B3"),  # Dark maroon text for light mode, soft pinkish-red text for dark mode (body text, general content)
        "border_color": ("#FF9980", "#660000")  # Light coral red border for light mode, darker crimson border for dark mode (borders around input fields or cards)
    }
}

STYLING = {
    "gap" : 0.5,
    "corner-radius" : 0
}

PANNEL_STYLING = {
    "padx" : 8,
    "pady" : 8
}

#EDITING
#default values
DEFAULT_POS_VARS = {
    "ROTATE_DEFAULT" : 0,
    "ZOOM_DEFAULT" : 0,
    "FLIP_OPTIONS" : ["None","X","Y","Both"],
}

DEFAULT_COLOR_VARS = {
    "BRIGHTNESS_DEFAULT" : 1,
    "VIBRANCE_DEFAULT" : 1,
    "GRAYSCALE_DEFAULT" : False,
    "INVERT_DEFAULT" : False
}

DEFAULT_EFFECT_VARS = {
    "BLUR_DEFAULT" : 0,
    "CONTRAST_DEFAULT" : 0,
    "EFFECT_OPTIONS" : ["None","Emboss","FindEdges","Contour","EdgeEnhance"]
}

