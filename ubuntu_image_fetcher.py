import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Ubuntu principle: respect and prompt
    url = input("Enter the URL of the image you want to fetch: ")

    # Create directory for saving images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Connect to the web - Ubuntu: connect with the world
        response = requests.get(url, timeout=10)

        # Respectful check for HTTP errors
        response.raise_for_status()

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename or '.' not in filename:
            # Fallback: generate a unique filename if none is found
            filename = f"image_{uuid.uuid4().hex[:8]}.jpg"

        # Set full path
        filepath = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(filepath, 'wb') as file:
            file.write(response.content)

        print(f"✅ Image successfully saved as '{filepath}'.")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"❌ Network error: {req_err}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

# Run the function
if __name__ == "__main__":
    fetch_image()
