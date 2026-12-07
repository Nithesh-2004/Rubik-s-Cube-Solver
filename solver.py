from tkinter import *
import moves
import cube
import kociemba
from PIL import Image, ImageTk, ImageDraw, ImageFont
import os
import glob

def show(side):
    surr = {
        0: "2435",
        1: "2534",
        2: "1405",
        3: "0415",
        4: "2130",
        5: "2031",
    }.get(side, dispcube)

    side = cols[side]

    face = {
        cols[0]: cube.green,
        cols[1]: cube.blue,
        cols[2]: cube.white,
        cols[3]: cube.yellow,
        cols[4]: cube.red,
        cols[5]: cube.orange,
    }.get(side)
    
    n = 0
    for i in range(9):
        colour = {
            "g": cols[0],
            "b": cols[1],
            "w": cols[2],
            "y": cols[3],
            "r": cols[4],
            "o": cols[5],
        }.get(face[int(n/3)][int(n%3)])
        
        buts[i].config(bg=colour, state="disabled")
        buts[i].grid(row=int(n/3), column=int(n%3), padx=2, pady=2)
        n += 1

    Button(dispcube, width=6, height=3, bg=cols[int(surr[0])], state=DISABLED).grid(row=0, column=2, pady=40)
    Button(dispcube, width=6, height=3, bg=cols[int(surr[1])], state=DISABLED).grid(row=2, column=4, padx=40)
    Button(dispcube, width=6, height=3, bg=cols[int(surr[2])], state=DISABLED).grid(row=4, column=2, pady=40)
    Button(dispcube, width=6, height=3, bg=cols[int(surr[3])], state=DISABLED).grid(row=2, column=0, padx=40)

