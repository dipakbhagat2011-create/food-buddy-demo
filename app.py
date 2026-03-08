import streamlit as st
import pandas as pd
from datetime import date, timedelta

st.set_page_config(page_title="Food Buddy", page_icon="🛒", layout="wide")

# -------------------------
# Styling
# -------------------------
st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(180deg, #f8fbff 0%, #f4fff8 100%);
}
.block-container {padding-top: 1.2rem; padding-bottom: 2rem;}
.card {
    background: white;
    border: 1px solid #e7eef5;
    border-radius: 18px;
    padding: 18px;
    box-shadow: 0 8px 20px rgba(20,30,60,0.04);
    margin-bottom: 14px;
}
.hero {
    background: linear-gradient(135deg, #e6fff6 0%, #fff6e8 100%);
    border: 1px solid #e6efe8;
    border-radius: 24px;
    padding: 22px;
    margin-bottom: 16px;
}
.notice {
    background: #fff9eb;
    border-left: 5px solid #ffb84d;
    padding: 12px 14px;
    border-radius: 10px;
    margin: 10px 0;
}
.small-muted {
    color: #6b7b8d;
    font-size: 0.9rem;
}
.chat-bubble {
    background: #f7fbff;
    border: 1px solid #e4eef9;
    border-radius: 14px;
    padding: 10px 12px;
    margin-bottom: 8px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# Session state
# -------------------------
if "screen" not in st.session_state:
    st.session_state.screen = "register"

if "profile_complete" not in st.session_state:
    st.session_state.profile_complete = False

if "diet_complete" not in st.session_state:
    st.session_state.diet_complete = False

if "selected_store" not in st.session_state:
    st.session_state.selected_store = None

if "selected_trip" not in st.session_state:
    st.session_state.selected_trip = None

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"name": "Food Buddy", "text": "Please do not share personal details in this chat. Keep all conversations inside Food Buddy."},
        {"name": "Food Buddy", "text": "Kindly enable notifications from Food Buddies in your settings app."},
    ]

if "collab_items" not in st.session_state:
    st.session_state.collab_items = [
        {"item": "Rice (10 kg)", "split": "50% Aisha, 50% Omar"},
        {"item": "Mixed vegetables", "split": "Equal split among all participating students"},
    ]

if "created_trips" not in st.session_state:
    st.session_state.created_trips = []

today = date.today()

mock_stores = [
    {
        "name": "Food Buddies Grocery Shop",
        "distance": 5.0,
        "cultures": ["South Asian", "Middle Eastern", "African", "International"],
        "trips": [
            {"id": 1, "date": today, "time": "10:00 AM", "group_name": "Morning Saver Group", "members": 3, "max_people": 5, "car_available": False},
            {"id": 2, "date": today, "time": "04:30 PM", "group_name": "After Class Group", "members": 4, "max_people": 5, "car_available": True},
            {"id": 3, "date": today + timedelta(days=1), "time": "11:30 AM", "group_name": "Weekend Prep Group", "members": 2, "max_people": 4, "car_available": False},
        ],
    },
    {
        "name": "Loblaws Rideau",
        "distance": 2.1,
        "cultures": ["General", "International"],
        "trips": [
            {"id": 4, "date": today, "time": "01:00 PM", "group_name": "Campus Quick Trip", "members": 2, "max_people": 4, "car_available": False},
        ],
    },
    {
        "name": "T&T Supermarket",
        "distance": 4.8,
        "cultures": ["East Asian", "Southeast Asian", "International"],
        "trips": [
            {"id": 5, "date": today + timedelta(days=1), "time": "03:00 PM", "group_name": "Asian Pantry Group", "members": 3, "max_people": 5, "car_available": True},
        ],
    },
]

def get_all_stores():
    stores = []
    for s in mock_stores:
        new_store = dict(s)
        new_store["trips"] = list(s["trips"])
        for created in st.session_state.created_trips:
            if created["store_name"] == s["name"]:
                new_store["trips"].append(created)
        stores.append(new_store)
    return stores

def go_to(screen_name):
    st.session_state.screen = screen_name
    st.rerun()

# -------------------------
# Header
# -------------------------
st.markdown("""
<div class="hero">
    <h1 style="margin-bottom:6px;">🛒 Food Buddy</h1>
    <div class="small-muted">Collaborative grocery planning for uOttawa students only</div>
</div>
""", unsafe_allow_html=True)

