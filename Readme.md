
# Python File Organizer

A beginner-friendly Python automation project that organizes files into folders based on their file extensions.

## Features

- Automatically organizes files into categories.
- Supports images, documents, videos, audio and code files.
- Places unknown file types into an Others folder.
- Prevents overwriting files with duplicate names.
- Preview mode to see changes before moving files.
- Uses Python's built-in libraries.

## Technologies Used

- Python
- pathlib
- shutil

## How to Run

1. Clone this repository:

   git clone YOUR_REPOSITORY_URL

2. Open the project folder.

3. Run:

   python organizer.py

4. Enter the folder path you want to organize.

5. Choose whether to preview the changes first.

## Example

Before:

    Downloads/
        photo.jpg
        notes.pdf
        song.mp3
        script.py

After:

    Downloads/
        Images/
            photo.jpg
        Documents/
            notes.pdf
        Audio/
            song.mp3
        Code/
            script.py

## Future Improvements

- Support custom file categories.
- Add a graphical user interface.
- Add recursive folder organization.
- Improve duplicate file handling.

## Author

Created as a Python learning project.
