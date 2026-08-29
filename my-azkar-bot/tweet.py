import os
import random
import requests

# قائمة الأذكار الثابتة الموثوقة
AZKAR_LIST = [
    "كلمتان خفيفتان على اللسان، ثقيلتان في الميزان:\nسُبحان الله وبحمده.. سُبحان الله العظيم 🌿\n\n#أذكار #تسبيح",
    "من لزم الاستغفار جعل الله له من كل همٍّ فرجاً، ومن كل ضيقٍ مخرجاً..\nأستغفر الله العظيم وأتوب إليه 🤍\n\n#استغفار #أذكار",
    "اللهم إني أسألك علماً نافعاً، ورزقاً طيباً، وعملاً متقبلاً.\nصباح التيسير والخير 🌿\n\n#دعاء #أذكار",
    "يا حي يا قيوم برحمتك أستغيث، أصلح لي شأني كله ولا تكلني إلى نفسي طرفة عين 🤍\n\n#أذكار #دعاء",
    "لا حول ولا قوة إلا بالله.. كنز من كنوز الجنة 🌿\n\n#أذكار #تسبيح",
    "اللهم صلِّ وسلم وبارك على نبينا وحبيبنا محمد 🤍\n\n#الصلاة_على_النبي",
    "اللهم أنت ربي لا إله إلا أنت، خلقتني وأنا عبدك، وأنا على عهدك ووعدك ما استطعت 🌿\n\n#سيد_الاستغفار #أذكار"
]

BUFFER_GRAPHQL_URL = "https://api.buffer.com/graphql"

def post_to_buffer():
    token = os.getenv("BUFFER_ACCESS_TOKEN")
    profile_id = os.getenv("BUFFER_PROFILE_ID")
    text = random.choice(AZKAR_LIST)

    query = """
    mutation CreatePost($channelId: ChannelId!, $text: String!) {
      createPost(input: {
        channelId: $channelId
        text: $text
        mode: now
        schedulingType: direct
      }) {
        ... on PostActionSuccess {
          post {
            id
            status
          }
        }
        ... on PostActionError {
          type
          message
        }
      }
    }
    """

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {
        "query": query,
        "variables": {
            "channelId": profile_id,
            "text": text
        }
    }

    response = requests.post(BUFFER_GRAPHQL_URL, json=payload, headers=headers)
    print("Status Code:", response.status_code)
    print("Response:", response.text)

if __name__ == "__main__":
    post_to_buffer()
