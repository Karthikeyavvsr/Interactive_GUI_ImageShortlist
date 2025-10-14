# Interactive Image Review & Approval Tool

> A professional GUI-based tool for reviewing, approving, and managing AI-enhanced product images for the GlenenAI Kiosk project.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

## 🎯 Project Overview

Built for the **GlenenAI Kiosk** project, this tool streamlines the process of reviewing and selecting the best product images from AI-enhanced versions. It provides an intuitive interface for comparing original images with AI background-removed versions, making it easy to ensure only the highest quality images are used in production.

## ✨ Features

### Interactive Review Interface
- **Side-by-Side Comparison**: View AI-enhanced images alongside originals
- **Three Approval Options**:
  - ✅ **Approve** - Accept AI-enhanced version
  - 🔄 **Use Original** - Prefer original image over AI version
  - ⚠️ **Needs Work** - Flag for re-enhancement with detailed notes
- **Easy Option Switching**: Change your decision before submitting
- **Keyboard Shortcuts**: Lightning-fast navigation and approval workflow

### Smart Organization
- **Automatic File Management**: Approved images automatically organized into `Final_Images/` directory
- **Flagged Image Tracking**: Images needing work saved to `Needs_Work/` with notes
- **Progress Persistence**: Resume review sessions from where you left off
- **JSON Data Export**: Review decisions and notes saved in structured format

### Batch Re-Enhancement
- **Notes-Driven Enhancement**: Automatically applies targeted improvements based on review notes
- **Smart Strategy Detection**: Keywords in notes trigger specific enhancement techniques
- **Iterative Workflow**: Review, flag, enhance, and review again until perfect

### Reporting & Analytics
- **HTML Reports**: Visual statistics and breakdowns
- **Progress Tracking**: Real-time stats on approved, flagged, and pending images
- **Notes Compilation**: All feedback organized for batch processing

## 🚀 Getting Started

### Prerequisites

```bash
Python 3.8+
pip (Python package manager)
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Karthikeyavvsr/Interactive_GUI_ImageShortlist.git
cd Interactive_GUI_ImageShortlist
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Quick Start

1. **Configure paths** in `image_review_tool.py`:
```python
# Update these paths to your directories
self.processed_dir = "/path/to/processed/images"
self.source_dir = "/path/to/source/images"
self.final_dir = "/path/to/final/images"
```

2. **Launch the tool**
```bash
python image_review_tool.py
# or
./launch_review_tool.sh
```

3. **Start reviewing**:
   - View images side-by-side
   - Press `1` (Approve), `2` (Use Original), or `3` (Needs Work)
   - Add notes for flagged images
   - Press `Enter` to submit and move to next image

## 📖 Usage Guide

### Review Workflow

#### Step 1: Visual Comparison
- **Left Panel**: AI-enhanced image with transparent background
- **Right Panel**: Original source image
- **Filename Display**: Current image name and progress

#### Step 2: Make Decision
Select one of three options:
- **Approve (1)**: AI version is perfect → Copies to `Final_Images/`
- **Use Original (2)**: Source is better → Copies original to `Final_Images/`
- **Needs Work (3)**: Requires improvement → Saves to `Needs_Work/` with notes

#### Step 3: Add Notes (Optional)
For "Needs Work" images, describe the issue:
```
"Background not fully removed around product edges"
"Product logo partially removed, needs refinement"
"Image is blurry, needs sharpening 2-3x"
"White halo artifacts on left side"
```

#### Step 4: Submit & Continue
- Press `Enter` or click "Submit & Next"
- Automatically loads next image
- Progress auto-saved

### Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `1` | Approve |
| `2` | Use Original |
| `3` | Needs Work |
| `Enter` | Submit & Next |
| `←` | Previous Image |
| `→` | Next Image (Skip) |

### Generate Reports

```bash
python generate_review_report.py
```

Creates:
- `review_report.html` - Visual statistics dashboard
- `needs_work_list.txt` - Detailed list of flagged images with notes

### Batch Re-Enhancement

For images marked "Needs Work":

```bash
python batch_reenhance.py
```

Automatically applies improvements based on note keywords:
- **"blur", "blurry"** → Sharpening enhancement
- **"background", "edge"** → Aggressive background removal
- **"faded", "contrast"** → Contrast boost

## 🏗️ Project Structure

```
Interactive_GUI_ImageShortlist/
├── image_review_tool.py          # Main GUI application
├── batch_reenhance.py             # Batch re-enhancement script
├── generate_review_report.py     # Report generation
├── launch_review_tool.sh         # Quick launch script
├── requirements.txt              # Python dependencies
├── README.md                     # This file
└── examples/                     # Example screenshots
```

## 📊 Use Case: GlenenAI Kiosk

This tool was developed to quality-control 2,123 product images for the **GlenenAI Kiosk** project. The challenge:

1. **AI Background Removal**: Automated processing created transparent PNG versions
2. **Manual QA Needed**: Some images required human review to ensure quality
3. **Iterative Enhancement**: Flagged images needed specific improvements

**Solution**: This interactive tool enabled efficient review of all images, ensuring only the highest quality versions were deployed to production kiosks.

### Results
- ✅ Reviewed 2,123 images in systematic workflow
- ✅ Identified and re-enhanced problematic images
- ✅ Organized final images for kiosk integration
- ✅ Maintained quality standards through iterative review

## 🛠️ Technical Details

### Built With
- **Python 3.10+**: Core language
- **Tkinter**: GUI framework
- **Pillow (PIL)**: Image processing
- **OpenCV**: Advanced image enhancement
- **NumPy**: Numerical operations
- **rembg**: AI background removal

### Key Features Implementation

#### Side-by-Side Comparison
```python
# Dual canvas approach for simultaneous display
self.processed_canvas = tk.Canvas(left_frame, width=600, height=500)
self.original_canvas = tk.Canvas(right_frame, width=600, height=500)
```

#### Option Switching
```python
# Dynamic button state management
def select_option(self, option):
    self.current_option = option
    # Update UI, enable switching before submit
```

#### Progress Persistence
```python
# JSON-based state management
self.review_data = {
    'approved': [],
    'use_original': [],
    'needs_work': {},
    'current_index': 0
}
```

## 📈 Performance

- **Review Speed**: ~30-60 seconds per image (with keyboard shortcuts)
- **Batch Size**: Handles 2,000+ images efficiently
- **Memory**: Lightweight, loads images on-demand
- **Resume**: Instant resume from saved progress

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Related Projects

- **GlenenAI Kiosk**: The main kiosk project using these enhanced images

## 📧 Contact

**Karthikeya VVSR**
- GitHub: [@Karthikeyavvsr](https://github.com/Karthikeyavvsr)

## 🙏 Acknowledgments

- Built for the GlenenAI Kiosk project
- Designed to streamline image quality control workflows
- Optimized for batch processing and iterative review

---

**Note**: This tool is specifically designed for image review and approval workflows. It can be adapted for any project requiring manual quality control of processed images.
