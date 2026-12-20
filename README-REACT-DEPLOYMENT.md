# SectorIQ React migration (preview)

This branch contains a Next.js frontend and a separate FastAPI backend. The original Streamlit app remains in `app.py` and the default `main` branch is unchanged.

## Frontend (Vercel)
- Framework preset: Next.js
- Root directory: repository root
- Build command: `npm run build`
- Environment variable: `NEXT_PUBLIC_API_BASE_URL` = public URL of the deployed FastAPI service

## Backend (Render)
- Blueprint: use `render.yaml`
- Add `GOOGLE_API_KEY` and `TAVILY_API_KEY` as private service environment variables.
- Set `CORS_ORIGINS` to the exact Vercel production URL (comma-separated if preview URLs are also needed).
- Health check: `/health`
- Start command: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

The backend retains the existing LangGraph research agent, Tavily web search, ChromaDB retrieval, Pandas analysis pipeline, Plotly chart generation and ReportLab PDF generation.

## Local development
1. Install Node.js 20 or later.
2. Run `npm install` then `npm run dev`.
3. In a separate Python environment, run `pip install -r backend/requirements.txt`.
4. Set backend environment variables in a local `.env` file (never commit it).
5. Run `uvicorn backend.main:app --reload --port 8000`.
6. Set `NEXT_PUBLIC_API_BASE_URL=http://localhost:8000` in `.env.local`.

## Important deployment notes
- This is a first migration scaffold; it has not yet been built or runtime-tested in this environment.
- Render free instances may still exceed memory limits when the local MiniLM model is first loaded for document retrieval. Lazy loading reduces idle/startup memory, but does not remove inference memory requirements.
- The ChromaDB collection must be available to the backend at runtime. A Render free filesystem is ephemeral; configure persistent storage or provision the collection during deployment. Do not rely on an ephemeral disk for durable user uploads.
- The existing dataset profiling module may be memory intensive. Profiling can be made optional in a later optimization without changing the analysis metrics.
- The React quantitative results currently show returned metrics and raw summary/chart metadata; interactive Plotly chart rendering and richer report formatting are still to be completed.
- The root `.gitignore` now ignores `data/chroma_db/` for future files, but this does not untrack an already committed database or remove it from Git history.
