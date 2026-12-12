import ipywidgets as widgets
from ipywidgets import GridspecLayout, Layout
from IPython.display import display

# --- CALCULATOR DISPLAY SETUP ---
# We use a Text widget to act as our calculator's digital screen.
# It is disabled so users can't type into it directly using their keyboard;
# they must click our graphical buttons.
display_screen = widgets.Text(
    value='',
    placeholder='0',
    description='',
    disabled=True,
    layout=Layout(width='250px', height='50px', margin='10px 0px')
)

# --- CALCULATOR STATE MANAGEMENT ---
# This variable maintains the math expression string as the user clicks buttons
current_expr = ""

# --- BUTTON CLICK CALLBACK FUNCTION ---
# This function triggers every time any button on the calculator grid is clicked.
def on_button_clicked(b):
    global current_expr
    button_val = b.description  # Identifies which button was clicked
    
    # Case 1: Clear button ('C') resets the memory and the screen
    if button_val == 'C':
        current_expr = ""
        display_screen.value = ""
        
    # Case 2: Equal button ('=') calculates the final mathematical result
    elif button_val == '=':
        try:
            # Swap visual operators with Python-executable operators ('x' -> '*', '÷' -> '/')
            eval_expr = current_expr.replace('x', '*').replace('÷', '/')
            if eval_expr:
                # Evaluate the string dynamically using Python's built-in eval()
                result = eval(eval_expr)
                
                # Format floats: convert .0 numbers to integers, otherwise round decimal places
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                elif isinstance(result, float):
                    result = round(result, 6)
                
                current_expr = str(result)
                display_screen.value = current_expr
        except ZeroDivisionError:
            # Provide a clean message instead of letting the application crash on zero division
            display_screen.value = "Error: Div by 0"
            current_expr = ""
        except Exception:
            # Handle other malformed mathematical syntax smoothly
            display_screen.value = "Error"
            current_expr = ""
            
    # Case 3: Numbers or operations are appended to the mathematical expression string
    else:
        current_expr += button_val
        display_screen.value = current_expr

# --- GRID SYSTEM FOR THE BUTTONS ---
# Setup a grid of 5 rows and 4 columns to construct a classic keypad layout
grid = GridspecLayout(5, 4, width='270px')

# Button layouts represented as a 2D matrix
buttons_layout = [
    ['7', '8', '9', '÷'],
    ['4', '5', '6', 'x'],
    ['1', '2', '3', '-'],
    ['C', '0', '=', '+']
]

# --- CONSTRUCT AND STYLE BUTTONS ---
# Loop through the button layout configuration matrix to generate and place each button
for row_idx, row in enumerate(buttons_layout):
    for col_idx, label in enumerate(row):
        # Color code buttons based on category (operators are orange, clear is red, numbers are neutral)
        if label in ['+', '-', 'x', '÷', '=']:
            btn_style = 'warning'  # Styled as orange/amber
        elif label == 'C':
            btn_style = 'danger'   # Styled as red
        else:
            btn_style = ''         # Standard grey style
            
        # Create individual button widget
        button = widgets.Button(
            description=label,
            button_style=btn_style,
            layout=Layout(width='60px', height='50px', margin='2px')
        )
        
        # Attach the shared click handler to this button
        button.on_click(on_button_clicked)
        
        # Place button in the correct grid cell
        grid[row_idx, col_idx] = button

# --- COMPOSE CALCULATOR CONTAINER ---
# Group the screen and keyboard vertically inside a boxed container with a rounded border
calculator = widgets.VBox(
    [display_screen, grid], 
    layout=Layout(
        align_items='center', 
        border='2px solid #ccc', 
        width='290px', 
        padding='10px', 
        border_radius='10px'
    )
)

# Render the finished interactive calculator GUI
display(calculator)