progress_map = {
    "register": "Step 1 of 6 · Verify & create account",
    "diet": "Step 2 of 6 · Dietary & allergy details",
    "store_list": "Step 3 of 6 · Find or create a grocery trip",
    "group_pick": "Step 4 of 6 · Choose a student group",
    "transport": "Step 5 of 6 · Transportation choice",
    "chat": "Step 6 of 6 · Chat & collaborative list",
}
st.caption(progress_map.get(st.session_state.screen, ""))

# -------------------------
# Back/Home buttons
# -------------------------
col_a, col_b, _ = st.columns([1,1,5])
with col_a:
    if st.button("← Back", disabled=st.session_state.screen == "register", use_container_width=True):
        back_map = {
            "diet": "register",
            "store_list": "diet",
            "group_pick": "store_list",
            "transport": "group_pick",
            "chat": "group_pick",
        }
        st.session_state.screen = back_map.get(st.session_state.screen, "register")
        st.rerun()
with col_b:
    if st.button("🏠 Home", use_container_width=True):
        if st.session_state.profile_complete and st.session_state.diet_complete:
            st.session_state.screen = "store_list"
        else:
            st.session_state.screen = "register"
        st.rerun()

# -------------------------
# SCREEN 1: REGISTER
# -------------------------
if st.session_state.screen == "register":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Verify student card and create your profile")
    st.write("This registration step is completed once.")

    c1, c2 = st.columns(2)
    with c1:
        full_name = st.text_input("Full name")
        email = st.text_input("uOttawa email", placeholder="name@uottawa.ca")
        student_card = st.text_input("Student card number", placeholder="3000XXXX")
        year = st.selectbox("Year of study", ["1st year", "2nd year", "3rd year", "4th year", "Graduate", "Professional"])
    with c2:
        living = st.selectbox("Living situation", ["Off campus", "Residence", "With family", "Other"])
        campus_meet = st.selectbox("Preferred campus meeting point", ["University Centre", "Morisset Library", "CRX study area", "Community kitchen"])
        transit = st.selectbox("Preferred travel mode", ["Walking", "OC Transpo", "Rideshare / carpool", "Flexible"])

    st.markdown("""
<div class="notice">
<b>Safety recommendations</b><br>
1. Food Buddies recommends that students meet with friends or food buddies on University of Ottawa campus before carpooling or ridesharing to the grocery store they want to go to.<br>
2. Go to established grocery stores and avoid places that seem risky or not recognized.<br>
3. Students must pre-plan the amount, method, and location of the split through mutual discussion using the app chat.<br>
4. Students can make use of campus spaces such as community kitchens and study rooms for a fair split while keeping safe food-handling practices in mind.<br>
5. Avoid sharing personal details on the chat or during the trip.<br>
6. The highest level of safety is caution.
</div>
""", unsafe_allow_html=True)

    st.markdown("[Credible safe food-handling source: Health Canada – Safe food handling tips](https://www.canada.ca/en/health-canada/services/food-nutrition/food-safety/safe-food-handling-tips.html)")

    ack1 = st.checkbox("I understand the safety recommendations.")
    ack2 = st.checkbox("I understand that I should avoid sharing personal details.")
    ack3 = st.checkbox("I understand that student safety is their own responsibility and Food Buddy does not take responsibility for breaches of these recommendations.")

    if st.button("Verify and continue →", type="primary", use_container_width=True):
        if "@uottawa.ca" not in email.strip().lower():
            st.error("Only University of Ottawa students can register in this demo.")
        elif not (ack1 and ack2 and ack3):
            st.error("Please check all acknowledgements before continuing.")
        else:
            st.session_state.profile_complete = True
            go_to("diet")

    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------