def display_solution_slideshow(solution):
    solution_window = Toplevel()
    solution_window.title("Solution Steps")
    solution_window.geometry("800x600")
    
    moves = solution.split()
    images = []
    
    # Create notations directory if it doesn't exist
    os.makedirs("notations", exist_ok=True)
    
    # Try to load a font for the placeholder images
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
    
    for move in moves:
        img_path = f"notations/{move}.png"
        try:
            if not os.path.exists(img_path):
                # Create a placeholder image
                img = Image.new('RGB', (300, 300), color='#333333')
                draw = ImageDraw.Draw(img)
                # Draw a border
                draw.rectangle([0, 0, 399, 399], outline="#FFFFFF", width=5)
                # Add move text
                draw.text((200, 200), move, fill="#FFFFFF", font=font, anchor="mm")
                img.save(img_path)
            
            img = Image.open(img_path)
            img = img.resize((300, 300), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            images.append((photo, move))
        except Exception as e:
            print(f"Error loading image for {move}: {e}")
            img = Image.new('RGB', (300, 300), color='#333333')
            draw = ImageDraw.Draw(img)
            draw.rectangle([0, 0, 399, 399], outline="#FFFFFF", width=5)
            draw.text((200, 200), move, fill="#FFFFFF", font=font, anchor="mm")
            photo = ImageTk.PhotoImage(img)
            images.append((photo, move))
    
    if not images:
        Label(solution_window, text="No solution steps available", font=('Arial', 14)).pack()
        return
    
    frame = Frame(solution_window)
    frame.pack(fill=BOTH, expand=True)
    
    img_label = Label(frame, image=images[0][0])
    img_label.pack(pady=10)
    
    move_label = Label(frame, text=f"Step 1/{len(moves)}: {images[0][1]}", font=('Arial', 14))
    move_label.pack()
    
    nav_frame = Frame(frame)
    nav_frame.pack(pady=10)
    
    current_index = 0
    
    def update_image(index):
        nonlocal current_index
        current_index = index
        if 0 <= current_index < len(images):
            img_label.config(image=images[current_index][0])
            move_label.config(text=f"Step {current_index+1}/{len(moves)}: {images[current_index][1]}")
    
    def prev_image():
        if current_index > 0:
            update_image(current_index - 1)
    
    def next_image():
        if current_index < len(images) - 1:
            update_image(current_index + 1)
    
    Button(nav_frame, text="Previous", command=prev_image).grid(row=0, column=0, padx=10)
    Button(nav_frame, text="Next", command=next_image).grid(row=0, column=1, padx=10)
    
    # Keyboard navigation
    def key_press(event):
        if event.keysym == 'Left':
            prev_image()
        elif event.keysym == 'Right':
            next_image()
    
    solution_window.bind('<Left>', key_press)
    solution_window.bind('<Right>', key_press)
    
    # Keep reference to images
    img_label.images = [img[0] for img in images]

def solve(opt):
    opt.config(state="normal")
    try:
        solution = kociemba.solve(current_state())
        opt.delete(0, END)
        opt.insert(0, solution)
        display_solution_slideshow(solution)
    except Exception as e:
        print(f"Error solving cube: {e}")
        opt.delete(0, END)
        opt.insert(0, "INVALID CUBE INPUT")
    opt.config(state="readonly")

def reset(opt, mode):
    opt.config(state="normal")
    opt.delete(0, END)
    opt.config(state="readonly")
    for i in range(3):
        for j in range(3):
            cube.green[i][j] = "g"
    for i in range(3):
        for j in range(3):
            cube.blue[i][j] = "b"
    for i in range(3):
        for j in range(3):
            cube.white[i][j] = "w"
    for i in range(3):
        for j in range(3):
            cube.yellow[i][j] = "y"
    for i in range(3):
        for j in range(3):
            cube.red[i][j] = "r"
    for i in range(3):
        for j in range(3):
            cube.orange[i][j] = "o"
    if not mode.get():
        show(0)
    else:
        show(0)
        edit()

def browse(mode):
    if not mode.get():
        for i in buts:
            i.config(state="disabled")
    for i in selectors:
        i.config(text="")

def selected_colour(mode, c):
    browse(mode)
    global selected
    selected = c
    if not mode.get():
        show(selected)
    else:
        selectors[c].config(text="~")

def edit():
    for i in range(9):
        buts[i].config(state="normal", command=lambda i=i: edit_colour(i))

def edit_colour(i):
    cur = buts[4].cget('bg')
    face = {
        cols[0]: cube.green,
        cols[1]: cube.blue,
        cols[2]: cube.white,
        cols[3]: cube.yellow,
        cols[4]: cube.red,
        cols[5]: cube.orange,
    }.get(cur)
    
    color_map = {
        cols[0]: "g",
        cols[1]: "b",
        cols[2]: "w",
        cols[3]: "y",
        cols[4]: "r",
        cols[5]: "o",
    }
    
    face[int(i/3)][int(i%3)] = color_map[cols[selected]]
    buts[i].config(bg=cols[selected])

def current_state():
    state = ""
    for i in cube.white:
        for j in i:
            state += selecttext(j)
    for i in cube.red:
        for j in i:
            state += selecttext(j)
    for i in cube.green:
        for j in i:
            state += selecttext(j)
    for i in cube.yellow:
        for j in i:
            state += selecttext(j)
    for i in cube.orange:
        for j in i:
            state += selecttext(j)
    for i in cube.blue:
        for j in i:
            state += selecttext(j)
    return state

def selecttext(c):
    return {
        "w": "U",
        "r": "R",
        "y": "D",
        "o": "L",
        "g": "F",
        "b": "B",
    }.get(c, "?")

def main(root):
    global cols, selected, buts, selectors, dispcube
    cols = ["green", "blue", "white", "yellow", "red", "orange"]
    selected = 0

    # Create notation images directory if it doesn't exist
    os.makedirs("notations", exist_ok=True)
    
    title = LabelFrame(root, padx=300)
    dispcube = LabelFrame(root, padx=10, pady=15, text="Current State Of Cube")
    modeSel = LabelFrame(root, padx=60, pady=10, text="Select Mode")
    colourSel = LabelFrame(root, padx=35, pady=10, text="Pick A Colour")
    scramble = LabelFrame(root, text="Scramble(Green Front white Top)")
    options = LabelFrame(root, text="Options", padx=80, pady=10)
    output = LabelFrame(root, padx=2, pady=2, text="Solution(Green Front white Top)")

    title.grid(row=0, column=0, columnspan=2, padx=10, pady=10)
    dispcube.grid(row=1, column=0, rowspan=4, padx=10)
    modeSel.grid(row=1, column=1, padx=10)
    colourSel.grid(row=2, column=1, padx=10, pady=5)
    scramble.grid(row=3, column=1)
    options.grid(row=4, column=1, padx=10)
    output.grid(row=5, column=0, padx=10, pady=10)

    Label(title, text="RUBIK CUBE SOLVER", pady=3).grid(row=0, column=0)

    mode = IntVar()
    Radiobutton(modeSel, text="Browse Sides", variable=mode, value=0, command=lambda: browse(mode)).pack(anchor=W)
    Radiobutton(modeSel, text="Edit Side", variable=mode, value=1, command=edit).pack(anchor=W)

    selectors = [
        Button(colourSel, width=6, height=2, bg=cols[0], command=lambda: selected_colour(mode, 0)),
        Button(colourSel, width=6, height=2, bg=cols[1], command=lambda: selected_colour(mode, 1)),
        Button(colourSel, width=6, height=2, bg=cols[2], command=lambda: selected_colour(mode, 2)),
        Button(colourSel, width=6, height=2, bg=cols[3], command=lambda: selected_colour(mode, 3)),
        Button(colourSel, width=6, height=2, bg=cols[4], command=lambda: selected_colour(mode, 4)),
        Button(colourSel, width=6, height=2, bg=cols[5], command=lambda: selected_colour(mode, 5)),
    ]
    selectors[0].grid(row=0, column=0, padx=5, pady=2)
    selectors[1].grid(row=0, column=1, padx=5, pady=2)
    selectors[2].grid(row=1, column=0, padx=5, pady=2)
    selectors[3].grid(row=1, column=1, padx=5, pady=2)
    selectors[4].grid(row=2, column=0, padx=5, pady=2)
    selectors[5].grid(row=2, column=1, padx=5, pady=2)

    Button(scramble, width=2, text="R", command=lambda: [moves.R(), show(selected)]).grid(row=0, column=0)
    Button(scramble, width=2, text="L", command=lambda: [moves.L(), show(selected)]).grid(row=0, column=1)
    Button(scramble, width=2, text="F", command=lambda: [moves.F(), show(selected)]).grid(row=0, column=2)
    Button(scramble, width=2, text="B", command=lambda: [moves.B(), show(selected)]).grid(row=0, column=3)
    Button(scramble, width=2, text="U", command=lambda: [moves.U(), show(selected)]).grid(row=0, column=4)
    Button(scramble, width=2, text="D", command=lambda: [moves.D(), show(selected)]).grid(row=0, column=5)
    Button(scramble, width=2, text="R'", command=lambda: [moves.r(), show(selected)]).grid(row=1, column=0)
    Button(scramble, width=2, text="L'", command=lambda: [moves.l(), show(selected)]).grid(row=1, column=1)
    Button(scramble, width=2, text="F'", command=lambda: [moves.f(), show(selected)]).grid(row=1, column=2)
    Button(scramble, width=2, text="B'", command=lambda: [moves.b(), show(selected)]).grid(row=1, column=3)
    Button(scramble, width=2, text="U'", command=lambda: [moves.u(), show(selected)]).grid(row=1, column=4)
    Button(scramble, width=2, text="D'", command=lambda: [moves.d(), show(selected)]).grid(row=1, column=5)
    Button(scramble, width=2, text="R2", command=lambda: [moves.R2(), show(selected)]).grid(row=2, column=0)
    Button(scramble, width=2, text="L2", command=lambda: [moves.L2(), show(selected)]).grid(row=2, column=1)
    Button(scramble, width=2, text="F2", command=lambda: [moves.F2(), show(selected)]).grid(row=2, column=2)
    Button(scramble, width=2, text="B2", command=lambda: [moves.B2(), show(selected)]).grid(row=2, column=3)
    Button(scramble, width=2, text="U2", command=lambda: [moves.U2(), show(selected)]).grid(row=2, column=4)
    Button(scramble, width=2, text="D2", command=lambda: [moves.D2(), show(selected)]).grid(row=2, column=5)

    Button(options, width=10, text="RESET CUBE", command=lambda: reset(opt, mode)).grid(row=0, column=0)
    Button(options, width=17, text="GENERATE SOLUTION", command=lambda: solve(opt)).grid(row=1, column=0)

    opt = Entry(output, width=71, state="readonly")
    opt.grid(row=0, column=0)

    ex = Button(root, text="EXIT", command=root.destroy)
    ex.grid(row=5, column=1, padx=10, pady=10, sticky=W+E)

    holder = LabelFrame(dispcube, bg="black")
    holder.grid(row=1, column=1, rowspan=3, columnspan=3)

    buts = [
        Button(holder, width=6, height=3),
        Button(holder, width=6, height=3),
        Button(holder, width=6, height=3),
        Button(holder, width=6, height=3),
        Button(holder, width=6, height=3),
        Button(holder, width=6, height=3),
        Button(holder, width=6, height=3),
        Button(holder, width=6, height=3),
        Button(holder, width=6, height=3)
    ]
    show(selected)

if __name__ == "__main__":
    root = Tk()
    main(root)
    root.mainloop()