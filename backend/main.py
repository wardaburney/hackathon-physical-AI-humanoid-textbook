# Step 1: Import libraries
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Step 2: Create FastAPI app
app = FastAPI()

# Step 3: Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # "*" matlab sab allowed
    allow_methods=["*"],
    allow_headers=["*"]
)

# Step 4: Book content (simple paragraphs)
BOOK_PARAGRAPHS = [
    """Physical AI is different from regular AI because it interacts with the real world
through sensors and actuators.  

It is used in machines that can see, hear, touch, or move.  
Some examples include:
- Self-driving robots that can move safely on roads
- Smart factory machines that can assemble products automatically
- Service robots that help humans in offices or homes

Physical AI combines software intelligence with mechanical systems,
making robots smarter and more capable.""",
    """Humanoid robots are machines that look and move like humans.  
They usually have:
- Head
- Torso
- Arms
- Legs

These robots are designed to work in human environments.  
Goals of humanoid robots:
- Assist humans in daily tasks
- Learn new skills from observation
- Adapt to new situations

Examples:
- Pepper (social robot)
- Atlas (Boston Dynamics robot)""",
"""Humanoid robots use many technologies together:

1. **Artificial Intelligence (AI)** — Helps robots make decisions
2. **Sensors** — Cameras, microphones, touch sensors for perception
3. **Actuators** — Motors and joints that allow movement
4. **Control Systems** — Software that manages actions and reactions

By combining these, robots can walk, talk, recognize objects,
and interact with humans safely.
""",
    """
Humanoid robots are used in many fields:

- **Healthcare:** Assist doctors, monitor patients, or provide therapy
- **Education:** Teach children or help in learning environments
- **Industry:** Work in factories, assembling products efficiently
- **Disaster Response:** Rescue operations in dangerous areas

These robots help humans complete tasks faster, safer, and more accurately.
""",
"""Physical AI is the combination of artificial intelligence and physical machines
that can sense, think, and act in the real world.  

This book will explain:
- What Physical AI is
- How humanoid robots work
- The technology behind them
- Real-world applications
- The future of these intelligent machines

By the end of this book, you will understand how AI and robotics
work together to create smart humanoid robots.""",
"""The future of humanoid robotics and Physical AI is very exciting.  

- Robots will become more intelligent and adaptable
- They will help humans in daily life and work
- AI and robotics together will transform industries

Physical AI will continue to grow, making the world smarter and more efficient.
"""
]

# Step 5: Simple similarity function (cosine)
def cosine_similarity(vec1, vec2):
    import math
    dot = sum([vec1[i]*vec2[i] for i in range(len(vec1))])
    norm1 = math.sqrt(sum([v*v for v in vec1]))
    norm2 = math.sqrt(sum([v*v for v in vec2]))
    if norm1*norm2 == 0:
        return 0
    return dot / (norm1*norm2)

# Step 6: Fake embedding function (beginner-friendly)
# Real embedding libraries like sentence-transformers are more advanced
def simple_embed(text):
    # Har character ka ASCII value add kar ke vector banate hain (super simple)
    vec = [ord(c) for c in text]
    return vec

# Step 7: Prepare embeddings for book
BOOK_EMBEDDINGS = [simple_embed(p) for p in BOOK_PARAGRAPHS]

# Step 8: Ask endpoint
@app.get("/ask")
def ask(q: str):
    q_vec = simple_embed(q)
    best_idx = 0
    best_score = -1
    for i in range(len(BOOK_EMBEDDINGS)):
        score = cosine_similarity(q_vec, BOOK_EMBEDDINGS[i])
        if score > best_score:
            best_score = score
            best_idx = i
    return {"answer": BOOK_PARAGRAPHS[best_idx]}