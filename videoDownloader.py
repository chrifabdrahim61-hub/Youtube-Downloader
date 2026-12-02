import yt_dlp

link = input("Enter  YouTube URL: ")

print("\nChoose video quality: ")
print("1. LOW ==> 360p")
print("2. MEDIUM ==> 720p")
print("3. HIGH ==> 1080p")

choice = int(input("\nEnter your choice (1/2/3): "))

qualities = {
    1: 360,
    2: 720,
    3: 1080
}

if choice not in qualities:
    print("Invalid Choice!")

quality = qualities[choice]

ydl_opts  = {
    "format" : f"bestvideo[height<={quality}]+bestaudio/best[height<={quality}]",
    "merge_output_format": "mp4"
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(link , download = False)

    print("\nTitle:", info["title"])
    print("Views:", info.get("view_count"))
    print(f"Quality: Up to {quality}p")
    print("\nDownloading...")

    ydl.download([link])

print("\nDownload completed!")