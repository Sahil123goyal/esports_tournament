from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional
from random import choice


@dataclass
class FanVote:
    """Tracks fan voting for fun categories."""
    player_votes: Dict[str, int] = field(default_factory=dict)
    team_votes: Dict[str, int] = field(default_factory=dict)
    ign_votes: Dict[str, int] = field(default_factory=dict)

    def vote_player(self, name: str):
        self.player_votes[name] = self.player_votes.get(name, 0) + 1

    def vote_team(self, name: str):
        self.team_votes[name] = self.team_votes.get(name, 0) + 1

    def vote_ign(self, ign: str):
        self.ign_votes[ign] = self.ign_votes.get(ign, 0) + 1


@dataclass
class MiniGames:
    """Mini fun interactive activities."""

    @staticmethod
    def guess_the_winner(team1: str, team2: str) -> str:
        return choice([team1, team2])

    @staticmethod
    def trivia_question() -> Tuple[str, str]:
        questions = {
            "Which game is famous for The International?": "DOTA 2",
            "Which role often leads a team in strategy?": "IGL (In-Game Leader)",
            "What is the full form of FPS?": "First Person Shooter",
            "Which game mode is common in Valorant and CS:GO?": "Bomb/Spike Defusal",
        }
        q = choice(list(questions.keys()))
        return q, questions[q]

    @staticmethod
    def loot_box() -> str:
        rewards = [
            "Legendary Skin",
            "Epic Emote",
            "Rare Voice Line",
            "Exclusive Banner",
            "Mythic Weapon Charm",
            "Animated Player Card",
        ]
        return choice(rewards)

    @staticmethod
    def random_team_mixer(teams: List[str]) -> Optional[tuple]:
        if len(teams) < 2:
            return None
        t1 = choice(teams)
        t2 = choice([t for t in teams if t != t1])
        return t1, t2


@dataclass
class Achievements:
    """Award achievements/badges to teams."""
    badges: Dict[str, List[str]] = field(default_factory=dict)

    def award(self, team: str, badge: str):
        if team not in self.badges:
            self.badges[team] = []
        if badge not in self.badges[team]:
            self.badges[team].append(badge)
