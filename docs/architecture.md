# Architecture

## Components

1. **Frontend**
   - Built with Streamlit
   - Collects user question
   - Displays plan, findings, summary, and action points

2. **Backend**
   - Built with FastAPI
   - Exposes `/research` API endpoint
   - Runs the research agent

3. **Agent Layer**
   - Creates task plan
   - Calls document search tool
   - Calls summarization tool
   - Calls action generation tool

4. **Tools Layer**
   - Local document search
   - Summary generator
   - Action point generator
   - Confidence calculator

## Future Production Version

- Replace keyword search with vector search
- Add file upload and PDF parsing
- Add OpenAI, Claude, or Gemini integration
- Add source citations
- Add database for chat history