# SCREEN 2: DIET
# -------------------------
elif st.session_state.screen == "diet":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Dietary restrictions, allergies, and religious requirements")
    st.write("Students complete this step only once during registration.")

    st.multiselect(
        "Health-related dietary needs",
        [
            "Anaphylaxis risk", "Nut allergy", "Dairy allergy", "Egg allergy", "Shellfish allergy",
            "Gluten intolerance / celiac", "Lactose intolerance", "Food intolerance", "None"
        ],
    )

    st.multiselect(
        "Religious dietary requirements",
        ["Halal", "Kosher", "Vegetarian for religious reasons", "Fasting considerations", "None"]
    )

    st.text_area("Anything else your group should know?", placeholder="Example: severe sesame allergy, avoid cross-contact.")

    if st.button("Save registration and go to trips →", type="primary", use_container_width=True):
        st.session_state.diet_complete = True
        go_to("store_list")
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------
# SCREEN 3: STORE LIST
# -------------------------
elif st.session_state.screen == "store_list":
    stores = get_all_stores()

    col1, col2, col3 = st.columns([2.2, 1.1, 0.8])
    with col1:
        search = st.text_input("Search grocery store of choice", placeholder="Search by store name")
    with col2:
        sort_by = st.selectbox("Sort", ["A–Z", "Z–A", "Morning–Evening", "Evening–Morning"])
    with col3:
        open_create = st.button("➕ New trip", use_container_width=True)

    with st.expander("Filters", expanded=True):
        f1, f2, f3, f4 = st.columns(4)
        with f1:
            selected_date = st.date_input("Date (day)", value=today, min_value=today)
        with f2:
            time_slot = st.selectbox("Time slot", ["Any", "Morning", "Afternoon", "Evening"])
        with f3:
            car_filter = st.selectbox("Car available", ["Any", "Yes", "No"])
        with f4:
            selected_cultures = st.multiselect(
                "Cultural preference",
                ["General", "International", "South Asian", "Middle Eastern", "African", "East Asian", "Southeast Asian"]
            )
        max_distance = st.slider("Distance between campus and grocery store (km)", 0.0, 10.0, 5.0, 0.5)

    if open_create:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Create a grocery store trip that others can join")
        a, b = st.columns(2)
        with a:
            store_name = st.selectbox("Grocery store", [s["name"] for s in stores], key="create_store")
            create_date = st.date_input("Trip date (day)", value=today, min_value=today, key="create_date")
            create_time = st.selectbox("Meeting time on campus", ["09:00 AM","10:00 AM","11:00 AM","01:00 PM","03:00 PM","05:00 PM","06:00 PM"], key="create_time")
        with b:
            max_people = st.selectbox("Maximum number of people who can join", [2,3,4,5], index=2, key="max_people")
            car_status = st.selectbox("Does the group already have a car / transportation arranged?", ["No", "Yes"], key="car_status")
            group_title = st.text_input("Student group title", placeholder="Example: Friday Budget Group", key="group_title")
        st.text_area("Trip planning notes", placeholder="Example: Meet at University Centre. Split rice, vegetables, and frozen food.", key="trip_notes")
        if st.button("Publish trip", type="primary", key="publish_trip"):
            st.session_state.created_trips.append({
                "id": 100 + len(st.session_state.created_trips),
                "date": create_date,
                "time": create_time,
                "group_name": group_title if group_title else "New Grocery Group",
                "members": 1,
                "max_people": max_people,
                "car_available": True if car_status == "Yes" else False,
                "store_name": store_name,
            })
            st.success("Trip created successfully.")
        st.markdown('</div>', unsafe_allow_html=True)

    filtered_stores = []
    for s in stores:
        if search and search.lower() not in s["name"].lower():
            continue
        if s["distance"] > max_distance:
            continue
        if selected_cultures and not any(c in s["cultures"] for c in selected_cultures):
            continue
        filtered_stores.append(s)

    if sort_by == "A–Z":
        filtered_stores.sort(key=lambda x: x["name"])
    elif sort_by == "Z–A":
        filtered_stores.sort(key=lambda x: x["name"], reverse=True)

    st.subheader("Grocery stores")
    for store in filtered_stores:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f"### {store['name']}")
        st.write(f"**Distance from campus:** {store['distance']} km")
        st.write(f"**Cuisine / cultural preference:** {', '.join(store['cultures'])}")
        if st.button(f"View student groups for {store['name']}", key=f"view_{store['name']}"):
            st.session_state.selected_store = store["name"]
            go_to("group_pick")
        st.markdown('</div>', unsafe_allow_html=True)

    st.subheader("Map (demo)")
    st.caption("Functional demo map only — location markers are illustrative.")
    df = pd.DataFrame({
        "lat": [45.4235, 45.4270, 45.4208],
        "lon": [-75.6830, -75.6905, -75.6775]
    })
    st.map(df)

