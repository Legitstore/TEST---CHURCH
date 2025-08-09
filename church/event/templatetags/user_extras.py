# from django import template

# register = template.Library()

# def lighten_color(hex_color, factor=0.3):
#     """Lighten the given hex color by the given factor (0 to 1)."""
#     hex_color = hex_color.lstrip('#')
#     rgb = [int(hex_color[i:i+2], 16) for i in (0, 2, 4)]
#     lighter_rgb = [min(int(c + (255 - c) * factor), 255) for c in rgb]
#     return '#{:02X}{:02X}{:02X}'.format(*lighter_rgb)

# @register.filter
# def bg_color(initial):
#     color_map = {
#         'A': '#F44336', 'B': '#E91E63', 'C': '#9C27B0', 'D': '#673AB7',
#         'E': '#3F51B5', 'F': '#2196F3', 'G': '#03A9F4', 'H': '#00BCD4',
#         'I': '#009688', 'J': '#4CAF50', 'K': '#8BC34A', 'L': '#CDDC39',
#         'M': '#FFEB3B', 'N': '#FFC107', 'O': '#FF9800', 'P': '#FF5722',
#         'Q': '#795548', 'R': '#9E9E9E', 'S': '#607D8B', 'T': '#E57373',
#         'U': '#BA68C8', 'V': '#64B5F6', 'W': '#4DB6AC', 'X': '#AED581',
#         'Y': '#FFD54F', 'Z': '#A1887F'
#     }
#     # return color_map.get(initial.upper(), '#999999')  # Default gray
#     bg = color_map.get(initial.upper(), '#999999')
#     fg = lighten_color(bg, factor=0.6)
#     return {'bg': bg, 'fg': fg}



# templatetags/color_filters.py
from django import template

register = template.Library()



# def lighten_color(hex_color, factor=0.15):
#     """Slightly lighten the hex color for a soft, harmonious foreground color."""
#     hex_color = hex_color.lstrip('#')
#     rgb = [int(hex_color[i:i+2], 16) for i in (0, 2, 4)]
#     lighter_rgb = [min(int(c + (255 - c) * factor), 255) for c in rgb]
#     return '#{:02X}{:02X}{:02X}'.format(*lighter_rgb)

# def lighten_color(hex_color, factor=0.3):
#     """Lighten the given hex color by the given factor (0 to 1)."""
#     hex_color = hex_color.lstrip('#')
#     rgb = [int(hex_color[i:i+2], 16) for i in (0, 2, 4)]
#     lighter_rgb = [min(int(c + (255 - c) * factor), 255) for c in rgb]
#     return '#{:02X}{:02X}{:02X}'.format(*lighter_rgb)



# def lighten_color(hex_color, factor=0.5):
#     """Return a visually distinct color from the background by blending with another base color."""
#     hex_color = hex_color.lstrip('#')
#     rgb = [int(hex_color[i:i+2], 16) for i in (0, 2, 4)]

#     # Blend with teal (chosen for good contrast and uniqueness)
#     blend_rgb = [int((c + factor * 64) % 255) for c in rgb]
#     return '#{:02X}{:02X}{:02X}'.format(*blend_rgb)



# @register.filter
# def bg_color(initial):
#     color_map = {
#         'A': '#F44336', 'B': '#E91E63', 'C': '#9C27B0', 'D': '#673AB7',
#         'E': '#3F51B5', 'F': '#2196F3', 'G': '#03A9F4', 'H': '#00BCD4',
#         'I': '#009688', 'J': '#4CAF50', 'K': '#8BC34A', 'L': '#CDDC39',
#         'M': '#FFEB3B', 'N': '#FFC107', 'O': '#FF9800', 'P': '#FF5722',
#         'Q': '#795548', 'R': '#9E9E9E', 'S': '#607D8B', 'T': '#E57373',
#         'U': '#BA68C8', 'V': '#64B5F6', 'W': '#4DB6AC', 'X': '#AED581',
#         'Y': '#FFD54F', 'Z': '#A1887F'
#     }
#     bg = color_map.get(initial.upper(), '#999999')
#     fg = lighten_color(bg, factor=0.35)
#     return {'bg': bg, 'fg': fg}



from django import template

register = template.Library()

