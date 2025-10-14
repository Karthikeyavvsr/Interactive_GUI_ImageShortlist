#!/usr/bin/env python3
"""
Interactive Image Review Tool
GUI tool for reviewing and approving processed product images
"""

import os
import json
import shutil
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk
from pathlib import Path
import datetime

class ImageReviewTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Product Image Review Tool")
        self.root.geometry("1400x900")

        # Directories
        self.processed_dir = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Downloads/BOTH FILES PICS_NO_BG"
        self.source_dir = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Downloads/BOTH FILES PICS"
        self.final_dir = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Downloads/Final_Images"
        self.work_dir = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Downloads/Needs_Work"

        # Create output directories
        os.makedirs(self.final_dir, exist_ok=True)
        os.makedirs(self.work_dir, exist_ok=True)

        # Review data file
        self.review_file = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Desktop/SidePro/review_data.json"
        self.load_review_data()

        # Get list of images
        self.images = self.get_image_list()
        self.current_index = 0
        self.current_option = None  # 'approve', 'original', or 'needs_work'

        # Setup UI
        self.setup_ui()

        # Load first image
        if self.images:
            self.load_image()
        else:
            messagebox.showinfo("Info", "No images found to review!")
            self.root.quit()

    def load_review_data(self):
        """Load existing review data."""
        if os.path.exists(self.review_file):
            with open(self.review_file, 'r') as f:
                self.review_data = json.load(f)
        else:
            self.review_data = {
                'approved': [],
                'use_original': [],
                'needs_work': {},
                'current_index': 0
            }

    def save_review_data(self):
        """Save review data to JSON file."""
        self.review_data['current_index'] = self.current_index
        with open(self.review_file, 'w') as f:
            json.dump(self.review_data, f, indent=2)

    def get_image_list(self):
        """Get list of PNG images from processed directory."""
        images = []
        if os.path.exists(self.processed_dir):
            for f in sorted(os.listdir(self.processed_dir)):
                if f.endswith('.png') and not f.startswith('.'):
                    # Skip backup/enhanced folders
                    full_path = os.path.join(self.processed_dir, f)
                    if os.path.isfile(full_path):
                        images.append(f)
        return images

    def setup_ui(self):
        """Setup the user interface."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # Header
        header_frame = ttk.Frame(main_frame)
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)

        ttk.Label(header_frame, text="Product Image Review Tool",
                 font=('Arial', 16, 'bold')).pack()

        # Progress info
        self.progress_label = ttk.Label(header_frame, text="", font=('Arial', 10))
        self.progress_label.pack()

        # Image display frames
        # Left side - Processed/AI Enhanced
        left_frame = ttk.LabelFrame(main_frame, text="AI Enhanced Image", padding="10")
        left_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)

        self.processed_canvas = tk.Canvas(left_frame, width=600, height=500, bg='white')
        self.processed_canvas.pack()

        # Right side - Original
        right_frame = ttk.LabelFrame(main_frame, text="Original Image", padding="10")
        right_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)

        self.original_canvas = tk.Canvas(right_frame, width=600, height=500, bg='lightgray')
        self.original_canvas.pack()

        # Filename display
        filename_frame = ttk.Frame(main_frame)
        filename_frame.grid(row=2, column=0, columnspan=2, pady=10)

        ttk.Label(filename_frame, text="Current File:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        self.filename_label = ttk.Label(filename_frame, text="", font=('Arial', 10))
        self.filename_label.pack(side=tk.LEFT, padx=10)

        # Option buttons
        option_frame = ttk.LabelFrame(main_frame, text="Review Options", padding="15")
        option_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)

        # Create three big buttons
        btn_frame = ttk.Frame(option_frame)
        btn_frame.pack(fill=tk.X)

        self.approve_btn = tk.Button(btn_frame, text="✅ APPROVE\n(Use AI Enhanced)",
                                     command=lambda: self.select_option('approve'),
                                     bg='#4CAF50', fg='white', font=('Arial', 12, 'bold'),
                                     height=3, width=20)
        self.approve_btn.pack(side=tk.LEFT, expand=True, padx=5)

        self.original_btn = tk.Button(btn_frame, text="🔄 USE ORIGINAL\n(Source is Better)",
                                      command=lambda: self.select_option('original'),
                                      bg='#2196F3', fg='white', font=('Arial', 12, 'bold'),
                                      height=3, width=20)
        self.original_btn.pack(side=tk.LEFT, expand=True, padx=5)

        self.needs_work_btn = tk.Button(btn_frame, text="⚠️ NEEDS WORK\n(Add Notes)",
                                        command=lambda: self.select_option('needs_work'),
                                        bg='#FF9800', fg='white', font=('Arial', 12, 'bold'),
                                        height=3, width=20)
        self.needs_work_btn.pack(side=tk.LEFT, expand=True, padx=5)

        # Notes section (initially hidden)
        self.notes_frame = ttk.LabelFrame(main_frame, text="Notes for Enhancement", padding="10")

        ttk.Label(self.notes_frame, text="Describe what needs to be fixed:",
                 font=('Arial', 10, 'bold')).pack(anchor=tk.W)

        self.notes_text = scrolledtext.ScrolledText(self.notes_frame, height=5, width=80,
                                                    font=('Arial', 10))
        self.notes_text.pack(fill=tk.BOTH, expand=True, pady=5)

        # Navigation buttons
        nav_frame = ttk.Frame(main_frame)
        nav_frame.grid(row=5, column=0, columnspan=2, pady=20)

        ttk.Button(nav_frame, text="⏮ Previous", command=self.prev_image).pack(side=tk.LEFT, padx=5)

        self.submit_btn = ttk.Button(nav_frame, text="✓ Submit & Next",
                                     command=self.submit_and_next, state=tk.DISABLED)
        self.submit_btn.pack(side=tk.LEFT, padx=20)

        ttk.Button(nav_frame, text="Skip ⏭", command=self.next_image).pack(side=tk.LEFT, padx=5)

        # Statistics
        stats_frame = ttk.LabelFrame(main_frame, text="Review Statistics", padding="10")
        stats_frame.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)

        self.stats_label = ttk.Label(stats_frame, text="", font=('Arial', 10))
        self.stats_label.pack()

        # Keyboard shortcuts
        shortcuts_frame = ttk.Frame(main_frame)
        shortcuts_frame.grid(row=7, column=0, columnspan=2, pady=5)

        ttk.Label(shortcuts_frame, text="Keyboard: 1=Approve | 2=Original | 3=Needs Work | Enter=Submit | Arrow Keys=Navigate",
                 font=('Arial', 9), foreground='gray').pack()

        # Bind keyboard shortcuts
        self.root.bind('1', lambda e: self.select_option('approve'))
        self.root.bind('2', lambda e: self.select_option('original'))
        self.root.bind('3', lambda e: self.select_option('needs_work'))
        self.root.bind('<Return>', lambda e: self.submit_and_next())
        self.root.bind('<Left>', lambda e: self.prev_image())
        self.root.bind('<Right>', lambda e: self.next_image())

    def select_option(self, option):
        """Handle option selection."""
        self.current_option = option

        # Reset button colors
        self.approve_btn.config(relief=tk.RAISED, bg='#4CAF50')
        self.original_btn.config(relief=tk.RAISED, bg='#2196F3')
        self.needs_work_btn.config(relief=tk.RAISED, bg='#FF9800')

        # Highlight selected button
        if option == 'approve':
            self.approve_btn.config(relief=tk.SUNKEN, bg='#45a049')
            self.notes_frame.grid_remove()
        elif option == 'original':
            self.original_btn.config(relief=tk.SUNKEN, bg='#1976D2')
            self.notes_frame.grid_remove()
        elif option == 'needs_work':
            self.needs_work_btn.config(relief=tk.SUNKEN, bg='#F57C00')
            # Show notes section
            self.notes_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
            self.notes_text.focus()

        # Enable submit button
        self.submit_btn.config(state=tk.NORMAL)

    def load_image(self):
        """Load and display current image."""
        if not self.images or self.current_index >= len(self.images):
            return

        current_file = self.images[self.current_index]
        self.filename_label.config(text=current_file)

        # Update progress
        approved = len(self.review_data['approved'])
        original = len(self.review_data['use_original'])
        needs_work = len(self.review_data['needs_work'])
        total = len(self.images)
        reviewed = approved + original + needs_work

        self.progress_label.config(
            text=f"Image {self.current_index + 1} of {total} | Reviewed: {reviewed} | "
                 f"Approved: {approved} | Use Original: {original} | Needs Work: {needs_work}"
        )

        self.stats_label.config(
            text=f"Total Images: {total} | Approved: {approved} | "
                 f"Use Original: {original} | Needs Work: {needs_work} | "
                 f"Remaining: {total - reviewed}"
        )

        # Load processed image
        processed_path = os.path.join(self.processed_dir, current_file)
        try:
            img = Image.open(processed_path)
            img.thumbnail((580, 480), Image.Resampling.LANCZOS)
            self.processed_photo = ImageTk.PhotoImage(img)
            self.processed_canvas.delete("all")
            self.processed_canvas.create_image(300, 250, image=self.processed_photo)
        except Exception as e:
            self.processed_canvas.delete("all")
            self.processed_canvas.create_text(300, 250, text=f"Error loading image:\n{str(e)}")

        # Load original image
        base_name = os.path.splitext(current_file)[0]
        original_path = None
        for ext in ['.jpg', '.jpeg', '.png', '.webp']:
            test_path = os.path.join(self.source_dir, base_name + ext)
            if os.path.exists(test_path):
                original_path = test_path
                break

        if original_path:
            try:
                img = Image.open(original_path)
                img.thumbnail((580, 480), Image.Resampling.LANCZOS)
                self.original_photo = ImageTk.PhotoImage(img)
                self.original_canvas.delete("all")
                self.original_canvas.create_image(300, 250, image=self.original_photo)
            except Exception as e:
                self.original_canvas.delete("all")
                self.original_canvas.create_text(300, 250, text=f"Error loading original:\n{str(e)}")
        else:
            self.original_canvas.delete("all")
            self.original_canvas.create_text(300, 250, text="Original not found")

        # Reset option selection
        self.current_option = None
        self.submit_btn.config(state=tk.DISABLED)
        self.approve_btn.config(relief=tk.RAISED, bg='#4CAF50')
        self.original_btn.config(relief=tk.RAISED, bg='#2196F3')
        self.needs_work_btn.config(relief=tk.RAISED, bg='#FF9800')
        self.notes_frame.grid_remove()
        self.notes_text.delete('1.0', tk.END)

        # Load existing notes if this image was previously marked
        if current_file in self.review_data['needs_work']:
            self.notes_text.insert('1.0', self.review_data['needs_work'][current_file])

    def submit_and_next(self):
        """Submit current review and move to next image."""
        if not self.current_option:
            messagebox.showwarning("No Option Selected", "Please select an option first!")
            return

        current_file = self.images[self.current_index]
        base_name = os.path.splitext(current_file)[0]

        # Remove from all lists first
        if current_file in self.review_data['approved']:
            self.review_data['approved'].remove(current_file)
        if current_file in self.review_data['use_original']:
            self.review_data['use_original'].remove(current_file)
        if current_file in self.review_data['needs_work']:
            del self.review_data['needs_work'][current_file]

        # Process based on option
        if self.current_option == 'approve':
            # Copy AI enhanced to Final_Images
            src = os.path.join(self.processed_dir, current_file)
            dst = os.path.join(self.final_dir, current_file)
            shutil.copy2(src, dst)
            self.review_data['approved'].append(current_file)

        elif self.current_option == 'original':
            # Find and copy original to Final_Images
            for ext in ['.jpg', '.jpeg', '.png', '.webp']:
                src = os.path.join(self.source_dir, base_name + ext)
                if os.path.exists(src):
                    # Convert to PNG if needed
                    img = Image.open(src)
                    dst = os.path.join(self.final_dir, base_name + '.png')
                    img.save(dst, 'PNG')
                    break
            self.review_data['use_original'].append(current_file)

        elif self.current_option == 'needs_work':
            # Save notes and copy to Needs_Work directory
            notes = self.notes_text.get('1.0', tk.END).strip()
            if not notes:
                messagebox.showwarning("No Notes", "Please add notes describing what needs to be fixed!")
                return

            self.review_data['needs_work'][current_file] = notes

            # Copy to Needs_Work directory
            src = os.path.join(self.processed_dir, current_file)
            dst = os.path.join(self.work_dir, current_file)
            shutil.copy2(src, dst)

        # Save review data
        self.save_review_data()

        # Move to next image
        self.next_image()

    def next_image(self):
        """Move to next image."""
        if self.current_index < len(self.images) - 1:
            self.current_index += 1
            self.load_image()
        else:
            messagebox.showinfo("Complete", "You've reached the last image!")

    def prev_image(self):
        """Move to previous image."""
        if self.current_index > 0:
            self.current_index -= 1
            self.load_image()

def main():
    root = tk.Tk()
    app = ImageReviewTool(root)
    root.mainloop()

if __name__ == "__main__":
    main()
