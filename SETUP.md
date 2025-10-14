# Setup Guide

## Quick Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Paths

Edit `image_review_tool.py` and update these paths (lines 20-24):

```python
# Update to your actual directories
self.processed_dir = "/path/to/your/processed/images"  # AI-enhanced images
self.source_dir = "/path/to/your/source/images"        # Original images
self.final_dir = "/path/to/your/final/images"          # Output: approved images
self.work_dir = "/path/to/your/needs/work"             # Output: flagged images
```

### 3. Run the Tool

**Option A: Using the launch script**
```bash
chmod +x launch_review_tool.sh
./launch_review_tool.sh
```

**Option B: Direct Python**
```bash
python image_review_tool.py
```

## Configuration

### Path Configuration

The tool requires 4 directory paths:

1. **processed_dir**: Directory containing AI-processed/enhanced images (PNG)
2. **source_dir**: Directory with original source images (any format)
3. **final_dir**: Output directory for approved images (auto-created)
4. **work_dir**: Output directory for flagged images (auto-created)

### Python Path in Scripts

If using a custom Python installation (like miniconda), update the Python path in:

**launch_review_tool.sh**:
```bash
# Update this line with your Python path
/path/to/your/python image_review_tool.py
```

**batch_reenhance.py** (shebang line):
```python
#!/path/to/your/python
```

## Workflow Setup

### For GlenenAI Kiosk (Example)

```python
self.processed_dir = "/Users/username/Downloads/BOTH FILES PICS_NO_BG"
self.source_dir = "/Users/username/Downloads/BOTH FILES PICS"
self.final_dir = "/Users/username/Downloads/Final_Images"
self.work_dir = "/Users/username/Downloads/Needs_Work"
```

### For Your Custom Project

1. Place AI-enhanced images in one directory
2. Keep original images in another directory
3. Update the paths in the script
4. Run the tool!

## Troubleshooting

### Images Not Loading
- Verify paths are correct and directories exist
- Check that images are in supported formats (PNG, JPG, JPEG, WEBP)
- Ensure you have read permissions on source directories

### Python Module Not Found
```bash
pip install --upgrade -r requirements.txt
```

### Permission Denied
```bash
chmod +x launch_review_tool.sh
chmod +x *.py
```

### tkinter Not Found (Linux)
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter
```

## Advanced Configuration

### Custom Enhancement Thresholds

In `batch_reenhance.py`, adjust these values:

```python
alpha_matting_foreground_threshold=240  # Lower = more aggressive
alpha_matting_background_threshold=10   # Lower = more aggressive
alpha_matting_erode_size=10            # Higher = cleaner edges
```

### Sharpening Intensity

```python
sharpen_factor=2.5  # Range: 1.0-5.0 (higher = sharper)
```

### Review Data Location

By default, progress is saved to:
```
<script_directory>/review_data.json
```

To change, update line in `image_review_tool.py`:
```python
self.review_file = "/custom/path/review_data.json"
```

## First-Time Usage

1. **Test with small batch**: Start with 10-20 images to test setup
2. **Verify paths**: Check that both processed and source images load
3. **Test all options**: Try Approve, Use Original, and Needs Work
4. **Check output**: Verify files appear in Final_Images directory
5. **Full review**: Process all images once confirmed working

## Getting Help

- Check README.md for detailed usage instructions
- Verify all paths are absolute (not relative)
- Ensure Python 3.8+ is installed
- Check that all dependencies installed successfully
