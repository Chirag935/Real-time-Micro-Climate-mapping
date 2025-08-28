import asyncio
from app.ingestion import process_webcams

# Example webcam URLs (replace with real ones as needed)
webcam_urls = [
    'https://images.webcams.travel/preview/1347066628.jpg',
    'https://images.webcams.travel/preview/1347049357.jpg'
]

if __name__ == "__main__":
    print("Starting webcam ingestion...")
    asyncio.run(process_webcams(webcam_urls))
