# Project 1: Sort Hyphen-Separated Colors

def sort_colors(color_string):
    colors = color_string.split("-")
    
    colors.sort()
    return "-".join(colors)

print(sort_colors("green-red-yellow-black-white"))
print(sort_colors("PINK-BLUE-TAN-PURPLE"))
