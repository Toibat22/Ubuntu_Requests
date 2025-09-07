# Ubuntu Image Fetcher 

A simple Python program that fetches images from the internet and saves them locally — built in the spirit of Ubuntu ("I am because we are").  

## Features
- Prompts the user for one or more image URLs.
- Downloads each image using the requests library.
- Saves images into a Fetched_Images folder (created automatically).
- Skips duplicates if the image is already downloaded.
- Checks that the file is actually an image before saving.
- Handles errors gracefully without crashing.
