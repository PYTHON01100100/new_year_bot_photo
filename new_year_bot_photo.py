import tweepy
import time
from datetime import datetime
import pytz
import platform

# --- 1. CONFIGURATION ---
API_KEY = ""
API_SECRET = ""
ACCESS_TOKEN = ""
ACCESS_SECRET = ""

# --- 2. SETUP AUTHENTICATION ---
# Client for v2 (Tweeting)
client = tweepy.Client(
    consumer_key=API_KEY,
    consumer_secret=API_SECRET,
    access_token=ACCESS_TOKEN,
    access_token_secret=ACCESS_SECRET
)

# API for v1.1 (Media Uploading)
auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET)
api_v1 = tweepy.API(auth)

def test_authentication():
    try:
        user = client.get_me()
        print(f"✅ Authentication successful! Logged in as: @{user.data.username}")
        return True
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return False

# --- 3. GET OS DETAILS ---
def get_os_info():
    system = platform.system()
    if system == "Linux":
        try:
            info = platform.freedesktop_os_release()
            return f"{info.get('NAME', 'Linux')} {info.get('VERSION_ID', '')}"
        except:
            return "Linux"
    return system

# --- 4. TIME CALCULATION ---
saudi_tz = pytz.timezone('Asia/Riyadh')
# Adjust this to your specific goal time
target_date = saudi_tz.localize(datetime(2025, 12, 31, 16, 33, 0))

def wait_and_post():
    now = datetime.now(saudi_tz)
    remaining_seconds = (target_date - now).total_seconds()

    if remaining_seconds > 0:
        print(f"Current Time (Saudi): {now.strftime('%H:%M:%S')}")
        print(f"Waiting {remaining_seconds:.0f} seconds to post with image...")
        
        time.sleep(remaining_seconds)
        
        # --- 5. UPLOAD AND POST ---
        try:
            # Step A: Upload the image from the root folder
            # Ensure 'ex.jpg' exists in your script's folder
            media = api_v1.media_upload(filename="ex2.jpg")
            
            # Step B: Prepare message details
            post_time = datetime.now(saudi_tz).strftime('%Y-%m-%d %I:%M %p')
            os_info = get_os_info()
            message = f"loo\nSent from: {os_info} Server\nTime: {post_time} (KSA)"
            
            # Step C: Post tweet with the media ID attached
            client.create_tweet(text=message, media_ids=[media.media_id])
            print(f"Successfully posted with image at {post_time}!")
            
        except Exception as e:
            print(f"Failed to post: {e}")
    else:
        print("The target time has already passed!")

if __name__ == "__main__":
    if test_authentication():
        wait_and_post()