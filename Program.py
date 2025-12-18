import json
from tkinter import *
from tkinter import ttk, filedialog
from tkinter.messagebox import showinfo
from tkcalendar import Calendar
from datetime import datetime
from fpdf import FPDF
import time
from tkinter import PhotoImage
from PIL import Image, ImageTk
import os
import tempfile

# Main window
w = Tk()
w.title("QUINOTES")
w.geometry("790x480")
w.configure(bg="white")

# Icon aplikasi
icon = PhotoImage(file="icon.png")
w.iconphoto(True, icon)


# Set tanggal
selected_date = StringVar()
current_date = datetime.now().strftime("%A, %d %B %Y")
selected_date.set(current_date)

date_label = Label(w, 
                    textvariable=selected_date, 
                    font=("Times", 13, "bold"), 
                    bg="white")
date_label.pack()

# Frame untuk memasukkan teks
main_frame = Frame(w)
main_frame.pack(fill=BOTH, 
                expand=True)

# Text box
note_entry = Text(main_frame, 
                    font=("Times", 14), 
                    width=60, height=20, 
                    bg='white', fg='black')
note_entry.grid(row=0, column=0)

# Frame untuk tombol
button_frame = Frame(w)
button_frame.pack(pady=10)

# Tombol dengan ukuran yang sama
button_width = 20  # Lebar tombol 
button_height = 1  # Tinggi tombol

# Fungsi untuk load image dan menyimpannya ke file sementara
def load_image():
    global image_data
    image_path = filedialog.askopenfilename(filetypes=[("Image files", 
                                            "*.png;*.jpg;*.jpeg;*.gif")])
    if image_path:
        try:
            # Menggunakan module PIL untuk membuka dan 
            # mengonversi gambar menjadi format yang bisa ditampilkan di Tkinter
            img = Image.open(image_path)
            img = img.resize((100, 100))  # Resize gambar
            img_tk = ImageTk.PhotoImage(img)
        
            # Masukkan gambar ke dalam note
            note_entry.image_create(INSERT, image=img_tk)
            note_entry.insert(INSERT, '\n')  # Memasukkan baris baru setelah gambar

            # Menyimpan gambar agar tidak dihapus oleh garbage collection
            note_entry.image = img_tk
        
            # Menyimpan gambar untuk disave nanti
            cursor_position = note_entry.index(INSERT)
            image_data.append((cursor_position, image_path))  # Save posisi 
                                                              #dan file path
        except Exception as e:
            print(f"Error loadgin images: {e}")

        # Simpan gambar ke file sementara
        temp_dir = tempfile.gettempdir()
        temp_image_path = os.path.join(temp_dir, "temp_image.png")
        img.save(temp_image_path)
        return temp_image_path  # Mengembalikan path 
                                # gambar sementara

# Dict untuk menyimpan sesuai dengan tanggal
notes_dict = {}

# Dict untuk menyimpan gambar pada posisi
image_data = []

