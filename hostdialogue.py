import random

HOST_LINES = {
    "welcome": [
        "Welcome to the School Board, {name}!",
        "Let's hear it for the students who are stepping up to the challenge!",
        "Are you ready to test your knowledge and have some fun?"],

        "correct": [
        "Great job, {name}! You're on a roll!",
        "Keep it up, {name}, you are on fire! Is it hot in here, or is it just me?",
        "Wow, {name}! You're really smarter than a fifth-grader!"], 
        
        "incorrect": [
        "That's okay, {name}. we can't win them all!",
        "Don't worry, {name}. You'll be back in the ring in no time!",
        "Keep trying, {name}! don't touch that dial!"],

        "too_slow": [
        "Oops, {name}, you were too slow! Better luck next time!",
        "TIME! {name}, you've gotta go fast!", 
        "TIME! {name}, it waits for no one!",],
}

def get_host_line(situation, name):
    if situation in HOST_LINES:
        lines = HOST_LINES[situation]
        return random.choice(lines).format(name=name)
    else:
        return "Invalid situation."

if __name__ == "__main__":
        print(get_host_line("welcome", "Connor"))
        print(get_host_line("incorrect", "Connor"))
        print(get_host_line("too_slow", "Connor"))