# -------------------------
# SCREEN 4: GROUP PICK
# -------------------------
elif st.session_state.screen == "group_pick":
    stores = get_all_stores()
    selected_store = st.session_state.selected_store

    store = next((s for s in stores if s["name"] == selected_store), None)
    st.subheader(f"Student groups going to {selected_store}")

    if store:
        selected_date = today

        list1 = [t for t in store["trips"] if t["date"] == selected_date]
        list2 = sorted([t for t in store["trips"] if t["date"] >= today], key=lambda x: (x["date"], x["time"]))

        left, right = st.columns(2)

        with left:
            st.markdown("### List 1 · Selected date (today)")
            if list1:
                for trip in list1:
                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.write(f"**{trip['group_name']}**")
                    st.write(f"Date: {trip['date']} · Time: {trip['time']}")
                    st.write(f"Members: {trip['members']} / {trip['max_people']}")
                    st.write(f"Car available: {'Yes' if trip['car_available'] else 'No'}")
                    if st.button(f"Select {trip['group_name']}", key=f"sel_today_{trip['id']}"):
                        st.session_state.selected_trip = trip
                        go_to("transport")
                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.info("No groups found for the selected date.")

        with right:
            st.markdown("### List 2 · Closest upcoming groups")
            for trip in list2:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.write(f"**{trip['group_name']}**")
                st.write(f"Date: {trip['date']} · Time: {trip['time']}")
                st.write(f"Members: {trip['members']} / {trip['max_people']}")
                st.write(f"Car available: {'Yes' if trip['car_available'] else 'No'}")
                if st.button(f"Select upcoming {trip['group_name']}", key=f"sel_future_{trip['id']}"):
                    st.session_state.selected_trip = trip
                    go_to("transport")
                st.markdown('</div>', unsafe_allow_html=True)

# -------------------------
# SCREEN 5: TRANSPORT
# -------------------------
elif st.session_state.screen == "transport":
    trip = st.session_state.selected_trip
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Transportation prompt")

    if trip["car_available"]:
        st.info("This group is already using a car / transportation arrangement, so this question is not required for this demo.")
        if st.button("Continue to chat →", type="primary", use_container_width=True):
            go_to("chat")
    else:
        choice = st.radio(
            "Select one option:",
            [
                "I have a car that I will be using",
                "I will consider the group's car / transportation arrangement"
            ]
        )
        if st.button("Confirm and continue →", type="primary", use_container_width=True):
            if choice == "I have a car that I will be using":
                trip["car_available"] = True
            go_to("chat")
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------
# SCREEN 6: CHAT
# -------------------------
elif st.session_state.screen == "chat":
    trip = st.session_state.selected_trip

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Group chat")
    st.caption("Please do not share personal details and keep all conversations in the chat. Kindly enable notifications from Food Buddies in your settings app.")

    st.write(f"**Selected group:** {trip['group_name']}")
    st.write(f"**Car available:** {'Yes' if trip['car_available'] else 'No'}")
    st.write(f"**Maximum members:** {trip['max_people']}")

    st.markdown("### Chat messages")
    for msg in st.session_state.messages:
        st.markdown(f'<div class="chat-bubble"><b>{msg["name"]}:</b> {msg["text"]}</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns([0.8, 4.8, 0.8])
    with c1:
        attachment = st.selectbox("＋", ["Add", "Camera", "Collaborative list"], label_visibility="collapsed")
    with c2:
        typed = st.text_input("Type message", placeholder="Type here...")
    with c3:
        mic = st.button("🎤")

    if typed and st.button("Send message"):
        st.session_state.messages.append({"name": "You", "text": typed})
        st.rerun()

    if mic:
        st.info("Microphone demo activated.")

    if attachment == "Camera":
        st.info("Camera demo opened.")
    elif attachment == "Collaborative list":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Collaborative list")
        st.caption("The cost of collaborated or split items must be divided among relevant students according to their pre-accepted split plan.")

        item_name = st.text_input("Item name", placeholder="Example: Rice (10 kg)")
        split_plan = st.text_input("Split plan", placeholder="Example: 50% Aisha, 50% Omar")
        if st.button("Add item to collaborative list"):
            if item_name and split_plan:
                st.session_state.collab_items.append({"item": item_name, "split": split_plan})

        for item in st.session_state.collab_items:
            st.write(f"• **{item['item']}** → {item['split']}")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)