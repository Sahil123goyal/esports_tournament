import streamlit as st
from managers import TournamentManager


def page_record_results(manager: TournamentManager):
    st.header("✅ Record Match Results")

    matches = list(manager.tournament.matches.values())
    if not matches:
        st.info("No matches to record. Schedule a match first.")
        return

    pending_matches = [m for m in matches if not m.is_played]
    if not pending_matches:
        st.info("All matches already have results.")
        return

    match_options = {
        f"#{m.match_id}: {m.team1} vs {m.team2} on {m.match_date}": m.match_id
        for m in pending_matches
    }

    selected_label = st.selectbox("Select Match", list(match_options.keys()))
    match_id = match_options[selected_label]

    score_team1 = st.number_input("Score — Team 1", min_value=0, step=1)
    score_team2 = st.number_input("Score — Team 2", min_value=0, step=1)

    if st.button("Save Result"):
        manager.record_match_result(match_id, int(score_team1), int(score_team2))
        manager.save_to_file()
        st.success("Result saved and leaderboard updated.")
