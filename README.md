# image-to-grayscale-opencv

A simple Python and OpenCV script to convert color images to grayscale with options to either preview the result on screen or save it directly to your computer.

## Features
- Load any supported image from a local file path.
- Convert BGR images to grayscale using OpenCV (`cv2.COLOR_BGR2GRAY`).
- Interactive CLI prompt to either:
  - Preview the grayscale image in a pop-up window (`Y`).
  - Save the grayscale image to a specified path (`N`).

## Prerequisites
- Python 3.x
- OpenCV (`opencv-python`)

## Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/md-zihad-coder/image-to-grayscale-opencv.git](https://github.com/md-zihad-coder/image-to-grayscale-opencv.git)
   cd image-to-grayscale-opencv
   ```

2. **Install OpenCV:**
   ```bash
   pip install opencv-python
   ```

## Usage

Run the script from your terminal:
```bash
python src/image-to-grayscale-opencv.py
```

Follow the on-screen prompts:
1. Enter the full file path of the input image.
2. Type `Y` to view the grayscale image in a window, or `N` to save it to a new location.
   - If you choose `N`, provide the destination path (including the filename and extension, e.g., `output.jpg`).

## Project Structure
```text
image-to-grayscale-opencv/
├── src/
│   └── image-to-grayscale-opencv.py
└── README.md
```

## Author
**MD Zihad Islam**  
GitHub: [@md-zihad-coder](https://github.com/md-zihad-coder)
