import streamlit as st
from managers import TournamentManager


def page_fun_zone(manager: TournamentManager):
    st.header("🎉 Fun Zone — Mini Games & Voting")

    st.subheader("🏅 Fan Voting Polls")
    vote_type = st.selectbox("Choose a category", ["Best Player", "Best Team", "Best IGN"])

    if vote_type == "Best Player":
        all_players = []
        for t in manager.tournament.teams.values():
            for p in t.players:
                all_players.append(p.name)
        if all_players:
            selected = st.selectbox("Vote for Player", all_players)
            if st.button("Vote Player"):
                manager.fanvote.vote_player(selected)
                manager.save_to_file()
                st.success("Vote submitted.")
        else:
            st.info("No players available yet.")

    elif vote_type == "Best Team":
        teams = list(manager.tournament.teams.keys())
        if teams:
            selected = st.selectbox("Vote for Team", teams)
            if st.button("Vote Team"):
                manager.fanvote.vote_team(selected)
                manager.save_to_file()
                st.success("Vote submitted.")
        else:
            st.info("No teams available yet.")

    elif vote_type == "Best IGN":
        igns = []
        for t in manager.tournament.teams.values():
            for p in t.players:
                igns.append(p.ign)
        if igns:
            selected = st.selectbox("Vote for IGN", igns)
            if st.button("Vote IGN"):
                manager.fanvote.vote_ign(selected)
                manager.save_to_file()
                st.success("Vote submitted.")
        else:
            st.info("No players/IGNs available yet.")

    st.subheader("📊 Voting Results (Raw)")
    st.write("Team Votes:", manager.fanvote.team_votes)
    st.write("Player Votes:", manager.fanvote.player_votes)
    st.write("IGN Votes:", manager.fanvote.ign_votes)

    st.markdown("---")

    st.subheader("🎮 Mini Games")

    # Guess the winner
    st.write("**Guess the Winner**")
    teams = list(manager.tournament.teams.keys())
    if len(teams) >= 2:
        col1, col2 = st.columns(2)
        with col1:
            t1 = st.selectbox("Team 1", teams, key="gw1")
        with col2:
            t2 = st.selectbox("Team 2", [t for t in teams if t != t1], key="gw2")

        if st.button("Predict Winner"):
            winner = manager.minigames.guess_the_winner(t1, t2)
            st.success(f"Prediction: **{winner}** will win!")
    else:
        st.info("Need at least 2 teams for this game.")

    # Trivia
    st.write("**Trivia Time**")
    if st.button("Ask Me a Trivia Question"):
        q, ans = manager.minigames.trivia_question()
        st.info(q)
        st.write(f"Answer: **{ans}**")

    # Loot Box
    st.write("**Loot-Box Spin**")
    if st.button("Open Loot Box 🎁"):
        reward = manager.minigames.loot_box()
        st.success(f"You got: **{reward}**")

    # Random Team Mixer
    st.write("**Random Team Mixer**")
    if st.button("Mix Teams"):
        result = manager.minigames.random_team_mixer(teams)
        if result is None:
            st.info("Need at least 2 teams to mix.")
        else:
            t1, t2 = result
            st.write(f"Random Matchup: **{t1} vs {t2}**")

    st.markdown("---")

    st.subheader("🏆 Award Achievements")
    if teams:
        team_sel = st.selectbox("Select Team for Badge", teams)
        badge_text = st.text_input("Badge Title (e.g., 'Crowd Favorite', 'Unstoppable')")
        if st.button("Award Badge"):
            if badge_text.strip():
                manager.achievements.award(team_sel, badge_text.strip())
                manager.save_to_file()
                st.success(f"Badge '{badge_text}' awarded to {team_sel}.")
            else:
                st.warning("Enter a badge title.")
    else:
        st.info("No teams available for achievements.")
