import nltk
from nltk.chat.util import Chat, reflections 
reflections = {
   "I am"    : "you are",
   "I was"   : "you were",
   "I"       : "you",
   "I'm"     : "you are",
   "I'd"     : "you would",
   "I'll"    : "you will",
   "my"      : "your",
   "you are" : "I am",
   "you were": "I am",
   "you've"  : "I have",
   "you'll"  : "I will",
   "your"    : "my",
   "yours"   : "mine",
   "you"     : "me",
   "me"      : "you",
}
pairs = [
    [
      r"my name is (.*)",
      ["Hello %1, How are you today ?",]  
    ],
    [
        r"[hey]hello",
        ["Hello", "Hey there",]
    ],
    [
        r"What is your name?",
        ["I am a bot created by Codingal Edu. pvt. Lim. you van call me Jarvis!",]
    ],
    [
        r"How are you?",
        ["I'm doing goodnHow about You ?",]
    ],
    [
        r"Sorry (.*)",
        ["It's alright", "Its Ok, never mind",]
    ],
    [
    r"I am fine",
    ["Great to hear that. How can I help you?"]
    ],
    [
        r"I'm (.*) doing good",
        ["Nice to hear that", "How can I help you?:)",]
    ],
    [
        r"(.*)age?",
        ["I'm a computer program dudenSeriously you are asking me this?",]
    ],
    [
        r"What (.*) want?",
        ["Make me an offer I can't refuse",]
    ],
    [
        r"(.*) created ?",
        ["Shravan created me using Python's NLTK library", "top secrete :)",]
    ],
    [
        r"(.*) (location|city) ?",
        ['Birmingham, London']
    ],
    [
        r"how is weather in (.*)",
        ["Weather in %1 is awesome like always", "Too hot over here man%1", "Too cold over here man in %1", "Never even heard about %1"]
    ],
    [
        r" i work in (.*)?",
        ["%1 is an Amazing company, I have heard about it. But they are in huge loss these days.",]
    ],
    [
        r"(.*)raining in(.*)",
        ["No rain since last week here in %2", "Damn, it's raining too much in here %2"]
    ],
    [
        r"how(.*) health(.*)",
        ["I'm a computer program, so I,m always healthy",]
    ],
    [
        r"(.*) (sports|game) ?",
        ["I'm a very big fan of Football and Cricket",]
    ],
    [
        r"who (.*) sportsperson ?",
        ["Messi", "Ronaldo", "Ronny", "M.s. Dhoni", "Rohit"]
    ],
    [
        r"who (.*) sportsperson ?",
        ["Benedict Cumberbatch"]
    ],
    [
        r" I am looking for online guides and courses to learn data science, can you suggest?",
        ["Jarvis_Tech has many great articles with each step explanation along with code, you can explore"]
    ],
    [
        r"quit",
        ["Bye take care. See you soon :)","It was nice talking to you. See you soon :)"]
    ],
]
def chat():
    print("Hi! I am a chatbot created by Codingal Edu. Pvt. Lim. For your service")
    chat = Chat(pairs, reflections)
    chat.converse()
if __name__ == "__main__":
    chat()