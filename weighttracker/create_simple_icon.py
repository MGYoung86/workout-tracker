#!/usr/bin/env python3
"""
Create a simple custom app icon for the Workout Tracker using built-in libraries
"""
import os

def create_simple_icon():
    """Create a simple SVG icon that can be converted to PNG"""
    svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="512" height="512" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#FF6B6B;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#FF8E53;stop-opacity:1" />
    </linearGradient>
  </defs>
  
  <!-- Background with rounded corners -->
  <rect width="512" height="512" rx="80" ry="80" fill="url(#bg)"/>
  
  <!-- Dumbbell -->
  <!-- Left weight -->
  <ellipse cx="180" cy="256" rx="40" ry="60" fill="white" stroke="black" stroke-width="8"/>
  <!-- Right weight -->
  <ellipse cx="332" cy="256" rx="40" ry="60" fill="white" stroke="black" stroke-width="8"/>
  <!-- Bar -->
  <rect x="220" y="236" width="112" height="40" fill="white" stroke="black" stroke-width="8"/>
  <!-- Center grip -->
  <rect x="236" y="226" width="80" height="60" fill="#E0E0E0" stroke="black" stroke-width="6"/>
  
  <!-- WT Text -->
  <text x="256" y="380" font-family="Arial, sans-serif" font-size="120" font-weight="bold" 
        text-anchor="middle" fill="white" stroke="black" stroke-width="3">WT</text>
</svg>'''
    
    with open("workout_tracker_icon.svg", "w") as f:
        f.write(svg_content)
    
    print("✅ SVG icon created: workout_tracker_icon.svg")
    print("\nTo convert to PNG and apply:")
    print("1. Open the SVG in a browser or image editor")
    print("2. Export as PNG (512x512)")
    print("3. Right-click the app in Finder")
    print("4. Select 'Get Info'")
    print("5. Drag the PNG file to the app icon in the info window")

if __name__ == "__main__":
    create_simple_icon()
