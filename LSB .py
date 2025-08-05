# LSB Image Steganography

This project provides a Python script for hiding and extracting secret messages in PNG images using Least Significant Bit (LSB) steganography.

## Features

- **Encode**: Hide a secret message inside an image.
- **Decode**: Extract a hidden message from an image.
- Uses an EOF marker to signal the end of the hidden message.

## Requirements

- Python 3.x
- [Pillow](https://pypi.org/project/Pillow/) (for image processing)

Install dependencies with:
```bash
pip install pillow
```

## Usage

Run the script from the command line:
```bash
python3 "LSB .py"
```

You will be prompted to:
- Choose to encode or decode.
- For encoding: provide the input image path, output image name, and the message to hide.
- For decoding: provide the image path to extract the message.

### Example

**Encoding:**
```
$ python3 "LSB .py"
--- LSB Image Steganography ---
[1] Encode
[2] Decode
Choose: 1
Enter image path (PNG): input.png
Output image name: output.png
Message to hide: Secret123
[+] Message hidden in 'output.png'
```

**Decoding:**
```
$ python3 "LSB .py"
--- LSB Image Steganography ---
[1] Encode
[2] Decode
Choose: 2
Enter image path (PNG): output.png
[+] Hidden message found:
Secret123
```

## Notes

- Only works with PNG images (lossless format).
- The script uses the least significant bit of each RGB channel to store message bits.
- The message is terminated with a special EOF marker.

## License

This project is open sourcefrom PIL import Image

# Convert message to binary
def text_to_bin(text):
    return ''.join(format(ord(i), '08b') for i in text)

# Convert binary to text
def bin_to_text(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return ''.join([chr(int(char, 2)) for char in chars])

# Encode message into image
def encode(image_path, message, output_path):
    img = Image.open(image_path)
    binary = text_to_bin(message) + '1111111111111110'  # EOF marker
    data_index = 0

    if img.mode != 'RGB':
        img = img.convert('RGB')

    pixels = list(img.getdata())
    new_pixels = []

    for pixel in pixels:
        r, g, b = pixel
        
        if data_index < len(binary):
            r = (r & ~1) | int(binary[data_index])
            data_index += 1
        if data_index < len(binary):
            g = (g & ~1) | int(binary[data_index])
            data_index += 1
        if data_index < len(binary):
            b = (b & ~1) | int(binary[data_index])
            data_index += 1
        new_pixels.append((r, g, b))

    img.putdata(new_pixels)
    img.save(output_path)
    print(f"[+] Message hidden in '{output_path}'")

# Decode message from image
def decode(image_path):
    img = Image.open(image_path)
    pixels = list(img.getdata())
    binary = ''

    for pixel in pixels:
        for color in pixel[:3]:  # RGB
            binary += str(color & 1)

    eof = binary.find('1111111111111110')
    if eof != -1:
        hidden_text = bin_to_text(binary[:eof])
        print("[+] Hidden message found:")
        print(hidden_text)
    else:
        print("[-] No hidden message found.")

# Main
if __name__ == "__main__":
    import sys

    print("\n--- LSB Image Steganography ---")
    choice = input("[1] Encode\n[2] Decode\nChoose: ")

    if choice == '1':
        img_in = input("Enter image path (PNG): ")
        out_img = input("Output image name: ")
        msg = input("Message to hide: ")
        encode(img_in, msg, out_img)

    elif choice == '2':
        img = input("Enter image path (PNG): ")
        decode(img)

    else:
        print("Invalid choice.")
