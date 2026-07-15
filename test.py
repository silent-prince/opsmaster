import streamlit as st
import time

# --- state
if "show_popup" not in st.session_state:
    st.session_state.show_popup = False
if "start_count" not in st.session_state:
    st.session_state.start_count = False

# --- callbacks
def open_popup():
    st.session_state.show_popup = True
    st.session_state.start_count = False

def confirm_yes():
    st.session_state.start_count = True
    st.session_state.show_popup = False

def confirm_no():
    st.session_state.show_popup = False
    st.session_state.start_count = False

# --- page content (simulate full page)
st.title("Page with lots of content")
for n in range(1, 21):
    st.subheader(f"Section {n}")
    st.write("This is some content. " * 6)

st.button("Show count", on_click=open_popup, key="show_count_btn")

# --- placeholder for overlay (rendered after main content)
overlay = st.empty()

# CSS + HTML for fixed overlay (uses !important to override Streamlit wrappers)
overlay_css = """
<style>
.fixed-overlay-backdrop {
  position: fixed !important;
  inset: 0 !important;
  background: rgba(0,0,0,0.45) !important;
  z-index: 9998 !important;
}
.fixed-overlay-box {
  position: fixed !important;
  left: 50% !important;
  top: 50% !important;
  transform: translate(-50%, -50%) !important;
  z-index: 9999 !important;
  background: white !important;
  padding: 22px !important;
  border-radius: 8px !important;
  box-shadow: 0 8px 30px rgba(0,0,0,0.3) !important;
  width: min(520px, 90%) !important;
}
.fixed-overlay-box .stButton > button {
  min-width: 110px !important;
}
</style>
"""

# --- render overlay when requested
if st.session_state.show_popup and not st.session_state.start_count:
    # inject CSS
    overlay.markdown(overlay_css, unsafe_allow_html=True)

    # render backdrop and box using the placeholder container
    with overlay.container():
        st.markdown('<div class="fixed-overlay-backdrop"></div>', unsafe_allow_html=True)
        st.markdown('<div class="fixed-overlay-box">', unsafe_allow_html=True)
        st.markdown("### ⚠️ Are you sure you want to print the count?")
        st.write("Click **Yes** to start printing the count, or **No** to cancel.")
        c1, c2 = st.columns([1, 1])
        with c1:
            st.button("Yes", on_click=confirm_yes, key="popup_yes")
        with c2:
            st.button("No", on_click=confirm_no, key="popup_no")
        st.markdown('</div>', unsafe_allow_html=True)

    # stop so the rest of the script doesn't run while popup is visible
    st.stop()
else:
    # clear overlay when not used
    overlay.empty()

# --- run the count only after confirmation
if st.session_state.start_count:
    st.success("Starting count...")
    for i in range(10):
        st.write(i)
        time.sleep(0.5)
    st.info("Done.")
    st.session_state.start_count = False