@register.filter
def bg_color(initial):
    # Define background color for each letter
    color_map = {
        'A': '#F44336',  # red
        'B': '#E91E63',  # pink
        'C': '#9C27B0',  # purple
        'D': '#673AB7',  # deep purple
        'E': '#3F51B5',  # indigo
        'F': "#E493F3",  # blue
        'G': "#F43E7B",  # light blue
        'H': '#026471',  # cyan
        'I': "#FA6031",  # teal
        'J': '#4CAF50',  # green
        'K': '#6DBB15',  # light green
        'L': '#CDDC39',  # lime
        'M': '#F06292',  # yellow
        'N': '#FFC107',  # amber
        'O': '#FF9800',  # orange
        'P': '#00ACC1',  # deep orange
        'Q': '#795548',  # brown
        'R': '#9E9E9E',  # grey
        'S': '#607D8B',  # blue grey
        'T': '#4DD0E1',  # light red
        'U': '#BA68C8',  # soft purple
        'V': '#AA7979',  # light blue
        'W': '#F06292',  # teal
        'X': '#AED581',  # light green
        'Y': '#FFD54F',  # light amber
        'Z': '#A1887F',  # soft brown
    }

    # Define distinct foreground (icon) color for each background
    fg_map = {
        'A': '#FF80AB',  # pink
        'B': "#F18FB0",  # deep violet
        'C': "#DA12E9",  # light pink
        'D': "#B856F5",  # teal
        # 'D': '#4DB6AC',  # teal
        'E': "#429AF9",  # orange ✅
        # 'F': "#5C89AE",  # light purple
        'F': '#E1BEE7',  # light purple
        'G': '#F06292',  # pink
        'H': "#00BCD4",  # brown
        # 'H': '#8D6E63',  # brown
        'I': '#FF8A65',  # coral
        # 'I': '#FF8A65',  # coral
        'J': '#81D4FA',  # light blue
        'K': "#C5F78C",  # soft orange
        'L': "#F9F667",  # blue grey
        # 'L': '#90A4AE',  # blue grey
        'M': "#E971F6",  # pink
        'N': "#F7E73B",  # sky blue
        'O': "#F6C337",  # purple
        'P': "#08EAF2",  # cyan
        'Q': "#AA7979",  # orange
        # 'Q': '#FF7043',  # orange
        'R': '#795548',  # light blue
        'S': "#3B5F6D",  # lime ✅
        'T': "#64EAF6",  # cyan
        'U': "#F51ACD",  # coral
        'V': "#C89380",  # brown
        'W': "#F284A8",  # pink
        'X': "#B1F960",  # orange
        'Y': "#F6F469",  # soft violet
        'Z': '#C89380',  # sky blue
    }
    # fg_map = {
    #     'A': '#FF80AB',  # pink
    #     'B': '#7C4DFF',  # deep violet
    #     'C': '#F48FB1',  # light pink
    #     'D': '#4DB6AC',  # teal
    #     'E': '#FF7043',  # orange
    #     'F': '#E1BEE7',  # light purple
    #     'G': '#F06292',  # pink
    #     'H': '#8D6E63',  # brown
    #     'I': '#FF8A65',  # coral
    #     'J': '#81D4FA',  # light blue
    #     'K': '#FFB74D',  # soft orange
    #     'L': '#90A4AE',  # blue grey
    #     'M': '#F06292',  # pink
    #     'N': '#4FC3F7',  # sky blue
    #     'O': '#BA68C8',  # purple
    #     'P': '#00ACC1',  # cyan
    #     'Q': '#FF7043',  # orange
    #     'R': '#03A9F4',  # light blue
    #     'S': '#DCE775',  # lime
    #     'T': '#4DD0E1',  # cyan
    #     'U': '#FF8A65',  # coral
    #     'V': '#A1887F',  # brown
    #     'W': '#F06292',  # pink
    #     'X': '#FF7043',  # orange
    #     'Y': '#9575CD',  # soft violet
    #     'Z': '#4FC3F7',  # sky blue
    # }

    initial = initial.upper()
    bg = color_map.get(initial, '#999999')
    fg = fg_map.get(initial, '#FFFFFF')  # fallback if not matched
    return {'bg': bg, 'fg': fg}
