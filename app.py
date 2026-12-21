
import streamlit as st
from chatbot import get_response

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Startupworld AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# --------------------------------------------------
# 2. CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #eef4ff 0%,
        #f5f0ff 50%,
        #ffffff 100%
    );
}

.block-container {
    max-width: 1000px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

h1 {
    color: #173B70 !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #244B83 !important;
    font-weight: 700 !important;
}

p {
    color: #394963;
}

.stButton > button {
    background: linear-gradient(
        120deg,
        #315FAD,
        #7957D5
    ) !important;
    color: #FFFFFF !important;
    border: 2px solid #FFFFFF;
    border-radius: 14px;
    padding: 14px 18px;
    font-weight: 700 !important;
    font-size: 16px !important;
    min-height: 55px;
    transition: all 0.25s ease;
}

.stButton > button p,
.stButton > button span,
.stButton > button div {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

.stButton > button:hover {
    background: linear-gradient(
        120deg,
        #7957D5,
        #315FAD
    ) !important;
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(49,95,173,0.3);
}

.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 12px;
    border: 1px solid #C9D8F0;
}

[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.90);
    border: 1px solid #DFE8F8;
    border-radius: 16px;
    padding: 14px;
    margin-bottom: 12px;
    box-shadow: 0 3px 12px rgba(35,65,110,0.05);
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

hr {
    border-color: #D8E3F5;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. SESSION STATE INITIALIZATION
# --------------------------------------------------

if "user_type" not in st.session_state:
    st.session_state.user_type = None

if "profile_completed" not in st.session_state:
    st.session_state.profile_completed = False

if "user_details" not in st.session_state:
    st.session_state.user_details = ""

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# 4. PAGE TITLE AND WELCOME BANNER
# --------------------------------------------------

st.title("🤖 Startupworld AI Assistant")

st.write(
    "Welcome to Startupworld.in! "
    "Let's explore your career opportunities."
)

# Compact HTML prevents paragraphs from being
# interpreted as code blocks by Markdown.

st.markdown("""
<div style="background:linear-gradient(120deg,#173B70,#7957D5);padding:35px 30px;border-radius:22px;color:white;margin-bottom:28px;box-shadow:0 8px 25px rgba(49,70,130,0.18);">
<div style="color:#FFFFFF;font-size:34px;font-weight:800;line-height:1.3;">🚀 Startupworld AI Assistant</div>
<p style="color:#F0EFFF;font-size:17px;margin-top:12px;">Your career journey starts here!</p>
<p style="color:#F0EFFF;">Discover opportunities, explore your interests and take the next step towards your dream career.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 5. STEP 1 - IDENTIFY THE VISITOR
# --------------------------------------------------

if st.session_state.user_type is None:

    st.subheader("👋 Hello! Welcome to Startupworld.in!")

    st.write(
        "I'm your AI assistant. "
        "Before we begin, I'd love to know a little about you!"
    )

    st.markdown("""
    <h2 style="text-align:center;">
        ✨ First, tell us about yourself!
    </h2>
    <p style="text-align:center;color:#65758F;">
        Let's personalise your experience.
    </p>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    if col1.button("🎓 Student", use_container_width=True):
        st.session_state.user_type = "Student"
        st.rerun()

    if col2.button("🌱 Fresher", use_container_width=True):
        st.session_state.user_type = "Fresher"
        st.rerun()

    if col3.button("💼 Experienced", use_container_width=True):
        st.session_state.user_type = "Experienced"
        st.rerun()


# --------------------------------------------------
# 6. STEP 2 - COLLECT PROFILE DETAILS
# --------------------------------------------------

elif not st.session_state.profile_completed:

    user_type = st.session_state.user_type

    st.success(f"Your category: {user_type}")

    # Student form
    if user_type == "Student":

        st.subheader("🎓 Tell me about your education!")

        course = st.text_input(
            "What course are you pursuing?",
            placeholder="Example: B.Tech Computer Science"
        )

        year = st.selectbox(
            "Which year are you studying?",
            [
                "First Year",
                "Second Year",
                "Third Year",
                "Final Year"
            ]
        )

    # Fresher form
    elif user_type == "Fresher":

        st.subheader("🌱 Let's get to know you!")

        qualification = st.text_input(
            "What is your highest qualification?",
            placeholder="Example: B.Tech, B.Sc, MCA"
        )

        skills = st.text_input(
            "What skills do you have?",
            placeholder="Example: Python, Java, Communication"
        )

    # Experienced user form
    else:

        st.subheader("💼 Let's understand your experience!")

        experience = st.selectbox(
            "How much work experience do you have?",
            [
                "Less than 1 year",
                "1–2 years",
                "3–5 years",
                "More than 5 years"
            ]
        )

        skills = st.text_input(
            "What are your main professional skills?",
            placeholder="Example: Python, Management, Testing"
        )

    # Continue button
    if st.button("Continue", use_container_width=True):

        # Validate Student details
        if user_type == "Student":

            valid = bool(course.strip())

            details = (
                f"Course: {course}, "
                f"Year: {year}"
            )

        # Validate Fresher details
        elif user_type == "Fresher":

            valid = bool(
                qualification.strip() and skills.strip()
            )

            details = (
                f"Qualification: {qualification}, "
                f"Skills: {skills}"
            )

        # Validate Experienced details
        else:

            valid = bool(skills.strip())

            details = (
                f"Experience: {experience}, "
                f"Skills: {skills}"
            )

        if valid:

            # Save profile information
            st.session_state.profile_completed = True

            st.session_state.user_details = (
                f"Category: {user_type}. {details}"
            )

            # Display the first assistant message
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": (
                        "Thank you for sharing! 😊 "
                        "Let's explore what interests you. "
                        "What are you currently looking for?"
                    )
                }
            ]

            st.rerun()

        else:

            st.warning(
                "Please complete all the required fields."
            )


# --------------------------------------------------
# 7. STEP 3 - AI CHAT CONVERSATION
# --------------------------------------------------

else:

    st.success(
        f"Your category: {st.session_state.user_type}"
    )

    st.subheader("💬 Your Startupworld AI Assistant")

    # Display conversation history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.chat_input("Ask me anything...")

    if prompt:

        # Save the user's message
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        # Provide profile information as AI context
        profile_context = {
            "role": "system",
            "content": (
                "User profile information:\n"
                + st.session_state.user_details
                + "\nUse this information when relevant. "
                "Respond naturally to the user's questions. "
                "Do not give unsolicited career guidance."
            )
        }

        with st.spinner("Thinking..."):

            answer = get_response(
                [profile_context] + st.session_state.messages
            )

        # Save the assistant's response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

    # Restart option
    st.divider()

    if st.button("🔄 Start Again", use_container_width=True):

        for key in [
            "user_type",
            "profile_completed",
            "user_details",
            "messages"
        ]:
            st.session_state.pop(key, None)

        st.rerun()
