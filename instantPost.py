import os
import requests
from crewai import Agent, Task, Crew, LLM
import datetime
from google import genai
from google.genai import types

# 1. Configuration
BUFFER_ACCESS_TOKEN = os.getenv("BUFFER_ACCESS_TOKEN")
# PROFILE_ID = os.getenv("PROFILE_ID")
IMAGE_FOLDER = "./my_posts"
# --- 1. SETUP ---

IMAGE_PATH = ".\my_posts\WhatsApp Image 2026-02-04 at 12.40.43 PM.jpeg" # The local image your designer made
PUBLIC_IMAGE_URL = "https://github.com/veeratechnology25/posts/blob/main/WhatsApp%20Image%202026-02-04%20at%2012.40.43%20PM.jpeg" # Buffer needs this link

# --- CONFIGURATION ---
GEMINI_KEY = os.getenv("GEMINI_KEY")
# The public URL where Buffer can find your images (e.g., https://yoursoftware.com/assets/ig/)
BASE_PUBLIC_URL = "https://github.com/veeratechnology25/posts/blob/main/" 

gemini_llm = LLM(model="gemini/gemini-2.5-flash-lite", api_key="GEMINI_KEY")

# --- THE AGENT ---
publisher = Agent(
    role='Software Marketing Publisher',
    goal='Write professional, high-converting B2B Instagram captions.',
    backstory='You are a SaaS marketing genius. You turn tech features into benefits.',
    llm=gemini_llm,
    verbose=True
)

# --- THE FUNCTIONS ---

def publish_to_buffer(image_name, post_now=True, days_offset=0):
    """
    Handles both Immediate Posting and Scheduling.
    """
    image_url = f"{BASE_PUBLIC_URL}{image_name}"
    
    # 1. Ask Gemini for the caption
    caption_task = Task(
        description=f"Write a viral caption for a software post about: {image_name}. Focus on ROI and efficiency. Include 5 hashtags.",
        expected_output="The caption text only.",
        agent=publisher
    )
    crew = Crew(agents=[publisher], tasks=[caption_task])
    caption = crew.kickoff()

    # 2. Prepare Buffer Payload
    url = "https://api.bufferapp.com/1/updates/create.json"
    headers = {'Authorization': f'Bearer pW78xqG5bGnzyajJKgwhY3DYLAC3fJ5MVzPsN2wrsON'}
    
    payload = {
    'profile_ids[]': '69d2b304031bfa423cd200af', # No brackets around the ID
    'text': caption,
    'media[photo]': image_url
    }

    if post_now:
        payload['now'] = True
        print(f"🚀 Posting {image_name} NOW...")
    else:
        # Schedule for X days from now at 10:00 AM
        future_date = datetime.datetime.now() + datetime.timedelta(days=days_offset)
        scheduled_time = future_date.strftime("%Y-%m-%dT10:00:00Z")
        payload['scheduled_at'] = scheduled_time
        print(f"📅 Scheduling {image_name} for {scheduled_time}...")

    # 3. Execute
    response = requests.post(url, data=payload, headers=headers)
    return response.json()


client = genai.Client(api_key=GEMINI_KEY)

# --- 2. SEE & THINK (Gemini Vision) ---
print("👀 Agent is analyzing your designer's work...")

with open(IMAGE_PATH, "rb") as f:
    image_bytes = f.read()

# This part tells Gemini to look at the image and write a caption
# response = client.models.generate_content(
#     model="gemini-2.5-flash-lite",
#     contents=[
#         types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
#         "You are a Social Media Manager. Look at this image created by our designer. "
#         "Write a high-converting Instagram caption for our software company based on what you see. "
#         "Include 5 trending hashtags. Return ONLY the caption text."
#     ]
# )

