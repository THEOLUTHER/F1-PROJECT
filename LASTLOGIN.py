
import streamlit as st

class ServerMystery:
    def __init__(self):
        self.__suspects = ["Alex", "Sam", "Theo"]
        self.__answer = "Theo"

    @property
    def suspects(self):
        return self.__suspects

    def introduction(self):
        st.title("The Last Login")
        st.write("Someone accessed the university server.")
        st.write("Find the person responsible")

    def investigate(self):
        st.subheader("Digital Evidence")
        st.write("1. Server login happened at 00:14.")
        st.write("2. Alex's access card was used at 23:00.")
        st.write("3. Theo's laptop was connected at 00:14.")
        st.write("4. Sam left the building at 22:30.")

    def check_suspect(self, guess):
        return guess.lower() == self.__answer.lower()

    def play(self):
        self.introduction()

        if st.button("Investigate"):
            st.session_state.investigating = True

        if st.session_state.get("investigating", False):
            self.investigate()

            guess = st.selectbox(
                "Who accessed the server?",
                self.suspects
            )

            if st.button("Submit Answer"):
                if self.check_suspect(guess):
                    st.success("Case closed You found the suspect.")
                else:
                    st.error("Incorrect Try again.")


if "game" not in st.session_state:
    st.session_state.game = ServerMystery()
    st.session_state.investigating = False

game = st.session_state.game
game.play()
