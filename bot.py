import os
import time
import requests
import instaloader

# Configuration pulled safely from environment variables
INSTAGRAM_USERNAME = os.getenv("alien_msports")
DISCORD_WEBHOOK_URL = os.getenv("https://discord.com/api/webhooks/1513621454623735839/31jEhDvcC81oXdl9SLUMlQYZ0AV8HQeK0wjuK696WF0ULH-fj2i3CrVIq88ap0MZ3IQ3")
CHECK_INTERVAL = 600  # Checks every 10 minutes

L = instaloader.Instaloader()
latest_saved_id = None

print(f"Starting free Instagram monitor for @{INSTAGRAM_USERNAME}...")

while True:
    try:
        profile = instaloader.Profile.from_username(L.context, INSTAGRAM_USERNAME)
        
        for post in profile.get_posts():
            current_post_id = post.shortcode
            
            # Send message to Discord if a new post is detected
            if latest_saved_id is not None and current_post_id != latest_saved_id:
                message = f"📸 **New post from @{INSTAGRAM_USERNAME}!** \n{post.caption}\nhttps://instagram.com{current_post_id}"
              requests.post

          (DISCORD_WEBHOOK_URL, json={"content": message})
                print("New post sent to Discord!")
            
            latest_saved_id = current_post_id
            break  # Only inspect the newest post
            
    except Exception as e:
        print(f"Error checking Instagram: {e}")
        
    time.sleep(CHECK_INTERVAL)

                
