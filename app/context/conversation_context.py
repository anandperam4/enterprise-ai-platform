MAX_RECENT_MESSAGES = 8


def get_recent_conversation(
    messages: list[dict]
) -> list[dict]:

    if not messages:
        return []

    return messages[
        -MAX_RECENT_MESSAGES:
    ]
    
# Example Messages:    

# [
#     {
#         "role": "user",
#         "content": "I need to change my appointment."
#     },
#     {
#         "role": "assistant",
#         "content": "Which appointment do you want to change?"
#     }
# ]

# Later:
# Old messages
#     ↓
# Conversation summary

# Recent messages
#     ↓
# Keep raw

# So eventually:
# Summary
# +
# last 5–10 messages

# instead of sending an entire conversation.        