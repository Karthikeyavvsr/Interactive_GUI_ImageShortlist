#!/usr/bin/env python3
"""
Batch Re-enhancement Script
Re-processes all images flagged as "Needs Work" based on their notes
"""

import json
import os
from pathlib import Path
from rembg import remove
from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import cv2

def enhance_based_on_notes(input_path, output_path, notes):
    """
    Apply enhancements based on review notes.

    Args:
        input_path: Path to source image
        output_path: Path to output image
        notes: Review notes describing the issue
    """
    notes_lower = notes.lower()

    # Determine enhancement strategy based on keywords in notes
    apply_sharpen = any(word in notes_lower for word in ['blur', 'blurry', 'sharp', 'clarity', 'clear'])
    aggressive_bg = any(word in notes_lower for word in ['background', 'white', 'edge', 'halo', 'artifact'])
    enhance_contrast = any(word in notes_lower for word in ['faded', 'contrast', 'washed'])

    print(f"  Strategy: ", end="")
    strategies = []
    if apply_sharpen:
        strategies.append("Sharpening")
    if aggressive_bg:
        strategies.append("Aggressive BG removal")
    if enhance_contrast:
        strategies.append("Contrast boost")

    print(", ".join(strategies) if strategies else "Standard enhancement")

    try:
        # Open image
        with Image.open(input_path) as img:
            if img.mode != 'RGB':
                img = img.convert('RGB')

            # Apply sharpening if needed
            if apply_sharpen:
                enhancer = ImageEnhance.Sharpness(img)
                img = enhancer.enhance(2.5)

            # Apply contrast boost if needed
            if enhance_contrast:
                enhancer = ImageEnhance.Contrast(img)
                img = enhancer.enhance(1.3)

            # Convert to bytes for rembg
            from io import BytesIO
            img_byte_arr = BytesIO()
            img.save(img_byte_arr, format='PNG')
            img_byte_arr = img_byte_arr.getvalue()

        # Remove background with appropriate settings
        if aggressive_bg:
            output_data = remove(
                img_byte_arr,
                alpha_matting=True,
                alpha_matting_foreground_threshold=230,
                alpha_matting_background_threshold=5,
                alpha_matting_erode_size=15
            )
        else:
            output_data = remove(
                img_byte_arr,
                alpha_matting=True,
                alpha_matting_foreground_threshold=240,
                alpha_matting_background_threshold=10,
                alpha_matting_erode_size=10
            )

        # Load result
        result_img = Image.open(BytesIO(output_data))

        # Additional cleanup if background issues mentioned
        if aggressive_bg:
            result_img = clean_light_artifacts(result_img)

        # Save
        result_img.save(output_path, 'PNG', optimize=True)
        return True

    except Exception as e:
        print(f"  Error: {str(e)}")
        return False

def clean_light_artifacts(img):
    """Clean up light background artifacts."""
    img_array = np.array(img)

    if img_array.shape[2] == 4:
        r, g, b, a = img_array[:, :, 0], img_array[:, :, 1], img_array[:, :, 2], img_array[:, :, 3]
        brightness = (r.astype(float) + g.astype(float) + b.astype(float)) / 3

        # Make very light pixels more transparent
        very_light = brightness > 240
        img_array[:, :, 3] = np.where(very_light & (a < 200), a * 0.3, a)

        # Morphological cleanup
        alpha = img_array[:, :, 3]
        kernel = np.ones((3, 3), np.uint8)
        alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, kernel, iterations=1)
        alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, kernel, iterations=1)
        img_array[:, :, 3] = alpha

    return Image.fromarray(img_array)

def main():
    """Main entry point."""
    review_file = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Desktop/SidePro/review_data.json"
    source_dir = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Downloads/BOTH FILES PICS"
    output_dir = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Downloads/BOTH FILES PICS_NO_BG_REENHANCED"

    if not os.path.exists(review_file):
        print("No review data found. Run the review tool first.")
        return

    with open(review_file, 'r') as f:
        data = json.load(f)

    needs_work = data.get('needs_work', {})

    if not needs_work:
        print("No images flagged for re-enhancement!")
        return

    os.makedirs(output_dir, exist_ok=True)

    print("="*60)
    print("Batch Re-enhancement Based on Review Notes")
    print("="*60)
    print(f"Images to process: {len(needs_work)}")
    print(f"Output directory: {output_dir}")
    print("="*60)
    print()

    successful = 0
    failed = 0

    for filename, notes in needs_work.items():
        print(f"\n[{successful + failed + 1}/{len(needs_work)}] {filename}")
        print(f"  Notes: \"{notes}\"")

        # Find source file
        base_name = os.path.splitext(filename)[0]
        source_file = None
        for ext in ['.jpg', '.jpeg', '.png', '.webp']:
            test_path = os.path.join(source_dir, base_name + ext)
            if os.path.exists(test_path):
                source_file = test_path
                break

        if not source_file:
            print(f"  ⚠ Source file not found")
            failed += 1
            continue

        output_file = os.path.join(output_dir, base_name + '.png')

        if enhance_based_on_notes(source_file, output_file, notes):
            print(f"  ✓ Success")
            successful += 1
        else:
            failed += 1

    print("\n" + "="*60)
    print("Re-enhancement Complete!")
    print("="*60)
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"\nRe-enhanced images saved to:\n  {output_dir}")
    print("\nNext steps:")
    print("1. Review the re-enhanced images")
    print("2. Run the review tool again to approve them")
    print("3. Move approved versions to Final_Images")
    print("="*60)

if __name__ == "__main__":
    main()
