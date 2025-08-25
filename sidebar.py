import streamlit as st
from utils import time_ago_from_epoch
import constants

def populate_sessions_in_sidebar(sidebar_container, user_sessions: list) -> None:
    with sidebar_container.container():
        st.subheader("📂 Sessions")
        for session in user_sessions:
            url = f"?session_id={session['id']}"
            new_icon, is_current = "", ""
            if session.get("is_new", False):
                new_icon = constants.NEW_ICON
            if session.get("is_current", False):
                is_current = "id='current_session'"

            st.html(
                f"<div class='session-card' {is_current}>"
                f"   <a href='{url}' target='_parent' class='session-item'>"
                f"       <span>💬 Session ID: <b>{session['id']}</b> {new_icon}</span>"
                f"       <br><sup>Last Updated: {time_ago_from_epoch(session['lastUpdateTime'])}</sup>"
                f"   </a>"
                f"</div>"
            )
