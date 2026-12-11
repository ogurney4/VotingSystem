import csv


class Storage:
    """Manages the storage of voting data"""

    def __init__(self, filename: str = "votes.csv") -> None:
        """Initialize the storage filename"""

        self.__filename = filename

    def save_vote(self, voter_id: int, candidate: str) -> bool:
        """Save a voter's record to the CSV file"""

        try:
            with open(self.__filename, "a", newline="") as file:
                writer = csv.writer(file)
                if file.tell() == 0:
                    writer.writerow(["Voter_ID", "Candidate"])

                writer.writerow([voter_id, candidate])
            return True

        except OSError:

            return False

    def load_votes(self) -> dict[int, str]:
        """Load individual vote records from the CSV file"""
        voters: dict[int, str] = {}
        try:
            with open(self.__filename, "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)
                for row in reader:
                    voter_id = int(row[0])
                    candidate = row[1]
                    voters[voter_id] = candidate

                return voters

        except FileNotFoundError:
            return {}

        except (ValueError, IndexError, OSError) as error:
            raise RuntimeError("Unable to load voting records.") from error