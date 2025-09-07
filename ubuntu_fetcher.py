import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url, content_type=None):
    """
    Extracts a filename from the URL.
    If none is found, generates one using a hash of the URL.
    Adds an appropriate file extension if available.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:  # If URL doesn't end with a file name
        # Generate unique filename from URL hash
        filename = hashlib.md5(url.encode()).hexdigest()

    # If we know the content type, add proper extension if missing
    if content_type and "." not in filename:
        if "jpeg" in content_type or "jpg" in content_type:
            filename += ".jpg"
        elif "png" in content_type:
            filename += ".png"
        elif "gif" in content_type:
            filename += ".gif"
        else:
            filename += ".img"

    return filename

def fetch_and_save_image(url):
    """
    Fetches an image from a given URL and saves it to Fetched_Images folder.
    Includes:
    - Error handling
    - Content type check
    - Duplicate prevention
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch image with timeout
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check that the response is actually an image
        content_type = response.headers.get("Content-Type", "")
        if "image" not in content_type:
            print(f"✗ Skipped: {url} (Not an image, content type: {content_type})")
            return

        # Get filename from URL or generate one
        filename = get_filename_from_url(url, content_type)
        filepath = os.path.join("Fetched_Images", filename)

        # Check for duplicates
        if os.path.exists(filepath):
            print(f"✗ Skipped: {filename} (Already exists)")
            return

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs from user
    urls = input("Please enter one or more image URLs (separate multiple with commas): ").split(",")

    # Clean and process each URL
    for url in urls:
        url = url.strip()
        if url:  # Ignore empty strings
            fetch_and_save_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "_main_":
    main()