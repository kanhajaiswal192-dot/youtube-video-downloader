import sys
import yt_dlp

def download_video(url):
    # yt-dlp configuration options
    # 'bestvideo+bestaudio/best' ensures we get the highest quality available
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        # Output template: save as 'Title - Channel.ext' in the current directory
        'outtmpl': '%(title)s - %(uploader)s.%(ext)s',
        # Merge video and audio if downloaded separately (often needed for high quality)
        'merge_output_format': 'mp4',
        'noplaylist': True, # Only download the single video if a playlist link is provided
    }
    
    print(f"\nPreparing to download: {url}")
    print("This may take a few moments depending on your internet connection...\n")
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nDownload completed successfully!")
    except yt_dlp.utils.DownloadError as e:
        print(f"\nError downloading video: {e}")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

def main():
    print("=== YouTube Video Downloader ===")
    print("This tool downloads the highest quality video and audio available.")
    print("The video will be saved in the current folder.\n")
    
    try:
        url = input("Enter the YouTube Video URL (or 'q' to quit): ").strip()
        if url.lower() == 'q':
            sys.exit(0)
            
        if not url:
            print("No URL provided. Exiting.")
            sys.exit(1)
            
        download_video(url)
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)

if __name__ == "__main__":
    main()
