import streamlit as st

st.set_page_config(
    page_title="Traffic Assistant",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 AI Traffic Assistant")
st.write("Ask me anything about traffic rules, road safety, or AI traffic monitoring.")

# ---------------------------------------------------
# Chat History
# ---------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------------------------------
# Clear Chat Button
# ---------------------------------------------------

if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# ---------------------------------------------------
# Display Previous Messages
# ---------------------------------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# ---------------------------------------------------
# Chat Input
# ---------------------------------------------------

question = st.chat_input("Ask your question...")

if question:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.write(question)

    user_question = question.lower().strip()

    # ---------------------------------------------------
    # Intelligent Keyword Matching
    # ---------------------------------------------------

    if "hello" in user_question or "hi" in user_question:
        answer = "👋 Hello! I'm your AI Traffic Assistant. How can I help you today?"

    elif "bye" in user_question or "thank" in user_question:
        answer = "🙏 You're welcome! Drive safe and follow the traffic rules."

    elif "red" in user_question:
        answer = "🔴 A RED traffic signal means STOP. Vehicles must stop before the stop line."

    elif "green" in user_question:
        answer = "🟢 A GREEN traffic signal means GO only if the road ahead is clear."

    elif "yellow" in user_question or "amber" in user_question:
        answer = "🟡 A YELLOW/AMBER signal means slow down and prepare to stop."

    elif "helmet" in user_question:
        answer = "🪖 Helmets protect your head and greatly reduce the risk of serious injuries."

    elif "seat belt" in user_question or "seatbelt" in user_question:
        answer = "🚘 Seat belts protect passengers during sudden braking and accidents."

    elif "zebra" in user_question:
        answer = "🚶 Zebra crossings are designated areas where pedestrians safely cross the road."

    elif "speed" in user_question:
        answer = "🚗 Always drive within the posted speed limit."

    elif "congestion" in user_question or "traffic jam" in user_question:
        answer = "🚦 Traffic congestion happens when too many vehicles use the road at the same time."

    elif "road safety" in user_question:
        answer = "🛣️ Road safety means following traffic rules to prevent accidents."

    elif "license" in user_question or "documents" in user_question:
        answer = (
            "📄 Drivers should carry:\n"
            "- Driving License\n"
            "- RC Book\n"
            "- Insurance Certificate\n"
            "- PUC Certificate"
        )

    elif "pedestrian" in user_question:
        answer = "🚶 Pedestrians should use footpaths and zebra crossings."

    elif "traffic police" in user_question:
        answer = "👮 Traffic police enforce traffic rules and ensure smooth traffic flow."

    elif "traffic rules" in user_question:
        answer = (
            "Important traffic rules:\n"
            "• Follow traffic signals.\n"
            "• Wear helmets and seat belts.\n"
            "• Don't overspeed.\n"
            "• Avoid mobile phone usage while driving.\n"
            "• Follow lane discipline."
        )

    elif "drunk" in user_question or "alcohol" in user_question or "dui" in user_question:
        answer = "🍺 Never drive under the influence of alcohol or drugs."

    elif "mobile phone" in user_question or "phone while driving" in user_question or "texting" in user_question:
        answer = "📵 Mobile phone usage while driving is one of the leading causes of road accidents."

    elif "overtake" in user_question or "overtaking" in user_question:
        answer = "🔀 Overtake only from the right side and only when it is safe."

    elif "lane" in user_question:
        answer = "🛣️ Lane discipline means staying in your lane and signaling before changing lanes."

    elif "one way" in user_question or "one-way" in user_question:
        answer = "➡️ One-way roads allow vehicles to move in only one direction."

    elif "u-turn" in user_question or "u turn" in user_question:
        answer = "↩️ Take U-turns only where permitted."

    elif "parking" in user_question:
        answer = "🅿️ Park only in designated parking zones."

    elif "horn" in user_question:
        answer = "📢 Avoid unnecessary honking, especially near hospitals and schools."

    elif "fine" in user_question or "penalty" in user_question or "challan" in user_question:
        answer = "💰 Violating traffic rules can result in fines and penalties."

    elif "signal jump" in user_question or "jumping signal" in user_question or "red light" in user_question:
        answer = "⛔ Jumping a red signal is dangerous and illegal."

    elif "school zone" in user_question or "school bus" in user_question:
        answer = "🏫 Drive slowly in school zones and always give priority to school buses."

    elif "accident" in user_question or "emergency" in user_question:
        answer = "🚑 In an accident, stop safely, call emergency services, and help injured people."

    elif "insurance" in user_question:
        answer = "📑 Vehicle insurance is mandatory and provides financial protection."

    elif "pollution" in user_question or "puc" in user_question:
        answer = "🌫️ Vehicles should have a valid Pollution Under Control (PUC) certificate."

    elif "night driving" in user_question or "fog" in user_question:
        answer = "🌙 Use headlights properly and reduce speed while driving at night or in fog."

    elif "roundabout" in user_question or "junction" in user_question:
        answer = "🔄 At roundabouts, give way to vehicles already inside."

    elif "cyclist" in user_question or "bicycle" in user_question:
        answer = "🚴 Maintain a safe distance while overtaking cyclists."

    elif "who are you" in user_question or "what can you do" in user_question:
        answer = "🤖 I'm an AI Traffic Assistant. I can answer questions about traffic rules, road safety, and AI-based traffic monitoring."

    elif "count" in user_question or "counting" in user_question:
        answer = "🔢 Vehicle counting uses AI to count vehicles crossing a virtual line."

    elif "line tracking" in user_question or "tracking line" in user_question or "crossing line" in user_question:
        answer = "📏 A virtual counting line is drawn across the road. Vehicles are counted when they cross it."

    elif "tracking" in user_question or "tracker" in user_question:
        answer = "🎯 Tracking assigns every detected vehicle a unique ID so it can be followed across frames."

    elif "detection" in user_question or "detect" in user_question:
        answer = "📹 Vehicle detection uses AI models like YOLO to identify vehicles from camera footage."

    elif "camera" in user_question or "cctv" in user_question:
        answer = "📷 Traffic cameras monitor roads for congestion, violations, and vehicle analysis."

    elif "number plate" in user_question or "license plate" in user_question or "anpr" in user_question:
        answer = "🔍 ANPR automatically reads vehicle number plates for toll collection and law enforcement."

    elif "flow" in user_question or "traffic volume" in user_question:
        answer = "📊 Traffic flow refers to the number of vehicles passing a location over time."

    elif "wrong way" in user_question or "wrong direction" in user_question:
        answer = "🚫 Wrong-way detection identifies vehicles moving against the permitted direction."

    elif "speed camera" in user_question or "speed detection" in user_question or "overspeeding detection" in user_question:
        answer = "⚡ Speed detection systems estimate vehicle speed using tracking across video frames."

    elif "yolo" in user_question:
        answer = "🤖 YOLO (You Only Look Once) is a real-time object detection model used to detect vehicles quickly and accurately."

    elif "bytetrack" in user_question:
        answer = "🛰️ ByteTrack is a multi-object tracking algorithm that assigns unique IDs to detected vehicles."

    else:
        answer = (
            "❌ Sorry, I couldn't understand your question.\n\n"
            "Try asking about:\n"
            "• Traffic signals\n"
            "• Helmet\n"
            "• Seat belt\n"
            "• Zebra crossing\n"
            "• Speed limits\n"
            "• Traffic congestion\n"
            "• Road safety\n"
            "• Vehicle detection\n"
            "• Vehicle tracking\n"
            "• YOLO\n"
            "• ByteTrack\n"
            "• ANPR\n"
            "• Traffic cameras"
        )

    # Save assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            import time
            time.sleep(1)
        st.write(answer)