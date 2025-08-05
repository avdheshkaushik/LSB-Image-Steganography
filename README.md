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

This project is open source