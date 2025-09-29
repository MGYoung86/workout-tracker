#!/usr/bin/env python3
"""
Create a custom app icon for the Workout Tracker
"""
from PIL import Image, ImageDraw, ImageFont
import os

def create_workout_icon():
    # Create a 512x512 image with a gradient background
    size = 512
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Create gradient background (orange to red)
    for y in range(size):
        ratio = y / size
        r = int(255 * (1 - ratio * 0.3))  # 255 to 178
        g = int(107 * (1 - ratio * 0.5))  # 107 to 53
        b = int(107 * (1 - ratio * 0.5))  # 107 to 53
        draw.line([(0, y), (size, y)], fill=(r, g, b, 255))
    
    # Add rounded corners
    corner_radius = 80
    mask = Image.new('L', (size, size), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([0, 0, size, size], radius=corner_radius, fill=255)
    
    # Apply mask
    img.putalpha(mask)
    
    # Add dumbbell icon
    # Draw dumbbell
    center_x, center_y = size // 2, size // 2
    
    # Left weight
    draw.ellipse([center_x - 200, center_y - 60, center_x - 120, center_y + 60], 
                fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=8)
    
    # Right weight  
    draw.ellipse([center_x + 120, center_y - 60, center_x + 200, center_y + 60], 
                fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=8)
    
    # Bar
    draw.rectangle([center_x - 120, center_y - 20, center_x + 120, center_y + 20], 
                  fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=8)
    
    # Center grip
    draw.rectangle([center_x - 40, center_y - 30, center_x + 40, center_y + 30], 
                  fill=(200, 200, 200, 255), outline=(0, 0, 0, 255), width=6)
    
    # Add "WT" text
    try:
        # Try to use a system font
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 120)
    except:
        # Fallback to default font
        font = ImageFont.load_default()
    
    text = "WT"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    text_x = center_x - text_width // 2
    text_y = center_y + 120
    
    # Add text shadow
    draw.text((text_x + 3, text_y + 3), text, font=font, fill=(0, 0, 0, 128))
    # Add main text
    draw.text((text_x, text_y), text, font=font, fill=(255, 255, 255, 255))
    
    return img

def create_icon_set():
    """Create all required icon sizes for macOS"""
    base_icon = create_workout_icon()
    
    # Required sizes for macOS app icons
    sizes = [16, 32, 64, 128, 256, 512, 1024]
    
    icons = []
    for size in sizes:
        resized = base_icon.resize((size, size), Image.Resampling.LANCZOS)
        icons.append(resized)
    
    return icons

if __name__ == "__main__":
    print("Creating custom workout tracker icon...")
    
    # Create the main icon
    icon = create_workout_icon()
    icon.save("Workout Tracker.app/Contents/Resources/icon.icns", format="PNG")
    
    # Also save as PNG for reference
    icon.save("workout_tracker_icon.png")
    
    print("✅ Custom icon created!")
    print("📁 Saved to: Workout Tracker.app/Contents/Resources/icon.icns")
    print("🖼️  Also saved as: workout_tracker_icon.png")
    print("\nTo apply the icon:")
    print("1. Right-click the app in Finder")
    print("2. Select 'Get Info'")
    print("3. Drag the icon.png file to the app icon in the info window")
