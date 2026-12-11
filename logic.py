from PyQt6.QtWidgets import QWidget
from gui import Ui_Form
from voting import Voting
from storage import Storage

class Logic(QWidget, Ui_Form):
    """Manages the graphical voting application."""

    def __init__(self) -> None:
        """Initializes the application."""
        super().__init__()
        self.setupUi(self)

        self.voting = Voting()
        self.storage = Storage()

        self.load_saved_votes()
        self.update_vote_counts()

        self.button_quit.clicked.connect(self.close)
        self.button_vote.clicked.connect(self.submit_vote)

    def load_saved_votes(self) -> None:
        """Load previously saved vote records."""

        try:
            voters = self.storage.load_votes()
            self.voting.load_votes(voters)

        except RuntimeError:
            self.show_message("Unable to load voting records.", "red")
            self.button_vote.setEnabled(False)

    def update_vote_counts(self) -> None:
        """Update the displayed candidate and total vote counts"""

        self.label_john_votes.setText(str(self.voting.get_john_votes()))
        self.label_jane_votes.setText(str(self.voting.get_jane_votes()))
        self.label_total_votes.setText(str(self.voting.get_total_votes()))

    def show_message(self, message: str, color: str) -> None:
        """Display a message with the specified color."""

        self.label_message.setText(message)
        self.label_message.setStyleSheet(f"color: {color};")

    def submit_vote(self) -> None:
        """Validate voter information and process a vote"""

        try:
            voter_id = int(self.entry_id.text().strip())

            if voter_id <= 0:
                raise ValueError

        except ValueError:
            self.show_message("Enter a valid voter ID.", "red")
            return

        self.label_message.clear()

        if self.voting.has_voted(voter_id):
            self.show_message("Already Voted.", "red")
            return

        if self.radio_john.isChecked():
            candidate = 1
            candidate_name = "John"

        elif self.radio_jane.isChecked():
            candidate = 2
            candidate_name = "Jane"

        else:
            self.show_message("Please select a candidate.", "red")
            return

        if not self.storage.save_vote(voter_id, candidate_name):
            self.show_message("Unable to save vote.", "red")
            return

        self.voting.cast_vote(voter_id, candidate)
        self.update_vote_counts()
        self.show_message("Vote successfully recorded.", "green")

        self.clear_inputs()

    def clear_inputs(self) -> None:
        """Clear input fields for the next voter"""
        self.entry_id.clear()

        self.radio_john.setAutoExclusive(False)
        self.radio_jane.setAutoExclusive(False)

        self.radio_john.setChecked(False)
        self.radio_jane.setChecked(False)

        self.radio_john.setAutoExclusive(True)
        self.radio_jane.setAutoExclusive(True)

        self.entry_id.setFocus()