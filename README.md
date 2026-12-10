# TyTalk — Every question is a trip into space

<p align="center">
  <img src="docs/images/landing.jpg" alt="TyTalk landing page with the Orb star and a Get Started button" width="320" />
</p>

**TyTalk** takes children aged 5 to 15 on a journey through astronomy and space. Kids talk to **Orb**, a friendly star-shaped companion, and Orb answers out loud with short, clear explanations.

Ask why there is day and night, how the Moon changes shape, whether black holes are real, or how a rocket reaches orbit. Each answer comes with pictures, animations and simple simulations, so kids don't just hear about space; they **see** it at work.

<video src="docs/images/tytalk-pitch.mp4" controls width="720"></video>

> [Watch the 30-second pitch video](docs/images/tytalk-pitch.mp4)

---

## The problem

- Astronomy fascinates children, but books and videos are often too long, too dry, or full of jargon.
- Kids ask "Why?" nonstop. Parents and teachers don't always have a simple, accurate, age-appropriate answer ready.
- The internet opens up the whole world, but not all of it is safe for children.

## The solution

TyTalk is a learning companion that:

- **Talks naturally.** Kids ask in their own words, and Orb replies in short, easy-to-follow sentences.
- **Teaches with pictures and simulations.** Orb becomes the Sun, Earth, Moon, a spiral galaxy or a black hole to show exactly what it is describing.
- **Explains with familiar examples.** A ball, a flashlight or a cookie stands in for abstract ideas.
- **At home in space, open to curiosity.** Orb shines at astronomy and also answers other child-safe questions.
- **Built with children in mind.** Orb is instructed not to ask for a school name, address, phone number or photo, and to decline grown-up topics gently. These rules rely on the AI model, so an adult should stay nearby.

<p align="center">
  <img src="docs/images/talk-start.jpg" alt="Orb waiting for a question on the talk screen" width="360" />
  &nbsp;
  <img src="docs/images/talk-conversation.jpg" alt="A child asks why there is day and night, and Orb answers with a simple ball-and-torch example" width="360" />
</p>

## What kids and families get

| For kids | For parents and teachers |
|---|---|
| Understand eclipses, seasons and tides | An always-available space tutor that explains at the child's level |
| Ask questions freely, without fear of asking again | Answers written for ages 5–15 |
| Remember what they learn through pictures and interactive play | Conversations are not stored. Messages are sent to your chosen AI provider, and a few traits such as preferred name or interests are saved |
| A new space fact every day | Easy to use at home or in class, with nothing more than a web browser |

## Highlights of the experience

- **Orb, the star friend**: a cheerful, lively voice that keeps kids curious.
- **Shape-shifting visuals**: Orb turns into the Sun, Earth, Moon, a galaxy or a black hole when the story calls for it.
- **Space simulations**: day and night, Moon phases, solar and lunar eclipses, the Solar System, gravity on Earth, Mars, Jupiter, tides, auroras, the life cycle of a star, and rockets lifting off.
- **Illustrations as Orb speaks**: related pictures appear as the explanation unfolds.
- **Short answers**: a few sentences at a time, enough to understand and enough to make kids want to ask more.

## Who it's for

- **Children aged 5–15** who want to explore the universe in a fun, easy way.
- **Parents** who want their kids to learn real science in a safe environment.
- **Teachers and educators** who need vivid visuals for astronomy lessons.

## How it works

![TyTalk high level architecture](docs/images/architecture.png)

1. The web app sends the question to FastAPI with a JWT.
2. The harness checks the input, picks a fast or planned route, and looks up passages in a local corpus of NASA, ESA and Chandra PDFs (BM25 and FAISS).
3. The language model streams the reply. Each sentence is voiced on the CPU and sent back as Server-Sent Events, so text, voice and visuals play on one clock.

The corpus index is built offline and only read at run time.

## Quick start

Requirements: Docker, a Supabase project and an API key for an OpenAI-compatible model.

1. Copy the example configuration:

   ```bash
   cp .env.example .env
   ```

   Set `SUPABASE_URL`, `SUPABASE_SECRET_KEY`, `JWT_SECRET` and `LLM_API_KEY`. Never commit `.env`.

2. Create the tables once: run `supabase/schema.sql` in your Supabase SQL editor.

3. Start the API and the web app:

   ```bash
   docker compose up -d
   ```

4. Open http://localhost:5174 and start talking with Orb.

## Tests

```bash
cd backend && .venv/bin/python -m pytest
```

```bash
cd frontend && npm test
```

## Tech stack

- **Backend**: FastAPI, Python 3.12, Supabase (Postgres), JWT authentication.
- **Frontend**: React, Vite, TypeScript.
- **AI**: any OpenAI-compatible endpoint (OpenRouter, OpenAI, DeepSeek, Gemini, Qwen and more) or Anthropic. Switching is a configuration change.
- **Retrieval and voice**: FAISS, BM25, all-MiniLM-L6-v2 embeddings, tiny-voca text to speech.
- **Deployment**: Docker Compose locally, Vercel in production.

Design and data documentation:

- [Technical overview](docs/technical-overview.md)
- [Database ERD](docs/erd.md)
- [Space design system](docs/space-design-system.html)

---

**TyTalk**: every question a child asks is a new flight into space.
