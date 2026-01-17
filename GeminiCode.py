import streamlit as st
import pandas as pd

# Basic Page Config
st.set_page_config(page_title="Baby Bet 2026", page_icon="👶")

st.title("👶 Welcome to Baby Bet!")
st.subheader("Place your bets on the newest family member!")

# --- DATABASE SIMULATION ---
# In a real app, these would be stored in a database like Supabase
if 'votes' not in st.session_state:
    st.session_state.votes = {'Boy': 12, 'Girl': 15}
if 'names' not in st.session_state:
    st.session_state.names = {"Oliver": 5, "Maya": 8, "Luna": 3}

# --- SECTION 1: THE SEX VOTE ---
st.write("### 👕 Boy or Girl? 👗")
col1, col2 = st.columns(2)

with col1:
    if st.button("Vote TEAM BOY"):
        st.session_state.votes['Boy'] += 1
        st.success("Vote cast for Boy!")

with col2:
    if st.button("Vote TEAM GIRL"):
        st.session_state.votes['Girl'] += 1
        st.success("Vote cast for Girl!")

# Display Results
st.bar_chart(pd.DataFrame.from_dict(st.session_state.votes, orient='index'))

---

# --- SECTION 2: THE NAME VOTE ---
st.write("### ❤️ Vote for your favorite Name")
st.info("Note: Only Parents can add new names to this list.")

for name, score in st.session_state.names.items():
    col_n1, col_n2 = st.columns([3, 1])
    col_n1.write(f"**{name}** ({score} votes)")
    if col_n2.button(f"Vote {name}"):
        st.session_state.names[name] += 1
        st.rerun()

---

# --- SECTION 3: ADMIN PANEL (Password Protected) ---
with st.expander("🔒 Parent/Admin Login"):
    password = st.text_input("Enter Password", type="password")
    if password == "baby2026": # Change this!
        new_name = st.text_input("Add a new name to the list:")
        if st.button("Add Name"):
            if new_name and new_name not in st.session_state.names:
                st.session_state.names[new_name] = 0
                st.success(f"Added {new_name}!")
                st.rerun()