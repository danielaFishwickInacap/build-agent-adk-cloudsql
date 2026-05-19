# Building Persistent AI Agents with ADK and CloudSQL CODELAB

[Codelab link](https://codelabs.developers.google.com/persistent-adk-cloudsql "Go here")

In this hands-on session, you will move beyond basic, stateless chatbots to create a Smart Cafe Concierge–an AI agent powered by Gemini that acts as a friendly barista. It takes coffee orders tracked in session state, remembers long-term dietary preferences in user-scoped state, and persists everything to a Cloud SQL PostgreSQL database. By the end, your agent remembers that you're lactose intolerant even after you restart the application and start a brand new conversation.

## What you'll learn
- Create an AI agent using Google's Agent Development Kit (ADK) with custom tools
- Define tools that read and write session state via ToolContext
- Distinguish between session-scoped state and user-scoped state (user: prefix)
- Provision a Cloud SQL PostgreSQL instance and connect to it from Cloud Shell
- Migrate from local storage (which is default when you use adk web command) to DatabaseSessionService for persistent storage with dedicated database
- Verify that agent memory persists across application restarts and across separate conversation sessions