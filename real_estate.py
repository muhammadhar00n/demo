import streamlit as st

def get_reply(user_message):
    msg = user_message.lower()

    if "hello" in msg or "hi" in msg:
        return "Hello! 👋 I'm your Real Estate Assistant. How can I help you today?"

    if "price" in msg:
        return "This property is listed at $350,000. Would you like financing info?"

    if "available" in msg:
        return "Yes, this property is currently available. Would you like to schedule a viewing?"

    if "view" in msg or "tour" in msg:
        return "Sure! Please tell me your preferred date and time."

    if "friday" in msg:
        return "Here are the available time slots: 2:00 PM, 3:30 PM, 5:00 PM."

    if "3:30" in msg:
        return "Your viewing is booked for 3:30 PM ✔️"

    return "I can help with property prices, availability, and bookings. Ask me anything!"


st.title("🏡 Real Estate Chatbot Demo")
st.write("A simple AI demo chatbot for real estate clients.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! How can I assist you today?"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"): st.write(user_input)

    reply = get_reply(user_input)
    with st.chat_message("assistant"): st.write(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
