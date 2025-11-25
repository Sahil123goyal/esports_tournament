import streamlit as st
from managers import TournamentManager


def page_teams_players(manager: TournamentManager):
    st.header("👥 Teams & Players")

    # Add team
    st.subheader("Add Team")
    new_team_name = st.text_input("Team Name")
    if st.button("Add Team"):
        if not new_team_name.strip():
            st.warning("Please enter a team name.")
        else:
            manager.add_team(new_team_name.strip())
            manager.save_to_file()
            st.success(f"Team '{new_team_name}' added.")

    st.subheader("Add Player to Team")
    team_names = list(manager.tournament.teams.keys())
    if not team_names:
        st.info("No teams yet. Add a team first.")
        return

    selected_team = st.selectbox("Select Team", team_names)
    player_name = st.text_input("Player Name")
    ign = st.text_input("In-Game Name (IGN)")
    role = st.text_input("Role (e.g., Support, Sniper, IGL)")

    if st.button("Add Player"):
        if not player_name.strip() or not ign.strip():
            st.warning("Player name and IGN are required.")
        else:
            manager.add_player_to_team(selected_team, player_name.strip(), ign.strip(), role.strip())
            manager.save_to_file()
            st.success(f"Player '{player_name}' added to team '{selected_team}'.")

    st.subheader("Current Teams")
    for team in manager.tournament.teams.values():
        with st.expander(f"Team: {team.name} ({len(team.players)} players)"):
            if team.players:
                for p in team.players:
                    st.write(f"- {p.name} ({p.ign}) — {p.role}")
            else:
                st.write("No players yet.")
