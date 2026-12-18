# QUINOTES – A Calendar-Based Desktop Note-Taking Application

QUINOTES is a desktop note-taking application developed with Python. It provides a simple workspace for writing date-based notes, viewing a calendar, inserting images, and exporting notes as PDF files.

The application combines a graphical user interface with local JSON storage, making it a small project that demonstrates desktop application development and file handling in Python.

## Features

- **Calendar-Based Notes:** Select a date from the calendar to create or view the note associated with that day.
- **Live Digital Clock:** Displays the current time and refreshes automatically every second.
- **Text Editor:** Write and edit notes in the main text area.
- **Bullet Point Mode:** Enable bullet mode to automatically insert a bullet when starting a new line.
- **Image Insertion:** Choose an image and insert it into the note. Supported file types are PNG, JPG, JPEG, and GIF.
- **Local Data Storage:** Save note text and image file references in a local `notes.json` file.
- **PDF Export:** Export note text to PDF, choose a font and font size, and select an image to include in the generated document.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Desktop graphical user interface |
| tkcalendar | Calendar widget for date selection |
| Pillow (PIL) | Image loading, resizing, and display |
| FPDF | PDF document generation |
| JSON | Local note storage |

## Application Workflow

1. Launch QUINOTES.
2. Select a date using the calendar.
3. Write a note in the text editor.
4. Optionally enable bullet point mode or insert an image.
5. Select **Save Note** to store the note locally.
6. Select **Save as PDF**, choose a font and font size, and follow the prompts to export the note as a PDF. The current export flow also lets you select an image to include in the PDF.

## Project Structure

```text
QUINOTES/
├── Program.py       # Main application source code
├── icon.png         # Application window icon (required)
└── notes.json       # Local notes file (generated when a note is saved)
```

`notes.json` is created in the application's working directory when a note is saved. Keep `icon.png` in the same directory as `Program.py`, because the application loads this file when it starts.

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2. Install the required packages

```bash
pip install tkcalendar pillow fpdf2
```

Tkinter is included with many standard Python installations. On some Linux distributions, it may need to be installed separately through the operating system's package manager.

### 3. Run the application

Make sure `Program.py` and `icon.png` are in the same directory, then run:

```bash
python Program.py
```

## Data Storage

Notes are stored locally in `notes.json`. Each saved entry contains the note text and references to image files selected by the user.

The application stores image paths rather than copying image files into the project. Therefore, the original image files need to remain at their saved locations to be available when the note is reopened.

## Current Implementation Notes

- The application expects an `icon.png` file in its working directory.
- Image references are stored as local file paths. Moving or deleting an original image can prevent it from being loaded later.
- The current note-loading routine restores saved images after the note text, so their original positions within the text are not fully preserved.
- The PDF export font configuration uses Windows font file paths for several fonts. Some font choices may need adjustment on non-Windows operating systems.
- The current save routine requires note text; an image-only entry is not saved.

## Project Purpose

This project explores the development of a desktop productivity tool using Python. It brings together GUI design, calendar interaction, local file management, image handling, and PDF generation in one application.