# Load saved notes ketika program dimulai
def load_notes():
    try:
        with open("notes.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

notes_dict = load_notes()

# Fungsi untuk mengupdate tanggal dan load notes
def update_date(event=None):
    global image_data
    # Tanggal hari ini (jika belum ada tanggal yang dipilih)
    selected = cal.get_date()if cal.get_date()else datetime.now().strftime("%m/%d/%y")
    formatted_date = datetime.strptime(selected, "%m/%d/%y").strftime("%A, %d %B %Y")
    selected_date.set(formatted_date)

     # Bersihkan teks dan image di note entry
    note_entry.delete("1.0", END)
    image_data=[] #reset the image

    # Load note jika sudah ada note di tanggal tersebut
    if formatted_date in notes_dict:
        note_data=notes_dict[formatted_date]
        if isinstance(note_data, dict) and "text" in note_data:
            note_entry.insert("1.0", note_data["text"])

        # Load the images dari data yang sudah disave jika ada
        if isinstance(note_data, dict) and "images" in note_data:
            for _, img_path in note_data["images"]:
                try:
                    # Open dan resize image
                    img = Image.open(img_path)
                    img = img.resize((100, 100))

                    # Convert image agar compatible
                    img_tk = ImageTk.PhotoImage(img)
                    note_entry.image_create(INSERT, image=img_tk)  # Insert image into the note
                    note_entry.insert(INSERT, '\n')  # Add a newline after the image

                    # Keep a reference to prevent garbage collection
                    note_entry.image = img_tk
                except FileNotFoundError:
                    print(f"Image not found: {img_path}")
    else:
        note_entry.delete("1.0", END)  # Clear the text area if no note is saved

# Add kalender di sebelah kanan
cal_frame = Frame(main_frame)
cal_frame.grid(row=0, column=1, sticky=N, padx=10, pady=10)

cal = Calendar(cal_frame, selectmode='day', date_pattern='mm/dd/yy',
                background="gold", 
               foreground="black", 
               selectbackground="darkblue", 
               selectforeground="white",
               headerbackground="darkblue",
               headerfont=("Arial", 10, "bold"),
               showweeknumbers=False)
cal.pack()

# Bind the event when a date is clicked on the calendar
cal.bind("<<CalendarSelected>>", update_date)

def update_clock():
    current_time = time.strftime("%H:%M:%S")  # Get current time in HH:MM:SS format
    clock_label.config(text=current_time)  # Update the clock label
    clock_label.after(1000, update_clock)  # Update the clock every second

# Add a label for the clock below the calendar
clock_label = Label(cal_frame, font=("Helvetica", 14), fg="black", bg="#f0f0f0")
clock_label.pack(pady=10)

# Start the clock when the program starts
update_clock()

# Tombol untuk load image ke dalam note
load_image_button = Button(cal_frame, text="Insert Image into Note", font="Times 12 bold",
 width=button_width, height=button_height, command=load_image, fg='black', bg='#EAD998', 
 activebackground='darkblue', activeforeground='white')
#load_image_button.grid(row=0,column=0,padx=5,pady=5)
load_image_button.pack(pady=5)

# Function to insert bullet point at the next line below the current cursor position
bullet_added = False  
# Flag to track if bullet point is active
bullet_mode_active = False

# Function to toggle bullet mode
def toggle_bullet_mode():
    global bullet_mode_active
    bullet_mode_active = not bullet_mode_active  # Toggle bullet mode
    if bullet_mode_active:
        # showinfo("Bullet Mode", "Bullet mode is ON. Press Enter to add bullets.")
        note_entry.insert(INSERT,"• ")
        bullet_button.configure(bg="#FAC898",activebackground="#ff964f")
    else:
        # showinfo("Bullet Mode", "Bullet mode is OFF.")
        bullet_button.configure(bg="#FDFD96", fg='black')

def insert_bullet_points(event=None):
    global bullet_added
    bullet = '\u2022'
    cursor_position = note_entry.index(INSERT)

    # Insert bullet point and move cursor to the right of it
    note_entry.insert(f"{cursor_position.split('.')[0]}.{int(cursor_position.split('.')[1])+1}", f"{bullet} ")
    bullet_added = True  # Set the flag to True

    # Move the cursor to the right of the bullet point
    note_entry.mark_set(INSERT, f"{cursor_position.split('.')[0]}.{int(cursor_position.split('.')[1])+1} ")
    note_entry.see(INSERT)  # Scroll to make the cursor visible if needed

# Button to add bullet points
def insert_bullet_points():
    bullet = '\u2022'
    note_entry.insert(END, f"{bullet}")

bullet_button = Button(cal_frame, text="Bullet Points", font="Times 12 bold",
 width=button_width, height=button_height, command=toggle_bullet_mode, 
 bg="#FDFD96", fg="black")
#bullet_button.grid(row=0,column=1,padx=5,pady=5)
bullet_button.pack(pady=5)

# Function to handle Enter key for adding bullet points automatically
def handle_enter(event):
    global bullet_mode_active
    if bullet_mode_active:
        # Insert a newline character
        note_entry.insert(INSERT, '\n• ')
        return "break"  # Prevent default behavior of the Enter key
    else:
        return None

# Add the default bullet when creating a new note
def insert_default_bullet():
    note_entry.insert(END, '• ')

# Bind Enter key to the Text widget
note_entry.bind("<Return>", handle_enter)

# Initialize with a default bullet
insert_default_bullet()

# Function to save note
def save_note():
    global image_data
    note = note_entry.get("1.0", END).strip()
    if not note:  # don't save empty note
        return

    # Save note to the dictionary for the selected date
    notes_dict[selected_date.get()] = {
        "text": note,
        "images": image_data
    }

    # Save the updated notes to the JSON file
    with open("notes.json", "w") as file:
        json.dump(notes_dict, file)

    showinfo("Note Saved", f"Note for {selected_date.get()} has been saved.")

# Save button
save_button = Button(cal_frame, text="Save Note", font="Times 12 bold", 
width=button_width, height=button_height, command=save_note, bg="#FAA0A0", 
fg='black', activebackground="#FF6961", activeforeground='black')
#save_button.grid(row=1,column=0,padx=5,pady=5)
save_button.pack(pady=5)

# Function to save note with font selection as PDF
def save_note_as_pdf():
    note = note_entry.get("1.0", END).strip()
    if not note:  # don't save empty note
        return
  
    # Show font and size selection window
    font_window = Toplevel(w)
    font_window.title("Choose Font and Size")
    font_window.geometry("300x250")

    # Dropdown for font selection
    Label(font_window, text="Select Font", font="Times 12 bold").pack(pady=5)
    available_fonts = [
        "Arial", "Courier", "Times New Roman", "Calibri", "Gabriola", "Ink Free", 
        "Monotype Corsiva", "Forte", "Brush Script MT", "Century Schoolbook", 
        "Comic Sans MS", "Harrington", "Juice ITC", "Kristen ITC", "Lucida Console", 
        "Papyrus", "Rage Italic", "Vivaldi"
    ]
    font_var = StringVar(value="Arial")
    font_dropdown = ttk.Combobox(font_window, textvariable=font_var, 
                                 values=available_fonts, state="readonly")
    font_dropdown.pack(pady=10)

    # Dropdown for size selection
    Label(font_window, text="Select Font Size", font="Times 12 bold").pack(pady=5)
    available_sizes = [9, 10, 11, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 
                       36, 38, 40, 42, 44, 46, 48, 50]
    size_var = IntVar(value=9)
    size_dropdown = ttk.Combobox(font_window, textvariable=size_var, 
                                 values=available_sizes, state="readonly")
    size_dropdown.pack(pady=10)

    # Function to save the note as PDF with date and time
    def apply_and_save():
        selected_font = font_var.get()
        selected_size = size_var.get()

        # Get current date and time
        current_datetime = datetime.now().strftime("%A, %d %B %Y %H:%M:%S")

        # Open file save dialog to choose where to save the file
        selected_date_str = selected_date.get().replace(", ", "_").replace(" ", "_")  # Format tanggal untuk nama file
        file_path = filedialog.asksaveasfilename(defaultextension=".pdf", 
                                                 initialfile=f"Agenda_{selected_date_str}.pdf",
                                                 filetypes=[("PDF files", "*.pdf"), 
                                                           ("All files", "*.*")])

        if file_path:  # Only proceed if a valid file path is selected
            pdf = FPDF()
            
            # Check if external font file exists
            font_paths = {
                "Arial": r'C:\Windows\Fonts\arial.ttf',
                "Times New Roman": r'C:\Windows\Fonts\times.ttf',
                "Courier": r'C:\Windows\Fonts\cour.ttf',
                "Calibri": r'C:\Windows\Fonts\calibri.ttf',
                "Gabriola": r'C:\Windows\Fonts\Gabriola.ttf',
                "Ink Free": r'C:\Windows\Fonts\Inkfree.ttf',
                "Monotype Corsiva": r'C:\Windows\Fonts\MTCORSVA.TTF',
                "Forte": r'C:\Windows\Fonts\FORTE.TTF',
                "Brush Script MT": r'C:\Windows\Fonts\BRUSHSCI.TTF',
                "Century Schoolbook": r'C:\Windows\Fonts\CENSCBK.TTF',
                "Comic Sans MS": r'C:\Windows\Fonts\comic.ttf',
                "Harrington": r'C:\Windows\Fonts\HARNGTON.TTF',
                "Juice ITC": r'C:\Windows\Fonts\JUICE___.TTF',
                "Kristen ITC": r'C:\Windows\Fonts\ITCKRIST.TTF',
                "Lucida Console": r'C:\Windows\Fonts\lucon.ttf',
                "Papyrus": r'C:\Windows\Fonts\PAPYRUS.TTF',
                "Rage Italic": r'C:\Windows\Fonts\RAGE.TTF',
                "Vivaldi": r'C:\Windows\Fonts\Vivaldi.ttf',
            }

            # Add font
            if selected_font in font_paths:
                pdf.add_font(selected_font, '', font_paths[selected_font], uni=True)
                pdf.set_font(selected_font, size=selected_size)
            else:
                pdf.set_font(selected_font, size=selected_size)

            pdf.add_page()

            # Get the note text and prepend the date to it
            note = note_entry.get("1.0", END).strip()
            if note:  # Check if the note is not empty
                note = f"Agenda: {selected_date_str}\n Saved on: {current_date}\n {note}"  # Menambahkan tanggal ke catatan

            # Add text to the PDF
            pdf.set_font(selected_font, size=selected_size)
            pdf.multi_cell(0, 10, note)
            # Insert image if any was added
            image_path = load_image()  # Get the path of the image
            if image_path:
                pdf.image(image_path)  # Adjust position and size as needed

            # Save the PDF
            pdf.output(file_path)

            font_window.destroy()  # Close the font selection window
            showinfo(f"PDF Saved, Your note has been saved as a PDF.")

    # Button to save PDF
    save_pdf_button = Button(font_window, text="Save PDF", font="Times 12 bold", command=apply_and_save)
    save_pdf_button.pack(pady=10)

# Button to save the note as PDF
save_pdf_button = Button(cal_frame, text="Save as PDF", font="Times 12 bold", 
width=button_width, height=button_height, command=save_note_as_pdf, bg='lightblue', 
fg='black', activebackground='#EEE8AA', activeforeground='black')
#save_pdf_button.grid(row=1,column=1,padx=5,pady=5)
save_pdf_button.pack(pady=5)

# Call update_date function to load today's notes after loading notes from the file
update_date()

# Change "View Notes" to "Close" and add the functionality to quit the program
def close_program():
    w.quit()  # Close the main window and exit the program

close_button = Button(cal_frame, text="Close", font="Times 12 bold", bg="red", 
width=button_width, height=button_height, command=close_program, fg='white', 
activebackground='maroon', activeforeground='white')
#close_button.grid(row=2,column=0,columnspan=2,pady=5)
close_button.pack(pady=5)

# Run the Tkinter main loop
w.mainloop()