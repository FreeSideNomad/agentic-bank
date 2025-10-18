# Using Claude Code CLI for Custom LLM Workflows

**A Complete Guide to Repurposing Claude Code as an Agentic Prompt Interpreter**

---

## Table of Contents

1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Core Concepts](#core-concepts)
4. [Implementation Guide](#implementation-guide)
5. [Code Examples](#code-examples)
6. [Setup Instructions](#setup-instructions)
7. [Troubleshooting](#troubleshooting)

---

## Overview

### The Core Concept

Instead of using Claude Code for writing code, we repurpose it as an **agentic prompt interpreter** that converts natural language (text or voice) into structured commands for a custom UI.

### What This Enables

- Multi-user web applications with voice/text input
- UI command generation from natural language
- Agentic workflows without building from scratch
- Reuse of battle-tested infrastructure

### Key Advantages

✅ **Reuse existing infrastructure** - Process management, streaming, sessions  
✅ **Multi-session support** - Each user gets isolated Claude process  
✅ **No licensing issues** - Using Claude Code as intended  
✅ **Agentic capabilities** - Tool use, reasoning, MCP support  
✅ **Scalable** - Handle concurrent users  

---

## Architecture

### High-Level Flow

```
User Input (Voice/Text)
    ↓
Convert to Text
    ↓
Send to Claude Code CLI
    ↓
Claude interprets as UI commands (not code)
    ↓
Return structured JSON commands
    ↓
Your UI executes those commands
```

### Component Stack

```
┌─────────────────────────────────────────┐
│  Frontend (Voice/Text Input)            │
│  - Speech-to-text conversion            │
│  - Simple web interface                 │
└──────────────┬──────────────────────────┘
               │ HTTP/WebSocket
               ↓
┌─────────────────────────────────────────┐
│  Your Middleware (Optional)             │
│  - Add UI-specific system prompts       │
│  - Parse responses into UI commands     │
│  - Handle authentication                │
└──────────────┬──────────────────────────┘
               │
               ↓
┌─────────────────────────────────────────┐
│  Claude Code WebUI Backend (Reused)     │
│  - Process spawning                     │
│  - Session management                   │
│  - WebSocket streaming                  │
└──────────────┬──────────────────────────┘
               │ Spawns
               ↓
┌─────────────────────────────────────────┐
│  Claude Code CLI Process                │
│  - Interprets prompt                    │
│  - Returns structured response          │
│  - Has access to tools/MCP if needed    │
└─────────────────────────────────────────┘
```

### Multi-Session Architecture

```
Multiple Web Users
├── User A (Browser)
│   ├── Session 1 → Claude Process 1
│   └── Session 2 → Claude Process 2
├── User B (Mobile)
│   └── Session 3 → Claude Process 3
└── User C (Browser)
    ├── Session 4 → Claude Process 4
    └── Session 5 → Claude Process 5

All managed by Multi-Session Manager ↑
```

---

## Core Concepts

### 1. Prompt Engineering is Key

The difference between traditional use and your use case is **entirely in the prompt**:

**Traditional Use:**
```javascript
Prompt: "Create a login form"
Output: React/HTML code
```

**Your Use Case:**
```javascript
Prompt: `You are a UI command interpreter. 
User said: "Create a login form"

Respond ONLY with JSON:
{
  "commands": [
    {"type": "create_form", "fields": ["email", "password"]}
  ]
}`

Output: Structured JSON commands
```

### 2. Session Isolation

Each user/session gets:
- Separate Claude Code process
- Independent context
- Isolated state
- No cross-contamination

### 3. Reusable Backend

Use claude-code-webui backend as-is:
- Already handles process spawning
- Already has WebSocket streaming
- Already manages sessions
- Already tested and working

### 4. Voice Input Options

Three approaches:
1. **Browser Speech API** (requires HTTPS/localhost)
2. **External API** (Google Speech, Whisper, etc.)
3. **Text fallback** (always works)

---

## Implementation Guide

### Step 1: Install Prerequisites

```bash
# Install Claude Code CLI
npm install -g @anthropic-ai/claude-code

# Authenticate
claude auth login

# Clone claude-code-webui (for backend)
git clone https://github.com/sugyan/claude-code-webui.git
cd claude-code-webui/backend

# Install dependencies
npm install
# OR
deno install
```

### Step 2: Set Up Multi-Session Backend

Create `multi-session-server.js`:

\`\`\`javascript
// See "Multi-Session Manager Code" section below
\`\`\`

### Step 3: Create Your Frontend

Choose one:
- Voice-enabled UI (requires HTTPS/localhost)
- Text-only UI (works anywhere)
- Hybrid (both options)

See "Frontend Code" section below.

### Step 4: Define Your UI Command Schema

Example command structure:

```json
{
  "commands": [
    {
      "type": "create_button",
      "target": "sidebar",
      "properties": {
        "label": "Submit",
        "color": "blue",
        "onClick": "handleSubmit"
      }
    },
    {
      "type": "show_modal",
      "properties": {
        "title": "Welcome",
        "content": "Hello, user!"
      }
    },
    {
      "type": "navigate",
      "target": "/dashboard"
    }
  ]
}
```

### Step 5: Craft Your System Prompt

```javascript
const systemPrompt = `
You are a UI command interpreter for a web application.

When the user describes what they want, respond with JSON commands.

Available commands:
- create_button: Create a button element
- update_text: Update text content
- show_modal: Display a modal dialog
- navigate: Navigate to a URL
- style_element: Apply CSS styling
- create_form: Create a form with fields

Response format:
{
  "commands": [
    {"type": "command_name", "properties": {...}}
  ]
}

Examples:
User: "Add a blue submit button"
Response: {"commands": [{"type": "create_button", "properties": {"color": "blue", "label": "Submit"}}]}

User: "Show welcome message"
Response: {"commands": [{"type": "show_modal", "properties": {"title": "Welcome", "content": "Hello!"}}]}

IMPORTANT: 
- Respond ONLY with valid JSON
- No explanations outside the JSON
- Include all necessary properties
`;
```

---

## Code Examples

### Multi-Session Manager Code

\`\`\`typescript
/**
 * multi-session-server.js
 * 
 * Manages multiple concurrent Claude Code sessions
 * for different users/web sessions
 */

import { spawn, ChildProcess } from 'child_process';
import { EventEmitter } from 'events';
import express from 'express';
import { WebSocketServer, WebSocket } from 'ws';
import { v4 as uuidv4 } from 'uuid';

interface Session {
  sessionId: string;
  userId: string;
  workingDirectory: string;
  claudeProcess: ChildProcess | null;
  websockets: Set<WebSocket>;
  createdAt: Date;
  lastActivity: Date;
  state: 'idle' | 'processing' | 'waiting_input';
}

class MultiSessionManager extends EventEmitter {
  private sessions: Map<string, Session> = new Map();
  private userSessions: Map<string, Set<string>> = new Map();
  private maxSessionsPerUser: number = 5;
  private sessionTimeout: number = 30 * 60 * 1000; // 30 minutes

  constructor(config?: { maxSessionsPerUser?: number; sessionTimeout?: number }) {
    super();
    if (config?.maxSessionsPerUser) this.maxSessionsPerUser = config.maxSessionsPerUser;
    if (config?.sessionTimeout) this.sessionTimeout = config.sessionTimeout;
    
    setInterval(() => this.cleanupStaleSessions(), 60000);
  }

  createSession(userId: string, workingDirectory: string): string {
    const userSessionCount = this.userSessions.get(userId)?.size || 0;
    if (userSessionCount >= this.maxSessionsPerUser) {
      throw new Error(\`User \${userId} has reached maximum session limit\`);
    }

    const sessionId = uuidv4();
    const session: Session = {
      sessionId,
      userId,
      workingDirectory,
      claudeProcess: null,
      websockets: new Set(),
      createdAt: new Date(),
      lastActivity: new Date(),
      state: 'idle'
    };

    this.sessions.set(sessionId, session);
    
    if (!this.userSessions.has(userId)) {
      this.userSessions.set(userId, new Set());
    }
    this.userSessions.get(userId)!.add(sessionId);

    this.emit('session_created', { sessionId, userId });
    return sessionId;
  }

  async startClaudeProcess(sessionId: string, prompt: string): Promise<void> {
    const session = this.sessions.get(sessionId);
    if (!session) {
      throw new Error(\`Session \${sessionId} not found\`);
    }

    if (session.claudeProcess) {
      throw new Error(\`Session already has an active Claude process\`);
    }

    session.state = 'processing';
    session.lastActivity = new Date();

    const claudeProcess = spawn('claude', [
      '-p',
      prompt,
      '--output-format', 'stream-json',
      '--dangerously-skip-permissions'
    ], {
      cwd: session.workingDirectory,
      stdio: ['pipe', 'pipe', 'pipe']
    });

    session.claudeProcess = claudeProcess;

    claudeProcess.stdout.on('data', (data: Buffer) => {
      const text = data.toString();
      this.broadcastToSession(sessionId, {
        type: 'output',
        content: text,
        sessionId
      });
    });

    claudeProcess.stderr.on('data', (data: Buffer) => {
      this.broadcastToSession(sessionId, {
        type: 'error',
        content: data.toString(),
        sessionId
      });
    });

    claudeProcess.on('exit', (code) => {
      session.claudeProcess = null;
      session.state = 'idle';
      this.broadcastToSession(sessionId, {
        type: 'complete',
        exitCode: code,
        sessionId
      });
    });
  }

  addWebSocket(sessionId: string, ws: WebSocket): void {
    const session = this.sessions.get(sessionId);
    if (!session) {
      throw new Error(\`Session \${sessionId} not found\`);
    }

    session.websockets.add(ws);
    session.lastActivity = new Date();

    ws.on('close', () => {
      session.websockets.delete(ws);
    });
  }

  private broadcastToSession(sessionId: string, message: any): void {
    const session = this.sessions.get(sessionId);
    if (!session) return;

    const messageStr = JSON.stringify(message);
    session.websockets.forEach(ws => {
      if (ws.readyState === WebSocket.OPEN) {
        ws.send(messageStr);
      }
    });
  }

  stopSession(sessionId: string): void {
    const session = this.sessions.get(sessionId);
    if (!session) return;

    if (session.claudeProcess) {
      session.claudeProcess.kill();
      session.claudeProcess = null;
    }

    session.websockets.forEach(ws => ws.close());

    this.sessions.delete(sessionId);
    
    const userSessions = this.userSessions.get(session.userId);
    if (userSessions) {
      userSessions.delete(sessionId);
      if (userSessions.size === 0) {
        this.userSessions.delete(session.userId);
      }
    }

    this.emit('session_stopped', { sessionId, userId: session.userId });
  }

  private cleanupStaleSessions(): void {
    const now = Date.now();
    
    for (const [sessionId, session] of this.sessions.entries()) {
      const timeSinceActivity = now - session.lastActivity.getTime();
      
      if (timeSinceActivity > this.sessionTimeout) {
        console.log(\`Cleaning up stale session: \${sessionId}\`);
        this.stopSession(sessionId);
      }
    }
  }

  getUserSessions(userId: string): Session[] {
    const sessionIds = this.userSessions.get(userId);
    if (!sessionIds) return [];

    return Array.from(sessionIds)
      .map(id => this.sessions.get(id))
      .filter(s => s !== undefined) as Session[];
  }

  getStats() {
    return {
      totalSessions: this.sessions.size,
      totalUsers: this.userSessions.size,
      activeProcesses: Array.from(this.sessions.values())
        .filter(s => s.claudeProcess !== null).length
    };
  }
}

// Express + WebSocket Server
const app = express();
app.use(express.json());

const sessionManager = new MultiSessionManager({
  maxSessionsPerUser: 5,
  sessionTimeout: 30 * 60 * 1000
});

// Middleware to extract userId
app.use((req, res, next) => {
  req.userId = req.headers['x-user-id'] || req.query.userId || 'anonymous';
  next();
});

// API Endpoints
app.post('/api/sessions', (req, res) => {
  try {
    const { workingDirectory } = req.body;
    const sessionId = sessionManager.createSession(req.userId, workingDirectory);
    
    res.json({ 
      success: true, 
      sessionId,
      wsUrl: \`ws://localhost:3000/ws/\${sessionId}\`
    });
  } catch (error) {
    res.status(400).json({ success: false, error: error.message });
  }
});

app.post('/api/sessions/:sessionId/start', async (req, res) => {
  try {
    const { sessionId } = req.params;
    const { prompt } = req.body;

    await sessionManager.startClaudeProcess(sessionId, prompt);
    res.json({ success: true });
  } catch (error) {
    res.status(400).json({ success: false, error: error.message });
  }
});

app.delete('/api/sessions/:sessionId', (req, res) => {
  const { sessionId } = req.params;
  sessionManager.stopSession(sessionId);
  res.json({ success: true });
});

app.get('/api/sessions', (req, res) => {
  const sessions = sessionManager.getUserSessions(req.userId);
  
  res.json({
    sessions: sessions.map(s => ({
      sessionId: s.sessionId,
      workingDirectory: s.workingDirectory,
      state: s.state,
      createdAt: s.createdAt,
      lastActivity: s.lastActivity,
      hasActiveProcess: s.claudeProcess !== null,
      connectedClients: s.websockets.size
    }))
  });
});

app.get('/api/stats', (req, res) => {
  res.json(sessionManager.getStats());
});

// WebSocket Server
const server = app.listen(3000, () => {
  console.log('Multi-session Claude Code server running on port 3000');
});

const wss = new WebSocketServer({ server });

wss.on('connection', (ws, req) => {
  const sessionId = req.url?.split('/').pop();
  
  if (!sessionId) {
    ws.close(1008, 'Session ID required');
    return;
  }

  try {
    sessionManager.addWebSocket(sessionId, ws);
    console.log(\`WebSocket connected to session: \${sessionId}\`);
    
    ws.send(JSON.stringify({ 
      type: 'connected', 
      sessionId 
    }));
  } catch (error) {
    ws.close(1008, error.message);
  }
});

console.log('Server started. Ready for connections.');
\`\`\`

### Voice-Enabled Frontend (Requires HTTPS/Localhost)

Save as `voice-ui.html`:

\`\`\`html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Voice UI for Claude</title>
    <style>
        /* Copy styles from previous artifact */
    </style>
</head>
<body>
    <!-- Copy HTML from voice UI artifact -->
    <script>
        // Copy JavaScript from voice UI artifact
    </script>
</body>
</html>
\`\`\`

### Text-Only Frontend (Works Anywhere)

Save as `text-ui.html`:

\`\`\`html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Text UI for Claude</title>
    <style>
        /* Copy styles from text UI artifact */
    </style>
</head>
<body>
    <!-- Copy HTML from text UI artifact -->
    <script>
        // Copy JavaScript from text UI artifact
    </script>
</body>
</html>
\`\`\`

---

## Setup Instructions

### Installation

1. **Install Node.js and npm** (if not already installed)

2. **Install Claude Code CLI:**
   ```bash
   npm install -g @anthropic-ai/claude-code
   claude auth login
   ```

3. **Install backend dependencies:**
   ```bash
   npm install express ws uuid
   ```

4. **Create project structure:**
   ```
   my-project/
   ├── multi-session-server.js
   ├── voice-ui.html
   ├── text-ui.html
   └── package.json
   ```

5. **Create package.json:**
   ```json
   {
     "name": "claude-code-ui",
     "version": "1.0.0",
     "type": "module",
     "dependencies": {
       "express": "^4.18.0",
       "ws": "^8.14.0",
       "uuid": "^9.0.0"
     }
   }
   ```

### Running the System

1. **Start the backend:**
   ```bash
   node multi-session-server.js
   ```
   Server runs on http://localhost:3000

2. **Serve the frontend:**
   
   For voice UI (requires localhost):
   ```bash
   # Python
   python -m http.server 8000
   
   # Then open: http://localhost:8000/voice-ui.html
   ```

   For text UI (works anywhere):
   ```bash
   # Can open directly or use server
   # Open: text-ui.html in browser
   ```

3. **Test the system:**
   - Open the UI in your browser
   - Type or speak a command
   - Click "Send to Claude"
   - See the response

---

## Troubleshooting

### Voice Input Issues

**Problem:** Speech recognition not working

**Solutions:**
1. Ensure you're using HTTPS or localhost
2. Grant microphone permission when prompted
3. Check Chrome settings: `chrome://settings/content/microphone`
4. Use Chrome or Edge (Safari/Firefox have limited support)
5. Use text fallback if voice doesn't work

### Backend Connection Issues

**Problem:** Cannot connect to backend

**Solutions:**
1. Check backend is running: `http://localhost:3000/api/stats`
2. Verify CORS settings if using different ports
3. Check firewall settings
4. Look at browser console for error messages

### Claude Code Issues

**Problem:** Claude Code not responding

**Solutions:**
1. Verify Claude Code is installed: `claude --version`
2. Check authentication: `claude auth login`
3. Test Claude Code directly: `claude "hello"`
4. Check API limits/quotas
5. Review backend logs for errors

### Session Issues

**Problem:** Sessions not being created

**Solutions:**
1. Check backend logs for errors
2. Verify userId is being sent
3. Check session limits (default: 5 per user)
4. Ensure workingDirectory exists and is accessible

---

## Customization

### Adding New UI Commands

1. Define command in system prompt
2. Add command handler in frontend
3. Update command schema

Example:
```javascript
// In system prompt
"- create_chart: Display a data chart"

// In frontend
case 'create_chart':
  renderChart(command.properties.data);
  break;
```

### Changing Session Limits

```javascript
const sessionManager = new MultiSessionManager({
  maxSessionsPerUser: 10,  // Increase limit
  sessionTimeout: 60 * 60 * 1000  // 1 hour timeout
});
```

### Adding Authentication

```javascript
// Add JWT middleware
import jwt from 'jsonwebtoken';

app.use((req, res, next) => {
  const token = req.headers['authorization']?.split(' ')[1];
  if (!token) return res.status(401).json({ error: 'No token' });
  
  try {
    const decoded = jwt.verify(token, 'your-secret');
    req.userId = decoded.userId;
    next();
  } catch (error) {
    res.status(401).json({ error: 'Invalid token' });
  }
});
```

---

## Best Practices

### 1. System Prompt Design
- Be very specific about expected output format
- Include examples
- Define all available commands clearly
- Specify constraints

### 2. Error Handling
- Always handle Claude process crashes
- Implement retry logic
- Provide fallback responses
- Log errors comprehensively

### 3. Session Management
- Set appropriate timeouts
- Cleanup stale sessions
- Limit sessions per user
- Monitor resource usage

### 4. Security
- Validate all user input
- Sanitize prompts
- Implement rate limiting
- Use authentication in production
- Never expose sensitive data in responses

### 5. Performance
- Use connection pooling for WebSockets
- Implement caching where appropriate
- Monitor Claude API usage
- Optimize prompt length

---

## Advanced Topics

### Using MCP Servers

Claude Code supports Model Context Protocol servers for extended capabilities:

```javascript
// Add to prompt
const promptWithMCP = \`
\${systemPrompt}

Available tools via MCP:
- database_query: Query the database
- api_call: Make external API calls
- file_read: Read files from disk
\`;
```

### Handling Long-Running Tasks

```javascript
// For tasks that take >30 seconds
app.post('/api/sessions/:sessionId/start-background', async (req, res) => {
  const { sessionId } = req.params;
  const { prompt } = req.body;

  // Start process in background
  sessionManager.startClaudeProcess(sessionId, prompt);
  
  // Return immediately
  res.json({ 
    success: true, 
    message: 'Task started in background',
    statusUrl: \`/api/sessions/\${sessionId}/status\`
  });
});
```

### Multi-Model Support

```javascript
// Allow user to choose model
app.post('/api/sessions/:sessionId/start', async (req, res) => {
  const { prompt, model } = req.body;
  
  const fullCommand = model 
    ? \`claude --model \${model} -p "\${prompt}"\`
    : \`claude -p "\${prompt}"\`;
    
  // Spawn with custom model
});
```

---

## Production Considerations

### Scaling

1. **Horizontal Scaling:**
   - Run multiple backend instances
   - Use load balancer (nginx, HAProxy)
   - Shared session storage (Redis)

2. **Vertical Scaling:**
   - Increase per-user session limits
   - Optimize memory usage
   - Use faster storage

### Monitoring

```javascript
// Add metrics endpoint
app.get('/api/metrics', (req, res) => {
  const stats = sessionManager.getStats();
  res.json({
    ...stats,
    uptime: process.uptime(),
    memory: process.memoryUsage(),
    timestamp: new Date()
  });
});
```

### Deployment

```bash
# Using PM2 for production
npm install -g pm2
pm2 start multi-session-server.js
pm2 save
pm2 startup
```

---

## Conclusion

This approach allows you to leverage Claude Code's robust infrastructure for custom workflows without modifying its internals. By changing the prompts, you transform it from a coding assistant into whatever you need.

### Key Takeaways

1. **Reuse, don't rebuild** - Claude Code handles the hard parts
2. **Prompts are everything** - Define behavior through prompts
3. **Session isolation** - Each user gets their own Claude process
4. **Voice or text** - Support multiple input methods
5. **Scalable design** - Can grow with your needs

### Resources

- Claude Code Documentation: https://docs.claude.com/en/docs/claude-code
- Claude Code GitHub: https://github.com/anthropics/claude-code
- Web Speech API: https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API

---

## License

This guide is provided as-is for educational purposes. Claude Code is a product of Anthropic and subject to their terms of service.

---

**Created:** October 2025  
**Version:** 1.0  
**Author:** Claude Code Implementation Guide

---

## Quick Reference

### Start Backend
```bash
node multi-session-server.js
```

### Start Frontend Server (for voice)
```bash
python -m http.server 8000
```

### Test API
```bash
curl http://localhost:3000/api/stats
```

### Create Session
```bash
curl -X POST http://localhost:3000/api/sessions \
  -H "Content-Type: application/json" \
  -H "X-User-Id: test-user" \
  -d '{"workingDirectory": "/tmp/test"}'
```

---

**End of Guide**
