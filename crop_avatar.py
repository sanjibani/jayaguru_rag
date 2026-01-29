from PIL import Image

# Open the image
img = Image.open('swami_nigamananda.jpg')

# Get image dimensions
width, height = img.size
print(f"Original size: {width}x{height}")

# Crop to zoom in on face (upper portion of image)
# Adjust these values based on where the face is in the image
crop_box = (
    width * 0.15,  # left
    height * 0.05,  # top
    width * 0.85,  # right
    height * 0.65   # bottom (cutting at chest level to focus on face)
)

cropped = img.crop(crop_box)
print(f"Cropped size: {cropped.size}")

# Save the cropped image
cropped.save('swami_avatar.jpg', quality=95)
print("Saved as swami_avatar.jpg")
