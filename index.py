import os
import requests
from urllib.parse import urlparse

def download_image():
    url = input('Enter the URL of the image: ')
    # Create directory
    dir_name = 'Fetched_Images'
    os.makedirs(dir_name, exist_ok=True)

    try:
        response = requests.get(url)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  # Generate a default filename if none
            filename = 'downloaded_image'

        # Full path to save the image
        file_path = os.path.join(dir_name, filename)

        # Save image in binary mode
        with open(file_path, 'wb') as f:
            f.write(response.content)

        print(f'Image saved successfully to {file_path}')

    except requests.exceptions.RequestException as e:
        print(f'Failed to download the image: {e}')

# Run the function
if __name__ == '__main__':
    download_image()