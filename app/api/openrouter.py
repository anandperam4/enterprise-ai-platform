from openai import OpenAI

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="<OPENROUTER_API_KEY>",
)

completion = client.chat.completions.create(
  extra_headers={
    "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
    "X-OpenRouter-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
  },
  extra_body={},
  model="typesafe/jev-router",
  messages=[
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "What is in this audio, image and video?"
        },
        {
          "type": "input_audio",
          "input_audio": {
            "data": "UklGRnoGAABXQVZFZm10IBAAAAABAAEAQB",
            "format": "wav"
          }
        },
        {
          "type": "image_url",
          "image_url": {
            "url": "https://live.staticflickr.com/3851/14825276609_098cac593d_b.jpg"
          }
        },
        {
          "type": "video_url",
          "video_url": {
            "url": "https://storage.googleapis.com/cloud-samples-data/video/JaneGoodall.mp4"
          }
        }
      ]
    }
  ]
)
print(completion.choices[0].message.content)