class Voting:
    """Represents a voting system for two candidates"""

    def __init__(self) -> None:
        """Initialize voting system"""

        self.__john_votes = 0
        self.__jane_votes = 0
        self.__voters: dict[int, str] = {}

    def get_john_votes(self) -> int:
        """Returns John votes"""
        return self.__john_votes

    def get_jane_votes(self) -> int:
        """Returns Jane votes"""
        return self.__jane_votes

    def get_total_votes(self) -> int:
        """Returns combined/total votes"""
        return self.__john_votes + self.__jane_votes

    def has_voted(self, voter_id: int) -> bool:
        """Check whether the voter has already voted"""
        return voter_id in self.__voters

    def cast_vote(self, voter_id: int, candidate: int) -> bool:
        """Cast a vote for the selected candidate"""
        if voter_id <= 0:
            return False

        if self.has_voted(voter_id):
            return False

        if candidate == 1:
            self.__john_votes += 1
            self.__voters[voter_id] = "John"
            return True

        elif candidate == 2:
            self.__jane_votes += 1
            self.__voters[voter_id] = "Jane"
            return True

        else:
            return False

    def load_votes(self, voters: dict[int, str]) -> None:
        """Restore previously saved voting records"""

        self.__voters = voters.copy()
        self.__john_votes = 0
        self.__jane_votes = 0

        for candidate in voters.values():
            if candidate == "John":
                self.__john_votes += 1
            elif candidate == "Jane":
                self.__jane_votes += 1
