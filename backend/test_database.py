
from database import (
    initialize_database,
    save_message,
    get_conversation_history
)

initialize_database()

save_message("session_101", "user", "My name is Ravi")
save_message("session_101", "assistant", "Nice to meet you!")

history = get_conversation_history("session_101")

for message in history:
    print(message)
