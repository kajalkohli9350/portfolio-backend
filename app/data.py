"""Portfolio content. Single source of truth served to the frontend."""

QA = [
    {
        "label": "Who is Kajal?",
        "answer": "An AI Engineer and B.Tech CSE graduate with experience in LLM-powered automation and full-stack development.",
    },
    {
        "label": "AI experience?",
        "answer": "At GammaMoney, Kajal worked on the AI Credit Engine: workflows on the Anthropic API, prompt design, structured outputs, validation and error handling.",
    },
    {
        "label": "Best project?",
        "answer": "predictUs, an AI stock screener with OpenAI summaries, a custom query engine, health scoring, Redis caching and a Next.js frontend.",
    },
    {
        "label": "Why hire her?",
        "answer": "She covers the whole path: prompts and model choice, Python APIs and databases, and the React or Next.js interface on top.",
    },
]

STAGES = [
    {
        "label": "Input",
        "text": "Collect and clean only the data the task needs.",
        "code": '{ "applicant_id": "DEMO-001",\n  "monthly_income": 60000,\n  "monthly_debt": 18000 }',
    },
    {
        "label": "Prompt",
        "text": "State the task, the rules and the output shape.",
        "code": 'Analyze the profile.\nReturn JSON: { "summary", "flags" }\nUse only the data given.',
    },
    {
        "label": "Model",
        "text": "Call Claude with a model that fits the cost and speed needed.",
        "code": "response = client.messages.create(\n  model=MODEL, max_tokens=500,\n  messages=messages)",
    },
    {
        "label": "Validate",
        "text": "Check the reply before anything else uses it.",
        "code": "try:\n  result = Report.model_validate_json(text)\nexcept ValidationError as err:\n  retry_with(err)",
    },
    {
        "label": "Output",
        "text": "Pass clean, structured results downstream.",
        "code": '{ "summary": "Debt is 30% of income.",\n  "flags": [] }',
    },
]

# "answer" (index of the correct option) is kept server-side only.
QUIZ = [
    {
        "question": "A model sometimes returns broken JSON. What is the best fix?",
        "options": [
            "Hope a retry works",
            "Validate against a schema and retry with the error",
            "Parse it with string splitting",
        ],
        "answer": 1,
        "explain": "A schema catches bad replies, and the error message helps the retry.",
    },
    {
        "question": "Your summaries cost too much. What do you do first?",
        "options": ["Measure tokens per call", "Remove the whole feature", "Always use the largest model"],
        "answer": 0,
        "explain": "Measure first, then trim context, cache, or try a smaller model.",
    },
    {
        "question": "Users filter stocks by custom fields. What is safest?",
        "options": ["Run their raw SQL", "Let the model write any query", "Map a whitelisted schema to queries"],
        "answer": 2,
        "explain": "A whitelist keeps queries predictable and blocks injection.",
    },
]

LAYERS = [
    {
        "label": "AI / LLM",
        "items": [
            "Anthropic API (Claude)",
            "OpenAI Chat Completions",
            "Responses API + web search",
            "Workflow automation",
            "Structured prompting",
            "Cost and latency-aware models",
        ],
        "used": "Used in the GammaMoney AI Credit Engine and predictUs.",
    },
    {
        "label": "Backend",
        "items": ["Python", "FastAPI", "SQLAlchemy", "Alembic", "Redis", "JWT and OAuth2", "REST API design", "Node.js", "Express"],
        "used": "Used in predictUs, Tracktern AI and the wellness app.",
    },
    {
        "label": "Frontend",
        "items": ["Next.js", "React", "TypeScript", "Tailwind CSS"],
        "used": "Used across all three projects.",
    },
    {
        "label": "Data",
        "items": ["PostgreSQL", "MySQL", "MongoDB", "Dynamic query engines", "Weighted scoring", "Data pipelines"],
        "used": "Powers the predictUs screener and health score.",
    },
    {
        "label": "Tools",
        "items": ["Git", "GitHub", "Postman", "Docker-ready deployments", "Render", "Vercel"],
        "used": "For shipping and testing.",
    },
]

PROJECTS = [
    {
        "slug": "predictus",
        "category": "ai",
        "flagship": True,
        "kicker": "FLAGSHIP · AI",
        "title": "predictUs",
        "description": "An AI-powered stock screener: 200-word financial summaries, live price and news through web search, and a 0–100 health score shown as a gauge.",
        "tags": ["FastAPI", "PostgreSQL", "Redis", "OpenAI API", "Next.js", "TypeScript"],
        "highlights": [
            "Screener engine turns a whitelisted filter schema into SQLAlchemy queries",
            "Cost-efficient model choice after per-call token analysis",
            "Redis caching and pagination on high-traffic reads",
            "JWT and Google OAuth2 sign-in",
            "Layered routers, services and models with Alembic migrations",
        ],
        "link": None,
    },
    {
        "slug": "tracktern-ai",
        "category": "web",
        "flagship": False,
        "kicker": "FULL-STACK",
        "title": "Tracktern AI",
        "description": "A job application tracker on the MERN stack with JWT authentication.",
        "tags": ["React", "Node.js", "Express", "MongoDB"],
        "highlights": [],
        "link": "https://tracktern-ai.vercel.app",
    },
    {
        "slug": "mental-wellness",
        "category": "web",
        "flagship": False,
        "kicker": "FULL-STACK",
        "title": "Mental Wellness App",
        "description": "Mood tracking, breathing exercises and a music player on a REST API.",
        "tags": ["React", "Express", "MongoDB Atlas", "REST"],
        "highlights": [],
        "link": "https://mind-wellness-app-z9yo.vercel.app",
    },
]

NOTES = [
    {
        "title": "Ask for a shape",
        "body": "Define the fields you expect and give an example. Code can then check the reply instead of guessing at it.",
    },
    {
        "title": "Never trust, validate",
        "body": "Treat model output like user input: check it, retry with the error, and fail safely.",
    },
    {
        "title": "Count the tokens",
        "body": "Measure each call, then use the smallest model that passes your test cases. Cache what repeats.",
    },
]

EXPERIENCE = {
    "role": "AI Engineer · GammaMoney",
    "subtitle": "AI Credit Engine, Anthropic API",
    "points": [
        "Built automation workflows that cut reliance on manual, repetitive steps",
        "Integrated Claude models to analyze inputs and produce structured outputs",
        "Refined prompts for consistent, reliable responses",
        "Added validation and error handling before downstream use",
        "Tested and debugged pipelines with the team",
    ],
}

PROFILE = {
    "name": "Kajal Kohli",
    "email": "kohlikajal00@gmail.com",
    "phone": "+919350458683",
    "phone_display": "+91 93504 58683",
    "github": "https://github.com/kajalkohli9350",
    "linkedin": "https://www.linkedin.com/in/kajal-kohli-119866326",
}

SLIDER_LABELS = ["Liquidity", "Solvency", "Profitability", "Leverage health"]
