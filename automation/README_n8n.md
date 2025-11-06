# n8n Automation Setup

This workflow connects:
- **Trigger**: HTTP webhook from n8n
- **Action**: Call NoteWise AI API
- **Output**: Return answer to user

## Setup
1. Export workflow from n8n as JSON
2. Import `n8n_workflow.json` into your n8n instance
3. Update API endpoint URL in n8n to your deployed backend
4. Test webhook: `POST /webhook` → RAG API → Response

## Nodes Used
- HTTP Request (POST to `/query`)
- Function (format response)