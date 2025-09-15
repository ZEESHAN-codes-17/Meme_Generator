from PIL import Image, ImageDraw, ImageFont

def generate_meme(image_path, text, output_path="meme_output.jpg"):
    # Open the image
    img = Image.open(image_path)

    # Create drawing context
    draw = ImageDraw.Draw(img)

    # Try loading a font (default if arial not available)
    try:
        font = ImageFont.truetype("arial.ttf", 30)
    except:
        font = ImageFont.load_default()

    # Get image size
    width, height = img.size

    # Calculate text size with textbbox
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Position text at bottom center
    x = (width - text_width) / 2
    y = height - text_height - 20

    # Draw text outline (black)
    outline_range = 2
    for dx in range(-outline_range, outline_range + 1):
        for dy in range(-outline_range, outline_range + 1):
            if dx != 0 or dy != 0:
                draw.text((x + dx, y + dy), text, font=font, fill="black")

    # Draw main text (white)
    draw.text((x, y), text, font=font, fill="white")

    # Save the meme
    img.save(output_path)
    print(f"✅ Meme saved as {output_path}")

# ------------------- MAIN PROGRAM -------------------

if __name__ == "__main__":
    path = input("ENTER UR PATH: ") # Image on your Desktop
    meme_text = input("Enter meme text: ")
    generate_meme(path, meme_text)

