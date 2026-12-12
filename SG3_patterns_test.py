
# Programming Language: Python 3
# IDE: Thonny
# Programmer: Kavion Norman
# Course: CS 4500 - Fall 2026
# Project: SG3 - Counting Ballots
# Date: 12/07/2026
#
# This part of the project finds plus patterns
# in a ballot image and saves their locations.
# Pixels are stored in a two-dimensional list.
# Pattern locations are stored as (x, y) coordinates.
#
# Outside resources: ChatGPT helped with the
# pattern detection code and testing process.

from PIL import Image
import os

# Black and white pixel values.
B = 0
W = 255

# The 13 by 13 plus pattern from the instructions.
PLUS_PATTERN = [
    [B,B,B,B,B,B,B,B,B,B,B,B,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,B,B,B,B,B,B,B,B,B,B,B,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,W,W,W,W,W,B,W,W,W,W,W,B],
    [B,B,B,B,B,B,B,B,B,B,B,B,B]
]


def detect_patterns(pixels):
    # Finds all plus patterns in the image.
    # Global variable: PLUS_PATTERN
    # Parameter: pixels is the list of image pixels.
    # Returns a list of pattern coordinates.
    # Developed with assistance from ChatGPT.

    locations = []
    height = len(pixels)
    width = len(pixels[0])

    # Go through the image one pixel at a time.
    for y in range(height - 12):
        for x in range(width - 12):

            # Skip pixels that cannot start a pattern.
            if pixels[y][x] != 0:
                continue

            if pixels[y + 1][x + 1] != 255:
                continue

            match = True

            # Compare the image to the plus pattern.
            for row in range(13):
                for col in range(13):

                    if pixels[y + row][x + col] != PLUS_PATTERN[row][col]:
                        match = False
                        break

                if not match:
                    break

            # Save the coordinates if a match is found.
            if match:
                locations.append((x, y))

    return locations

def check_alignment(locations):
    # Checks if the four patterns form a square.
    # Global variables: None
    # Parameter: locations is the list of coordinates.
    # Returns True if aligned and False if not.
    # Developed with assistance from ChatGPT.

    if len(locations) != 4:
        return False

    # Sort the patterns by their positions.
    points = sorted(locations, key=lambda p: (p[1], p[0]))

    top_left, top_right = sorted(points[:2])
    bottom_left, bottom_right = sorted(points[2:])

    # Check horizontal alignment.
    if top_left[1] != top_right[1]:
        return False

    if bottom_left[1] != bottom_right[1]:
        return False

    # Check vertical alignment.
    if top_left[0] != bottom_left[0]:
        return False

    if top_right[0] != bottom_right[0]:
        return False

    # Make sure the width and height are equal.
    width = top_right[0] - top_left[0]
    height = bottom_left[1] - top_left[1]

    if width != height or width <= 0:
        return False

    return True
def validate_patterns(pixels, filename, output_file):
    # Checks the pattern count and alignment.
    # Global variables: None
    # Parameters: pixels, filename, and output file.
    # Returns the top-left coordinates or None.
    # Developed with assistance from ChatGPT.

    locations = detect_patterns(pixels)

    # Make sure there are exactly four patterns.
    if len(locations) != 4:
        message = (
            f"Ballot: {filename}\n"
            f"Incorrect number of patterns.\n"
            f"Patterns found: {len(locations)}\n"
            f"Pattern locations: {locations}"
        )

        print(message)
        output_file.write(message + "\n")
        return None

    # Make sure the patterns are aligned.
    if not check_alignment(locations):
        message = (
            f"Ballot: {filename}\n"
            "Patterns are not properly aligned."
        )

        print(message)
        output_file.write(message + "\n")
        return None

    # Find the top-left pattern for vote counting.
    top_left = min(locations, key=lambda p: (p[1], p[0]))

    return top_left
# Temporary testing section.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

filename = input("Enter ballot filename: ")

image = Image.open(filename)
width, height = image.size

# Store the image pixels in a list.
pixels = [
    [image.getpixel((x, y)) for x in range(width)]
    for y in range(height)
]

# Open the output file and check the ballot.
with open("BALLOToutput.txt", "w") as output_file:

    top_left = validate_patterns(
        pixels, filename, output_file
    )

    if top_left is not None:
        print("Pattern count and alignment passed.")
        print("Top-left pattern:", top_left)
    else:
        print("Ballot rejected.")

print("Results saved to BALLOToutput.txt.")