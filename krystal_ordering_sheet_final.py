import streamlit as st
import math

st.title("🥦 Krystal Vendor Ordering Sheet Guide")

# Step 1: Choose order day
order_day = st.selectbox("Which day are you placing the order on?", 
                         ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"])

# Delivery mapping
delivery_schedule = {
    "Sunday": ["Monday", "Tuesday"],
    "Monday": ["Wednesday"],
    "Tuesday": ["Thursday"],
    "Wednesday": ["Friday"],
    "Thursday": ["Saturday"]
}

# Ask which day we need to collect incoming inventory info for
incoming_days = {
    "Sunday": "Monday",
    "Monday": "Tuesday",
    "Tuesday": "Wednesday",
    "Wednesday": "Thursday",
    "Thursday": "Friday"
}

# Build-to numbers (pars)
build_to = {
    "Broccoli": 8,  # in boxes
    "Carrot half moon": 2,
    "Squash yellow": 1,
    "Squash green": 1,
    "Red pepper": 2,
    "Green pepper": 3,
    "Onion 1 inch": 3,
    "Carrot matchsticks": 3,
    "Cabbage shredded": 3,
    "Onion 1/2 inch": 3,
    "Brussel sprouts": 2,
    "Scallions": 1
}

# Units per item
units = {
    "Broccoli": "boxes",
    "Carrot half moon": "1/3 pans",
    "Squash yellow": "1/3 pans",
    "Squash green": "1/3 pans",
    "Red pepper": "1/3 pans",
    "Green pepper": "1/3 pans",
    "Onion 1 inch": "1/3 pans",
    "Carrot matchsticks": "1/2 pans",
    "Cabbage shredded": "1/2 pans",
    "Onion 1/2 inch": "1/3 pans",
    "Brussel sprouts": "2/3 pans",
    "Scallions": "boxes"
}

# Step 2: Gather current inventory
st.header("Current Inventory on Hand")

# Broccoli needs special handling
st.subheader("🥦 Broccoli Inventory")
broccoli_containers = st.number_input("How many broccoli containers are on hand?", min_value=0, step=1)
broccoli_boxes = st.number_input("How many broccoli boxes are on hand?", min_value=0, step=1)

# All other items
on_hand = {}
for item in build_to:
    if item != "Broccoli":
        on_hand[item] = st.number_input(f"{item} ({units[item]} on hand):", min_value=0, step=1)

# Step 3: Gather incoming inventory (based on next delivery day)
incoming_day = incoming_days[order_day]
st.header(f"Incoming Product for {incoming_day} Delivery")
incoming = {}

# Special broccoli handling for incoming
st.subheader(f"🥦 Broccoli Incoming for {incoming_day}")
incoming_broccoli_containers = st.number_input(f"How many broccoli containers are coming in on {incoming_day}?", min_value=0, step=1)
incoming_broccoli_boxes = st.number_input(f"How many broccoli boxes are coming in on {incoming_day}?", min_value=0, step=1)

# For other items
for item in build_to:
    if item != "Broccoli":
        incoming[item] = st.number_input(f"{item} coming in on {incoming_day} ({units[item]}):", min_value=0, step=1)

# Step 4: If Sunday, handle two delivery days
if order_day == "Sunday":
    st.header("Incoming Product for Monday Delivery")
    incoming_monday = {}
    for item in build_to:
        incoming_monday[item] = st.number_input(f"{item} coming in on Monday ({units[item]}):", min_value=0, step=1)

if st.button("Calculate Order"):
    st.subheader("📦 Order Summary")

    delivery_days = delivery_schedule[order_day]

    for day in delivery_days:
        st.write(f"### {day} Order")

        # Broccoli calculations
        par_boxes = build_to["Broccoli"]
        par_containers = par_boxes * 1.5

        # total containers on hand (current + incoming for appropriate days)
        total_on_hand_containers = broccoli_containers + broccoli_boxes * 1.5
        total_incoming_containers = incoming_broccoli_containers + incoming_broccoli_boxes * 1.5

        if order_day == "Sunday" and day == "Tuesday":
            total_on_hand_containers += incoming_monday["Broccoli"] * 1.5
        elif incoming_day in day:
            total_on_hand_containers += total_incoming_containers

        needed_boxes = math.ceil((par_containers - total_on_hand_containers) / 1.5)
        needed_boxes = max(0, needed_boxes)
        st.write(f"- Broccoli: **{needed_boxes} boxes**")

        # Other items
        for item, par in build_to.items():
            if item == "Broccoli":
                continue

            # Adjust for incoming days
            on_hand_total = on_hand[item]
            if order_day == "Sunday" and day == "Tuesday":
                on_hand_total += incoming_monday[item]
            elif incoming_day in day:
                on_hand_total += incoming[item]

            to_order = par - on_hand_total
            to_order = max(0, int(to_order))
            st.write(f"- {item}: **{to_order} {units[item]}**")