# caption = response.text
# print(f"✍️ Generated Caption: {caption}")
CAPTION = """Don't let technical issues sneak up on you! 🤫 As your business grows, so can your challenges. We're here to ensure your software is robust and ready for anything. Let's build a smooth-running future together.

#SoftwareDevelopment #TechSolutions #BusinessGrowth #ITSupport #Innovation"""
# 
# # --- 3. POST INSTANTLY (Buffer API) ---
def post_now(image_url, caption_text):
    print("🚀 Posting to Instagram...")
    url = "https://api.bufferapp.com/1/updates/create.json"
    headers = {'Authorization': f'Bearer {BUFFER_ACCESS_TOKEN}'}
    payload = {
        'profile_ids[]': [PROFILE_ID],
        'text': caption_text,
        'media[photo]': image_url,
        'now': True  # This triggers the instant post
    }
    
    res = requests.post(url, data=payload, headers=headers)
    return res.json()

def post_to_instagram():
    url = "https://api.bufferapp.com/1/updates/create.json"
    
    # Change 1: Buffer likes 'now': 'true' as a string in some versions
    # Change 2: Ensure profile_ids is a single string if you only have one ID
    payload = {
        'profile_ids[]': PROFILE_ID,
        'text': CAPTION,
        'media[photo]': PUBLIC_IMAGE_URL,
        'now': 'true'  
    }
    
    headers = {
        'Authorization': f'Bearer {BUFFER_ACCESS_TOKEN}',
        # Requests sets 'application/x-www-form-urlencoded' automatically when using 'data='
    }

    try:
        print("🛰️ Connecting to Buffer...")
        # We use data=payload for form-encoding
        response = requests.post(url, data=payload, headers=headers, timeout=15)
        
        response.raise_for_status() 
        
        print("✅ SUCCESS! Your post is live.")
        print("Response:", response.json())
        
    except requests.exceptions.HTTPError as e:
        print(f"❌ API ERROR: {e.response.status_code}")
        print(f"Details: {e.response.text}")
    except Exception as e:
        print(f"⚠️ ERROR: {e}")


# RUN IT!
import requests

# --- DATA FROM YOUR SCREENSHOT ---
ACCESS_TOKEN = os.getenv("BUFFER_ACCESS_TOKEN")
ORG_ID = os.getenv("ORG_ID")
PROFILE_ID = os.getenv("PROFILE_ID")

def post_to_insta_final():
    url = "https://api.bufferapp.com"
    
    # Corrected Query using Inline Fragments for PostActionPayload
    query = """
    mutation CreatePost($input: CreatePostInput!) {
      createPost(input: $input) {
        ... on PostActionSuccess {
          post {
            id
            state
          }
        }
        ... on PostActionError {
          error {
            message
            code
          }
        }
      }
    }
    """
    
    variables = {
        "input": {
            "organizationId": ORG_ID,
            "profileIds": [PROFILE_ID],
            "text": CAPTION,
            "media": {
                "photo": PUBLIC_IMAGE_URL
            },
            "postNow": True
        }
    }

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    print("🛰️ Sending Final GraphQL Mutation...")
    response = requests.post(url, json={"query": query, "variables": variables}, headers=headers)
    
    if response.status_code == 200:
        result = response.json()
        if "errors" in result:
            print("❌ Validation Error:", result["errors"])
        else:
            print("✅ SUCCESS! Check your Instagram feed right now.")
            print(result)
    else:
        print(f"❌ HTTP Error {response.status_code}: {response.text}")

post_to_insta_final()

# Run the final action
# result = post_now(PUBLIC_IMAGE_URL, caption)
print("✅ Done! Check your Instagram feed.")

# --- EXECUTION ---

# OPTION 1: Post the first image NOW
# publish_to_buffer("feature_update.jpg", post_now=True)

# OPTION 2: Schedule the remaining 9 posts (one per day)
# image_list = ["post2.png", "post3.png", "post4.png"] # your filenames
# for i, img in enumerate(image_list):
#     publish_to_buffer(img, post_now=False, days_offset=i+1)