
import random

class StudyBot:

    def __init__(self):
        self.memory = []

        self.responses = {
            "exam": [
                "When is your exam? Let's make a study plan!",
                "Which subject is your exam about?",
                "What topic do you find most difficult?",
                "Have you tried practising past exam questions?",
                "Don't worry! One topic at a time. You've got this!"
            ],

            "stress": [
                "I'm sorry you're feeling stressed. What's worrying you?",
                "Take a short break and give yourself some time to relax.",
                "What's one small thing you can complete right now?",
                "Remember, you don't have to finish everything at once.",
                "Would making a simple study plan help you feel better?"
            ],

            "python": [
                "That's great! What Python concept are you learning?",
                "Are you practising loops, functions or classes?",
                "Would you like me to give you a small coding challenge?",
                "Learning to code takes practice. Keep going!",
                "What's the most challenging part of Python for you?"
            ],

            "assignment": [
                "When is your assignment due?",
                "What is your assignment about?",
                "Have you started working on it yet?",
                "Let's break your assignment into smaller tasks.",
                "Would you like help planning your assignment?"
            ],
            
            "quiz" : [
                  "When do you have your quiz?",
                  "Have your studied for it yet?",
                  " It helps to review your notes.",
            ],

            "lab" : [
                "When is your lab?"
                "Try doing some practice questions."
                "Don't forget about unit tests and assert statements."
            ],
              "project" : [
                   "When is your project due?",
                   "how far along are you with it?",
                   " remember to take it one step at a time",
                
            ],
            "motivation": [
                "Every small step brings you closer to your goal!",
                "You don't need to be perfect. Just keep making progress.",
                "Remember why you started. You can do this!",
                "Even 15 minutes of focused studying is a good start.",
                "Believe in yourself. Progress takes time!"
            ],

            "time": [
                "Try making a timetable with short study sessions.",
                "Which task is your highest priority today?",
                "Have you tried the Pomodoro technique?",
                "Let's organise your tasks based on their deadlines.",
                "Remember to include breaks in your schedule!"
            ],

            "concentration": [
                "Try studying in a quiet place without distractions.",
                "Put your phone away for 25 minutes and focus on one task.",
                "What usually distracts you while studying?",
                "Try taking short breaks between study sessions.",
                "Would setting a small study goal help you focus?"
            ],

            "revision": [
                "Try testing yourself instead of only rereading notes.",
                "Which topic would you like to revise today?",
                "Have you made flashcards for important concepts?",
                "Practising past questions can improve your confidence.",
                "Try explaining what you've learned in your own words."
            ],

            "greeting": [
                "Hello! How are you feeling about your studies today?",
                "Hi! What would you like to work on today?",
                "Hey! Ready to make some progress with your studies?"
            ],

            "default": [
                "Tell me more. I'd love to understand your situation.",
                "How does that make you feel?",
                "What do you think would help you right now?",
                "Can you tell me a little more about that?",
                "Is there anything I can help you with?"
            ]
        }

        self.keywords = {
            "exam": ["exam", "test", "quiz"],
            "stress": ["stress", "stressed", "worried", "anxious"],
            "python": ["python", "coding", "programming","lab"],
            "assignment": ["assignment", "homework", "project"],
            "motivation": ["motivation", "motivated", "lazy", "tired"],
            "time": ["time", "timetable", "schedule", "deadline"],
            "concentration": ["focus", "concentrate", "distracted"],
            "revision": ["revision", "revise", "review", "study"],
            "greeting": ["hello", "hi", "hey"]
        }

    def respond(self, text):

        text = text.lower().strip()

        if text in ["bye", "quit", "exit"]:
            return None

        self.memory.append(text)

        for topic, words in self.keywords.items():
            if any(word in text for word in words):
                return random.choice(self.responses[topic])

        return random.choice(self.responses["default"])

    def run(self):

        print("\nStudyBot: Hello! I'm your personal study assistant.")
        print("StudyBot: I can help with exams, assignments, motivation and more.")
        print("StudyBot: Type 'bye' whenever you want to leave.\n")

        while True:

            user_input = input("You: ")

            if not user_input.strip():
                print("StudyBot: Feel free to tell me what's on your mind!")
                continue

            response = self.respond(user_input)

            if response is None:
                print("\nStudyBot: Goodbye! Keep learning and believe in yourself!")
                break

            print("StudyBot:", response)


def main():
    bot = StudyBot()
    bot.run()


if __name__ == "__main__":
    main()

