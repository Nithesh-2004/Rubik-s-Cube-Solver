from tkinter import *
from tkinter import ttk
import timer
import solver
from PIL import Image, ImageTk  # Import PIL for image handling
import os

# Function to display information about notation in the Info tab
def show_info(tab):
    info_text = """
    ************************************************************************************************************************************************************************************************************************
    The 3x3 Rubik's Cube is one of the most popular twisty puzzles in the world. Invented in 𝟭𝟵𝟳𝟰 by 𝙀𝙧𝙣𝙤 𝙍𝙪𝙗𝙞𝙠, a Hungarian architect and professor, it has since become a global phenomenon, 
    inspiring speedcubing competitions, advanced solving methods, and countless variations.

        𝘽𝙖𝙨𝙞𝙘 𝙁𝙖𝙘𝙩𝙨 𝘼𝙗𝙤𝙪𝙩 𝙩𝙝𝙚 3𝙭3 𝙍𝙪𝙗𝙞𝙠'𝙨 𝘾𝙪𝙗𝙚:

            • Shape & Structure: It consists of 26 small cubes (cubies) arranged in a 3x3x3 structure.
            • 6 Center pieces (one per face, fixed in orientation)
            • 12 Edge pieces (between two centers)
            • 8 Corner pieces (where three edges meet)
            • Colors: Traditionally, it has six solid colors: white, yellow, red, orange, blue, and green.
            • Possible Combinations: There are 𝟰𝟯 𝗾𝘂𝗶𝗻𝘁𝗶𝗹𝗹𝗶𝗼𝗻 (𝟰𝟯,𝟮𝟱𝟮,𝟬𝟬𝟯,𝟮𝟳𝟰,𝟰𝟴𝟵,𝟴𝟱𝟲,𝟬𝟬𝟬) possible permutations of the cube.

        𝗛𝗼𝘄 𝘁𝗼 𝗦𝗼𝗹𝘃𝗲 𝘁𝗵𝗲 𝟯𝘅𝟯 𝗥𝘂𝗯𝗶𝗸'𝘀 𝗖𝘂𝗯𝗲 !
        Most beginners use the 𝗹𝗮𝘆𝗲𝗿-𝗯𝘆-𝗹𝗮𝘆𝗲𝗿 (𝗟𝗕𝗟) method, which involves:

            • White Cross (solving the edges of the first layer)
            • First Layer Corners (completing the white face)
            • Second Layer Edges (middle layer)
            • Yellow Cross (top layer edges)
            • OLL (Orientation of Last Layer) (matching all top face colors)
            • PLL (Permutation of Last Layer) (arranging the last layer pieces correctly)

        𝗦𝘁𝗲𝗽 𝟭: Solve the White Cross (First Layer Edges)
        Goal: Place the white edge pieces around the white center to form a cross.
            • Hold the cube with the white center on top (U face).
            • Find the white edges (pieces with white and another color).
            •  Match the side color of each edge with its corresponding center.
            • Move the edges to the top without disturbing other solved pieces.
           ✅ Result: White cross with all side colors matching their centers.

        𝗦𝘁𝗲𝗽 𝟮: Solve the White Corners (First Layer)
        Goal: Complete the white face by placing the white corners.
            • Look for white corner pieces (white + two other colors).
            • Position them below their correct spot (e.g., white-red-blue corner goes between red and blue centers).
            Use the algorithm:
                • Right side: R U R' U' (repeat until the corner is in place).
                • Left side: L' U' L U (repeat until the corner is in place).
               ✅ Result: Entire white face is solved, and the first layer is complete.

        𝗦𝘁𝗲𝗽 𝟯: Solve the Middle Layer (Second Layer Edges)
        Goal: Place the four edge pieces in the middle layer.
            • Look for edge pieces in the top layer that do not have yellow.
            • Align the edge with its matching center color.
            Use one of these algorithms:
                • Move to the left: U' L' U L U F U' F'
                • Move to the right: U R U' R' U' F' U F
               ✅ Result: First two layers (F2L) are complete.

        𝗦𝘁𝗲𝗽 𝟰: Solve the Yellow Cross (OLL - Orientation of Last Layer)
        Goal: Form a yellow cross on the top face.
        If you have:
            • Dot (no edges): F R U R' U' F'
            • Line (two edges opposite): F R U R' U' F'
            • L-shape (two edges adjacent): F U R U' R' F'
           ✅ Result: Yellow cross on top.

        𝗦𝘁𝗲𝗽 𝟱: Solve the Yellow Face (OLL)
        Goal: Make the entire top face yellow.
        If you have:
            • Two yellow corners: Hold one in the front-right and do: R U R' U R U2 R'
            • No yellow corners: Do the same algorithm until you get a yellow face.
           ✅ Result: Entire top face is yellow.

        𝗦𝘁𝗲𝗽 𝟲: Position the Last Layer Corners (PLL)
        Goal: Place the corners in the correct spots (colors may still be twisted).
            • Find a corner that's already correct (or do the algorithm once).
            • Use: U R U' L' U R' U' L (swap three corners).
           ✅ Result: All corners are in the right place (even if not rotated correctly).

        𝗦𝘁𝗲𝗽 𝟳: Orient the Last Layer Edges (PLL)
        Goal: Fix the remaining edge pieces to solve the cube.
            • If one edge is already correct, hold it at the back and do:
                R2 U R U R' U' R' U' R' U R'
            • If no edges are correct, do the algorithm once, then repeat.
           ✅ Result: The cube is fully solved! 
            
    ************************************************************************************************************************************************************************************************************************
    Rubik's Cube Notation:
    **************************************
    R: Right face clockwise
    L: Left face clockwise
    U: Upper face clockwise
    D: Down face clockwise
    F: Front face clockwise
    B: Back face clockwise
    
    Prime Notation:
    **************************************
    R': Right face counter clockwise
    L': Left face counter clockwise
    U': Upper face counter clockwise
    D': Down face counter clockwise
    F': Front face counter clockwise
    B': Back face counter clockwise
    
    Double Turn Notation:
    **************************************
    R2: Right face 180-degree turn
    L2: Left face 180-degree turn
    U2: Upper face 180-degree turn
    D2: Down face 180-degree turn
    F2: Front face 180-degree turn
    B2: Back face 180-degree turn
    
    """

    # Create a Frame to hold the Canvas and Scrollbar
    frame = Frame(tab)
    frame.pack(fill=BOTH, expand=True)

    # Create a Canvas with a Scrollbar
    canvas = Canvas(frame)
    scrollbar = Scrollbar(frame, orient=VERTICAL, command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    # Pack the Scrollbar and Canvas
    scrollbar.pack(side=RIGHT, fill=Y)
    canvas.pack(side=LEFT, fill=BOTH, expand=True)

    # Create a Frame inside the Canvas to hold the content
    content_frame = Frame(canvas)
    canvas.create_window((0, 0), window=content_frame, anchor="nw")

    # Add the text to the content_frame
    label = Label(content_frame, text=info_text, justify=LEFT, padx=10, pady=10, font=('Helvetica', 12))
    label.pack(fill=BOTH, expand=True)

    # Update the Canvas scroll region when content changes
    content_frame.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

    # Bind Mouse Wheel Scrolling (Optional)
    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind_all("<MouseWheel>", _on_mousewheel)

# Function to display notation images in the image notation Info tab
def show_notation_images(tab):
    # Dictionary to map notations to their descriptions
    notation_descriptions = {
        "R": "R: Right face clockwise",
        "L": "L: Left face clockwise",
        "U": "U: Upper face clockwise",
        "D": "D: Down face clockwise",
        "F": "F: Front face clockwise",
        "B": "B: Back face clockwise",
        "R'": "R': Right face counter clockwise",
        "L'": "L': Left face counter clockwise",
        "U'": "U': Upper face counter clockwise",
        "D'": "D': Down face counter clockwise",
        "F'": "F': Front face counter clockwise",
        "B'": "B': Back face counter clockwise",
        "R2": "R2: Right face 180-degree turn",
        "L2": "L2: Left face 180-degree turn",
        "U2": "U2: Upper face 180-degree turn",
        "D2": "D2: Down face 180-degree turn",
        "F2": "F2: Front face 180-degree turn",
        "B2": "B2: Back face 180-degree turn",
    }

    # Load and display images for each notation
    notations = ["R", "L", "U", "D", "F", "B", "R'", "L'", "U'", "D'", "F'", "B'", "R2", "L2", "U2", "D2", "F2", "B2"]
    for i, notation in enumerate(notations):
        try:
            # Construct the absolute path to the image
            base_dir = os.path.dirname(os.path.abspath(__file__))  # Get the directory of the script
            img_path = os.path.join(base_dir, "notations", f"{notation}.png")  # Construct the full path
            
            # Debug: Print the path to verify it's correct
            print(f"Loading image from: {img_path}")
            
            # Load the image
            img = Image.open(img_path)
             # Resize image if needed
            img = ImageTk.PhotoImage(img)
            
            # Create a frame to hold the image and its description
            frame = Frame(tab)
            frame.grid(row=i // 6, column=i % 6, padx=15, pady=15)
            
            # Display the image
            label_img = Label(frame, image=img)
            label_img.image = img  # Keep a reference to avoid garbage collection
            label_img.pack()
            
            # Display the notation description below the image
            description = notation_descriptions.get(notation, f"{notation}: Description not found")
            label_desc = Label(frame, text=description, font=('Helvetica', 10), wraplength=200)
            label_desc.pack()
        except FileNotFoundError:
            # If the image is not found, display an error message
            label = Label(tab, text=f"Image for {notation} not found", fg="red")
            label.grid(row=i // 6, column=i % 6, padx=15, pady=15)
        except Exception as e:
            # Handle other exceptions (e.g., permission errors, corrupted images)
            label = Label(tab, text=f"Error loading {notation}: {str(e)}", fg="red")
            label.grid(row=i // 6, column=i % 6, padx=15, pady=15)

if __name__ == "__main__":
    window = Tk()
    window.title("Rubik Cube")
    window.geometry("1366x768")
    
    # Create a notebook (tabs container)
    tabctrl = ttk.Notebook(window)
    
    # Create the existing tabs
    tabA = ttk.Frame(tabctrl)  # Solver tab
    tabB = ttk.Frame(tabctrl)  # Timer tab
    tabC = ttk.Frame(tabctrl)  # Image notation Info tab
    tabD = ttk.Frame(tabctrl)  # Info tab
    
    # Display solver in tabA
    x = Frame(tabA, width=950, height=670)
    x.place(relx=0.5, rely=0.5, anchor="center")
    solver.main(x)
    
    # Display timer in tabB
    y= Frame(tabB, width=950, height=670)
    y.place(relx=0.5, rely=0.5, anchor="center")
    timer.main(y)  
    
    # Display notation images in tabC
    z= Frame(tabC, width=1450, height=800)
    z.place(relx=0.5, rely=0.5, anchor="center")
    show_notation_images(z)
    
    # Display text-based info in tabD
    show_info(tabD)
    
    # Add tabs to the notebook
    tabctrl.add(tabA, text="Solver")
    tabctrl.add(tabB, text="Timer")
    tabctrl.add(tabC, text="Notation Images") 
    tabctrl.add(tabD, text="Info") 
    
    tabctrl.pack(anchor="center",expand=1, fill="both")
    window.mainloop()