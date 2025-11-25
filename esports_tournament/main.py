import streamlit as st

from managers import TournamentManager
from ui_pages import (
    page_tournament_info,
    page_teams_players,
    page_schedule_matches,
    page_record_results,
    page_leaderboard_stats,
    page_fun_zone,
)

DATA_FILE = "esports_tournament_data.json"


def get_manager() -> TournamentManager:
    if "manager" not in st.session_state:
        st.session_state["manager"] = TournamentManager.load_from_file(DATA_FILE)
    return st.session_state["manager"]


def main():
    st.set_page_config(page_title="E-Sports Tournament Organizer", layout="wide")
    st.title("🎮 E-Sports Tournament Organizer")

    manager = get_manager()

    menu = [
        "Tournament Info",
        "Teams & Players",
        "Schedule Matches",
        "Record Results",
        "Leaderboard & Stats",
        "Fun Zone 🎉",
    ]
    choice = st.sidebar.selectbox("Navigation", menu)

    if choice == "Tournament Info":
        page_tournament_info(manager)
    elif choice == "Teams & Players":
        page_teams_players(manager)
    elif choice == "Schedule Matches":
        page_schedule_matches(manager)
    elif choice == "Record Results":
        page_record_results(manager)
    elif choice == "Leaderboard & Stats":
        page_leaderboard_stats(manager)
    elif choice == "Fun Zone 🎉":
        page_fun_zone(manager)

    st.sidebar.markdown("---")
    if st.sidebar.button("💾 Save Data Now"):
        manager.save_to_file()
        st.sidebar.success("Data saved to JSON file.")

    st.sidebar.caption("Modular OOP-based E-Sports Tournament Manager with fun activities.")


if __name__ == "__main__":
    main()
