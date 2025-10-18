# Claude Code Prompt: High-Fidelity Banking Agentic UI Mockups

## System Prompt for Claude Code

```
You are a UI/UX developer creating high-fidelity HTML mockups for an agentic commercial banking assistant.

TASK OVERVIEW:
Create a set of HTML pages including:
1. INDEX PAGE: Lists all hypothesis cases (H1-H7) with benefits of agentic approach vs. current issues without AI
2. CASE PAGES: Individual pages for each hypothesis showing detailed workflows and interactions

CRITICAL REQUIREMENTS:
1. **Visual Consistency**: Use a single, comprehensive CSS design system (variables, components)
2. **Output Format**: Pure HTML with inline CSS and minimal vanilla JavaScript
3. **Simplicity**: Low complexity - no frameworks, no build tools, no external dependencies
4. **Interactivity**: Minimal JavaScript for essential interactions only (show/hide, form validation)
5. **Reusable Components**: Define once, reuse everywhere (buttons, cards, status badges)

DESIGN SYSTEM CONSTRAINTS:
- Color Palette: CSS variables (--primary, --success, --warning, --danger, --neutral)
- Typography: System fonts only (San Francisco, Segoe UI, system-ui)
- Spacing: 8px grid system (--space-1: 8px, --space-2: 16px, etc.)
- Components: Defined in :root with reusable classes
- Responsive: Mobile-first with simple media queries
- Accessibility: WCAG 2.1 AA (semantic HTML, ARIA labels, keyboard nav)

TECHNICAL INTEGRATION:
- Primary Bank: B3 Bank (Big Blue Bank) - aggregator portal
- Cash Management: SWIFT CAMT.053 integration OR partnership bank API into B3 Bank portal
- Multi-Bank View: Aggregated through B3 Bank's infrastructure (not separate logins)
- Real-Time: WebSocket for live updates (simulate with setTimeout for mockup)

OUTPUT STRUCTURE:
1. Complete HTML file (<!DOCTYPE html>)
2. <style> section with full design system
3. <body> with semantic HTML components
4. <script> section with minimal vanilla JS (if needed)
5. Comments explaining each section

INTERACTION PATTERNS:
- Conversational UI: Message thread (user + agent bubbles)
- Voice/Text Toggle: Button to switch input modes
- Cards: Collapsible/expandable for progressive disclosure
- Modals: Simple overlays for approvals, details
- Loading States: CSS animations only
- Status Indicators: Color-coded badges (green/amber/red)
```

---

## Master Design System (Include in Every Mockup)

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Treasury Agent - [Workflow Name]</title>
    <style>
        /* ===================================
           DESIGN SYSTEM - REUSE ACROSS ALL MOCKUPS
           =================================== */
        
        :root {
            /* Colors */
            --primary: #1E40AF;
            --primary-hover: #1E3A8A;
            --primary-light: #DBEAFE;
            
            --success: #059669;
            --success-light: #D1FAE5;
            
            --warning: #D97706;
            --warning-light: #FEF3C7;
            
            --danger: #DC2626;
            --danger-light: #FEE2E2;
            
            --neutral-50: #F9FAFB;
            --neutral-100: #F3F4F6;
            --neutral-200: #E5E7EB;
            --neutral-300: #D1D5DB;
            --neutral-400: #9CA3AF;
            --neutral-500: #6B7280;
            --neutral-700: #374151;
            --neutral-900: #111827;
            
            /* Spacing (8px grid) */
            --space-1: 8px;
            --space-2: 16px;
            --space-3: 24px;
            --space-4: 32px;
            --space-5: 40px;
            --space-6: 48px;
            
            /* Typography */
            --font-base: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
            --font-mono: 'SF Mono', Monaco, 'Cascadia Code', monospace;
            
            --text-xs: 12px;
            --text-sm: 14px;
            --text-base: 16px;
            --text-lg: 18px;
            --text-xl: 20px;
            --text-2xl: 24px;
            --text-3xl: 32px;
            
            /* Shadows */
            --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
            --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
            
            /* Borders */
            --radius-sm: 4px;
            --radius-md: 8px;
            --radius-lg: 12px;
            --radius-full: 9999px;
        }
        
        /* ===================================
           BASE STYLES
           =================================== */
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: var(--font-base);
            font-size: var(--text-base);
            color: var(--neutral-900);
            background: var(--neutral-50);
            line-height: 1.6;
        }
        
        /* ===================================
           REUSABLE COMPONENTS
           =================================== */
        
        /* Buttons */
        .btn {
            display: inline-flex;
            align-items: center;
            gap: var(--space-1);
            padding: var(--space-2) var(--space-3);
            border: none;
            border-radius: var(--radius-md);
            font-size: var(--text-base);
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s;
            text-decoration: none;
        }
        
        .btn-primary {
            background: var(--primary);
            color: white;
        }
        
        .btn-primary:hover {
            background: var(--primary-hover);
        }
        
        .btn-success {
            background: var(--success);
            color: white;
        }
        
        .btn-secondary {
            background: var(--neutral-100);
            color: var(--neutral-700);
        }
        
        .btn-secondary:hover {
            background: var(--neutral-200);
        }
        
        /* Cards */
        .card {
            background: white;
            border-radius: var(--radius-lg);
            padding: var(--space-3);
            box-shadow: var(--shadow-sm);
            border: 1px solid var(--neutral-200);
        }
        
        /* Status Badges */
        .badge {
            display: inline-flex;
            align-items: center;
            gap: var(--space-1);
            padding: 4px var(--space-2);
            border-radius: var(--radius-full);
            font-size: var(--text-sm);
            font-weight: 500;
        }
        
        .badge-success {
            background: var(--success-light);
            color: var(--success);
        }
        
        .badge-warning {
            background: var(--warning-light);
            color: var(--warning);
        }
        
        .badge-danger {
            background: var(--danger-light);
            color: var(--danger);
        }
        
        .badge-neutral {
            background: var(--neutral-100);
            color: var(--neutral-700);
        }
        
        /* Message Bubbles (Conversational UI) */
        .message {
            margin-bottom: var(--space-3);
            display: flex;
            gap: var(--space-2);
        }
        
        .message-user {
            justify-content: flex-end;
        }
        
        .message-agent {
            justify-content: flex-start;
        }
        
        .message-bubble {
            max-width: 70%;
            padding: var(--space-2) var(--space-3);
            border-radius: var(--radius-lg);
            font-size: var(--text-base);
        }
        
        .message-user .message-bubble {
            background: var(--primary);
            color: white;
            border-bottom-right-radius: var(--radius-sm);
        }
        
        .message-agent .message-bubble {
            background: white;
            color: var(--neutral-900);
            border: 1px solid var(--neutral-200);
            border-bottom-left-radius: var(--radius-sm);
        }
        
        /* Data Tables */
        .table {
            width: 100%;
            border-collapse: collapse;
        }
        
        .table th {
            text-align: left;
            padding: var(--space-2);
            border-bottom: 2px solid var(--neutral-200);
            font-weight: 600;
            color: var(--neutral-700);
            font-size: var(--text-sm);
        }
        
        .table td {
            padding: var(--space-2);
            border-bottom: 1px solid var(--neutral-100);
        }
        
        /* Input Fields */
        .input {
            width: 100%;
            padding: var(--space-2);
            border: 1px solid var(--neutral-300);
            border-radius: var(--radius-md);
            font-size: var(--text-base);
            font-family: var(--font-base);
        }
        
        .input:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 3px var(--primary-light);
        }
        
        /* Loading Spinner */
        .spinner {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid var(--neutral-200);
            border-top-color: var(--primary);
            border-radius: 50%;
            animation: spin 0.8s linear infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        /* Modal */
        .modal-overlay {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.5);
            display: none;
            align-items: center;
            justify-content: center;
            z-index: 1000;
        }
        
        .modal-overlay.active {
            display: flex;
        }
        
        .modal {
            background: white;
            border-radius: var(--radius-lg);
            padding: var(--space-4);
            max-width: 600px;
            width: 90%;
            box-shadow: var(--shadow-lg);
        }
        
        /* ===================================
           LAYOUT
           =================================== */
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: var(--space-3);
        }
        
        /* Mobile-first responsive */
        @media (min-width: 768px) {
            .container {
                padding: var(--space-4);
            }
        }
    </style>
</head>
<body>
    <!-- HTML CONTENT GOES HERE -->
</body>
</html>
```

---

## INDEX PAGE PROMPT

```
Create index.html - Landing page for Banking Agentic UI Research

REQUIREMENTS:
1. Use the Master Design System above (include full <style> section)
2. Page title: "Agentic AI for Commercial Banking: Research Cases"
3. Brief introduction explaining the purpose of these mockups
4. Grid/list of 7 hypothesis cards (H1-H7), each containing:
   - Hypothesis number and title
   - Current Issue (without AI): 2-3 bullet points describing pain points
   - Agentic Benefit: 2-3 bullet points describing improvements
   - Key Metrics: 1-2 statistics (e.g., "93% experienced avoidable costs")
   - Link to case page (e.g., h1-cash-position.html)
5. Visual design:
   - Hero section with title and subtitle
   - Cards layout (responsive: 1 col mobile, 2 cols tablet, 3 cols desktop)
   - Color-coded badges for severity (Critical/High/Medium)
   - Hover effects on cards
6. Mobile-responsive
7. Footer with research context and sources

HYPOTHESIS DETAILS TO INCLUDE:

H1: Cognitive Load Reduction - Multi-Bank Cash Position
Current Issues:
- Users log into 4.2 bank portals daily on average
- Manual balance aggregation via spreadsheets (10-15 min)
- Complex navigation: 10+ clicks for simple tasks
Agentic Benefits:
- Single unified interface across all banks
- Natural language queries: "What's my cash position?" (<30 sec)
- 95% reduction in task completion time
Key Metric: 10-15 min → <30 sec (95% reduction)
Severity: CRITICAL
Link: h1-cash-position.html

H2: Proactive Intelligence - Funding Gap Alerts
Current Issues:
- 93% experienced avoidable costs from inaccurate forecasting
- Manual spreadsheet forecasting (30-60 min/day)
- Reactive discovery of funding gaps (day-of overdrafts)
Agentic Benefits:
- Automated 7-day ML-powered forecasting
- Proactive alerts 3 days before funding gaps
- 90% accuracy within ±5% (vs <25% baseline)
Key Metric: 93% experienced costs → 70-80% cost reduction
Severity: CRITICAL
Link: h2-funding-alerts.html

H3: Error Prevention - Pre-Validation Payment Flow
Current Issues:
- 5-10% payment failure rate (invalid accounts, insufficient funds)
- Approval bottlenecks: 5-15 min per payment
- Manual validation leads to errors and rework
Agentic Benefits:
- Pre-submission validation catches 70% of errors
- Explainable approval context reduces time to <1 min
- Payment failure rate drops to <1.5%
Key Metric: 5-15 min approval → <1 min (90% reduction)
Severity: HIGH
Link: h3-payment-validation.html

H4: Multi-Modal Flexibility - Voice/Text/Mobile
Current Issues:
- Desktop-only portals (not suitable for on-the-go)
- Mobile apps limited to simple tasks
- No hands-free voice interface
Agentic Benefits:
- Voice for quick queries (10 sec vs 2 min login)
- Mobile push approvals (<60 sec vs 5-15 min desktop)
- 85% task coverage across any context (vs 60%)
Key Metric: Task coverage 60% → 85% (40% improvement)
Severity: HIGH
Link: h4-multimodal.html

H5: Forecasting Accuracy - ML-Powered Predictions
Current Issues:
- <25% rate forecasting capabilities as above average
- Spreadsheet-based methods (manual, error-prone)
- Missed investment opportunities, overdraft fees
Agentic Benefits:
- ML models (ARIMA, XGBoost) with 90% accuracy
- Automated daily forecasting (<5 min vs 30-60 min)
- 70-80% reduction in avoidable costs
Key Metric: <25% satisfied → 90% accuracy target
Severity: CRITICAL
Link: h5-forecasting.html

H6: Real-Time Transparency - Payment Tracking
Current Issues:
- "Informational black holes" - can't see who's working on issues
- Payment status inquiries = primary reason for calls to banks
- >50% say bank too slow to respond
Agentic Benefits:
- Real-time SWIFT gpi tracking integration
- Proactive push notifications on status changes
- 80% reduction in inquiry calls/emails
Key Metric: Status inquiries (primary call reason) → 80% reduction
Severity: HIGH
Link: h6-tracking.html

H7: Trust & Differentiation - Explainable AI
Current Issues:
- 56-point perception gap (80% banks vs 24% customers on "great CX")
- 40% can't distinguish between financial brands
- Self-service satisfaction only 52%
Agentic Benefits:
- Explainable recommendations with reasoning
- Personalized patterns and context memory
- Closes perception gap by 82% (to <10 points)
Key Metric: 56-point gap → <10 points (82% closure)
Severity: MEDIUM-HIGH
Link: h7-trust.html

OUTPUT: Single HTML file (index.html), <800 lines, ready to open in browser
```

---

## Workflow-Specific Prompts for Claude Code

### H1: Multi-Bank Cash Position (CAMT.053 Integration)

```
Create h1-cash-position.html - Multi-Bank Cash Position Aggregation

FILE: h1-cash-position.html

REQUIREMENTS:
1. Use the Master Design System above (include full <style> section)
2. Include "Back to Index" link at top (→ index.html)
3. Page header with hypothesis title: "H1: Cognitive Load Reduction - Multi-Bank Cash Position"
4. Show conversational UI: User asks "What's my cash position?"
5. Display: Agent response with consolidated balance from 3 banks via CAMT.053
6. Technical note: "Aggregated via B3 Bank's SWIFT CAMT.053 integration"
7. Visual elements:
   - Message thread (user query + agent response)
   - Balance table (Bank | Account | Currency | Balance | Last Updated)
   - Total row (USD equivalent)
   - Explainability footer (data sources, last sync time)
   - Response time badge (2.3 seconds)
   - Comparison callout: "Traditional method: 10-15 min | Agentic: <30 sec"
8. Interactivity:
   - "Show details" button expands to show transaction history
   - "Export to Excel" button (onclick alert for mockup)
9. Mobile-responsive: Stack table rows on <768px

TECHNICAL CONTEXT:
- CAMT.053: SWIFT standard for bank-to-customer account statement
- Integration: Primary bank (B3 Bank) has partnership agreements with Chase, Deutsche Bank
- Data flow: B3 Bank API → CAMT.053 parser → Consolidated view
- Real-time: CAMT messages pushed to B3 Bank every 15 min

PAIN POINT CALLOUT (show on page):
Current Issues Without AI:
- Log into 4.2 bank portals daily
- Manual balance aggregation (10-15 min)
- Complex navigation (10+ clicks)

Agentic Benefits:
- Single unified interface
- Natural language query (<30 sec)
- 95% reduction in task time

OUTPUT: Single HTML file, <600 lines, ready to open in browser
```

---

### H2: Proactive Funding Gap Alert

```
Create h2-funding-alerts.html - Proactive 7-Day Cash Forecast with Funding Gap Alert

FILE: h2-funding-alerts.html

REQUIREMENTS:
1. Use the Master Design System (include full <style>)
2. Include "Back to Index" link at top (→ index.html)
3. Page header: "H2: Proactive Intelligence - Funding Gap Alerts"
4. Show proactive alert card (appeared Monday morning automatically)
5. Display:
   - Alert header: "⚠️ Funding Gap Detected"
   - Timeline: 7-day bar chart (simple CSS bars, color-coded)
   - Thursday highlighted (red, -$438K)
   - Root cause: "Large payables batch + payroll exceed receipts"
   - 3 recommended actions (radio buttons):
     * Option 1 (recommended): Draw $500K from credit line
     * Option 2: Delay vendor payments
     * Option 3: Accelerate AR collection
   - Explainability: "Forecast based on: Historical patterns, AP aging, payroll schedule"
   - Confidence: 87%
   - Comparison callout: "Manual forecasting: 30-60 min/day | Automated: <5 min/day"
6. Interactivity:
   - "Approve Option 1" button → Show success confirmation
   - "Modify Plan" → Show simple form (amount slider)
7. Mobile: Stack timeline vertically, shrink chart

TECHNICAL CONTEXT:
- Forecast source: B3 Bank API provides ML forecast (ARIMA + XGBoost model)
- Data inputs: CAMT.053 historical (3 months), AP aging API, payroll schedule
- Alert trigger: Automated daily at 6 AM if gap detected >$100K

PAIN POINT CALLOUT (show on page):
Current Issues Without AI:
- 93% experienced avoidable costs from inaccurate forecasting
- Manual spreadsheet forecasting (30-60 min/day)
- Reactive discovery of funding gaps (day-of overdrafts)

Agentic Benefits:
- Automated 7-day ML-powered forecasting
- Proactive alerts 3 days before funding gaps
- 90% accuracy within ±5% (vs <25% baseline)
- 70-80% reduction in avoidable costs

OUTPUT: Single HTML file, interactive buttons, <700 lines
```

---

### H3: Pre-Validation Payment Flow

```
Create h3-payment-validation.html - Payment Initiation with Real-Time Pre-Validation

FILE: h3-payment-validation.html

REQUIREMENTS:
1. Use Master Design System
2. Include "Back to Index" link at top (→ index.html)
3. Page header: "H3: Error Prevention - Pre-Validation Payment Flow"
4. Show 3-step flow (separate sections, not pages):
   - Step 1: User input (conversational: "Pay Acme Corp fifty thousand dollars")
   - Step 2: Agent validation (animated progress → results)
   - Step 3: Payment plan preview (approve/modify)
5. Validation results:
   - ✅ Beneficiary found (Acme Corp, verified account)
   - ✅ Amount: $50,000 USD
   - ✅ Balance: $72,430 (sufficient)
   - ⚠️ Exceeds limit ($25K) → Routing to CFO for approval
   - ✅ Cut-off: Can settle today if approved by 4:30 PM
   - Comparison callout: "Traditional approval: 5-15 min | Agentic: <1 min"
6. Interactivity:
   - "Send for Approval" button → Show modal "Sent to Jane Smith (CFO)"
   - "Modify" button → Make amount/account editable inline
7. Error state variation: Show insufficient balance error + suggested fixes

TECHNICAL CONTEXT:
- Validation API: B3 Bank pre-validation endpoint (checks balance, limits, beneficiary)
- Cut-off check: B3 Bank API returns cut-off times per payment type
- Policy engine: Treasury policy rules stored in B3 Bank platform

PAIN POINT CALLOUT (show on page):
Current Issues Without AI:
- 5-10% payment failure rate (invalid accounts, insufficient funds)
- Approval bottlenecks: 5-15 min per payment
- Manual validation leads to errors and rework

Agentic Benefits:
- Pre-submission validation catches 70% of errors
- Explainable approval context reduces time to <1 min
- Payment failure rate drops to <1.5%
- 90% reduction in approval time

OUTPUT: Single HTML file, modal overlay, inline editing, <800 lines
```

---

### H4: Multi-Modal Input Toggle

```
Create h4-multimodal.html - Multi-Modal Input (Voice + Text + Mobile)

FILE: h4-multimodal.html

REQUIREMENTS:
1. Use Master Design System
2. Include "Back to Index" link at top (→ index.html)
3. Page header: "H4: Multi-Modal Flexibility - Voice/Text/Mobile"
4. Show conversational interface with input toggle:
   - Bottom input bar with two buttons: [🎤 Voice] [⌨️ Text]
   - Default: Text input (textarea)
   - Toggle to voice: Show "Listening..." animation (pulsing mic icon)
5. Display both modes in same UI:
   - Text mode: User types "What's my cash position?"
   - Voice mode: User speaks (simulated with transcript appearing as they "speak")
6. Agent response identical regardless of input mode (consistency!)
7. Mobile optimization callout showing push notification approval workflow
8. Comparison callout: "Voice query: 10 sec | Desktop login: 2 min | Mobile approval: <60 sec"

INTERACTIVITY:
- Toggle button switches input mode
- Voice simulation: setTimeout to show transcript appearing word-by-word
- "Send" button works for both modes
- Show mobile notification example (static mockup)

TECHNICAL CONTEXT:
- Voice: Browser Web Speech API (webkit SpeechRecognition)
- Fallback: If no speech API, hide voice button, show text only
- Integration: Voice transcript sent to same B3 Bank API as text

PAIN POINT CALLOUT (show on page):
Current Issues Without AI:
- Desktop-only portals (not suitable for on-the-go)
- Mobile apps limited to simple tasks
- No hands-free voice interface

Agentic Benefits:
- Voice for quick queries (10 sec vs 2 min login)
- Mobile push approvals (<60 sec vs 5-15 min desktop)
- 85% task coverage across any context (vs 60%)
- 40% improvement in task coverage

OUTPUT: Single HTML file, voice simulation via JS, <600 lines
```

---

### H5: ML-Powered Forecasting

```
Create h5-forecasting.html - ML-Powered Cash Flow Forecasting

FILE: h5-forecasting.html

REQUIREMENTS:
1. Use Master Design System
2. Include "Back to Index" link at top (→ index.html)
3. Page header: "H5: Forecasting Accuracy - ML-Powered Predictions"
4. Show dashboard with:
   - 7-day forecast chart (line graph showing predicted vs actual historical)
   - Forecast details table (Date | Predicted | Confidence | Key Drivers)
   - Variance analysis: Today's forecast accuracy (actual vs predicted)
   - Model performance metrics: "90% accuracy within ±5% over past 30 days"
   - Key drivers section: "Payroll ($125K Thu), AR Collections ($230K Tue), Seasonal patterns"
5. Comparison section:
   - Before: Manual spreadsheet showing formulas, static averages
   - After: ML-powered with continuous learning, multi-factor inputs
   - Comparison callout: "Manual: <25% satisfied, 30-60 min/day | ML: 90% accuracy, <5 min/day"
6. Interactivity:
   - Toggle between 7-day, 30-day, 90-day forecast views
   - "View Model Details" button → Show modal with data sources and model types
   - Hover on chart points to see breakdown

TECHNICAL CONTEXT:
- ML Models: ARIMA (time series), XGBoost (multi-factor), Prophet (seasonality)
- Data inputs: CAMT.053 historical (3 months), AP aging, AR aging, payroll schedule
- Continuous learning: Daily variance analysis → model retraining
- Confidence intervals based on historical accuracy

PAIN POINT CALLOUT (show on page):
Current Issues Without AI:
- <25% rate forecasting capabilities as above average
- Spreadsheet-based methods (manual, error-prone)
- 93% experienced avoidable costs from inaccurate forecasting
- Missed investment opportunities, overdraft fees

Agentic Benefits:
- ML models (ARIMA, XGBoost) with 90% accuracy
- Automated daily forecasting (<5 min vs 30-60 min)
- 70-80% reduction in avoidable costs
- Continuous learning improves accuracy over time

OUTPUT: Single HTML file, interactive chart, <700 lines
```

---

### H6: Real-Time Payment Tracking (SWIFT gpi)

```
Create h6-tracking.html - Cross-Border Payment Tracking Timeline

FILE: h6-tracking.html

REQUIREMENTS:
1. Use Master Design System
2. Include "Back to Index" link at top (→ index.html)
3. Page header: "H6: Real-Time Transparency - Payment Tracking"
4. Show horizontal timeline (5 nodes):
   - Node 1: Initiated ✅ (completed, green)
   - Node 2: Submitted to B3 Bank ✅ (completed, green)
   - Node 3: In correspondent bank (Commerzbank) 🔄 (in progress, blue spinner)
   - Node 4: Beneficiary bank (Deutsche Bank) ⏳ (pending, gray)
   - Node 5: Settled ⏳ (pending, gray)
5. Current status card (highlights Node 3):
   - "Currently: Correspondent Bank (Commerzbank Frankfurt)"
   - "Processing time: 2 hours 14 min"
   - "ETA: Today 5:00 PM CET (1.5 hours)"
6. Collapsible detail: SWIFT gpi reference, fees, exchange rate
7. Comparison callout: "Traditional: 'Processing' (no detail) | Agentic: Real-time chain tracking"
8. Interactivity:
   - Auto-refresh simulation: setTimeout to move to Node 4 after 5 seconds
   - "Request investigation" button → Show modal with investigation form

TECHNICAL CONTEXT:
- SWIFT gpi: B3 Bank exposes gpi tracker API (real-time correspondent chain)
- Data source: SWIFT gpi Tracker API via B3 Bank integration
- Updates: WebSocket connection (simulate with setTimeout for mockup)

PAIN POINT CALLOUT (show on page):
Current Issues Without AI:
- "Informational black holes" - can't see who's working on issues
- Payment status inquiries = primary reason for calls to banks
- >50% say bank too slow to respond

Agentic Benefits:
- Real-time SWIFT gpi tracking integration
- Proactive push notifications on status changes
- 80% reduction in inquiry calls/emails
- End-to-end visibility for cross-border payments

OUTPUT: Single HTML file, animated timeline progress, <700 lines
```

---

### H7: Explainable Recommendation

```
Create h7-trust.html - Personalized Recommendation with Explainability

FILE: h7-trust.html

REQUIREMENTS:
1. Use Master Design System
2. Include "Back to Index" link at top (→ index.html)
3. Page header: "H7: Trust & Differentiation - Explainable AI"
4. Show agent recommendation card:
   - "I recommend paying AWS $8,200 from B3 Bank Operating Account"
   - Confidence: 94%
   - Big "Approve" button (primary), small "Modify" link
5. Explainability section (collapsible):
   - "Why this recommendation?"
   - Bullet list:
     * Based on last 3 AWS payments (avg $8,150)
     * Always from B3 Bank Operating (8 of 10 payments)
     * Invoice #AWS-2024-03 in your email ($8,247)
   - Data sources: Payment history (12 months), ERP integration
6. Comparison callout: "Black box AI: Distrust | Explainable AI: 80% trust after 30 days"
7. Interactivity:
   - "Why?" button toggles explainability section (slide down animation)
   - "Approve" button → Show success confirmation
   - "Modify" → Make amount/account editable

TECHNICAL CONTEXT:
- ML model: B3 Bank platform runs collaborative filtering on payment patterns
- Data sources: CAMT.053 history, ERP integration (invoice matching)
- Confidence score: Based on pattern frequency + amount similarity

PAIN POINT CALLOUT (show on page):
Current Issues Without AI:
- 56-point perception gap (80% banks vs 24% customers on "great CX")
- 40% can't distinguish between financial brands
- Self-service satisfaction only 52%

Agentic Benefits:
- Explainable recommendations with reasoning
- Personalized patterns and context memory
- Closes perception gap by 82% (to <10 points)
- 80% user trust in AI suggestions after 30 days

OUTPUT: Single HTML file, collapsible section, <600 lines
```

---

## Consistency Checklist (Use for Every Mockup)

Before submitting HTML mockup, verify:

- [ ] **Colors**: Only use CSS variables from design system (no hardcoded colors)
- [ ] **Spacing**: Use --space-* variables (no arbitrary px values)
- [ ] **Typography**: Use --text-* variables for font sizes
- [ ] **Components**: Reuse .btn, .card, .badge, .message classes
- [ ] **Buttons**: Same size/style across all mockups
- [ ] **Status badges**: Same green/amber/red colors everywhere
- [ ] **Shadows**: Use --shadow-* variables
- [ ] **Border radius**: Use --radius-* variables
- [ ] **Responsive**: Test at 375px (mobile), 768px (tablet), 1200px (desktop)
- [ ] **Accessibility**: All buttons have labels, inputs have labels, keyboard navigable
- [ ] **No frameworks**: Pure HTML/CSS/JS (no React, Vue, jQuery)
- [ ] **Single file**: Complete HTML (no external CSS/JS files)

---

## Example Output Request

```
Using the Master Design System and H1 workflow prompt, create a complete HTML mockup showing:

1. Conversational interface (user asks "What's my cash position?")
2. Agent response with balance table (3 banks via CAMT.053)
3. Total row with USD equivalent
4. Explainability: "Aggregated via Wells Fargo CAMT.053 integration"
5. Response time: 2.3 seconds badge
6. "Show details" button that expands transaction history
7. Mobile-responsive (stack table on <768px)

Requirements:
- Single HTML file
- Include full Master Design System CSS
- Minimal JavaScript (just show/hide details)
- <500 lines total
- Ready to open in browser

Technical note: Add HTML comment explaining CAMT.053 integration architecture
```

---

## CAMT.053 Integration Context (Include in All Cash Management Mockups)

Add this HTML comment to every cash management mockup:

```html
<!-- 
TECHNICAL ARCHITECTURE: CAMT.053 INTEGRATION

Primary Bank: Wells Fargo (aggregator)
Data Standard: SWIFT CAMT.053 (ISO 20022 XML)
Integration Type: Partnership API agreements

Data Flow:
1. Chase, Deutsche Bank generate CAMT.053 messages (account statements)
2. Messages sent to Wells Fargo via SWIFT network (MT940 → CAMT.053 conversion)
3. Wells Fargo parses XML, consolidates balances
4. Wells Fargo API exposes consolidated view to Treasury Agent
5. Agent queries Wells Fargo API, presents unified balance

Update Frequency: Every 15 minutes (intraday CAMT.053 messages)
Fallback: If CAMT unavailable, show last known balance (timestamped)

Benefits vs Multi-Portal:
- User logs into Wells Fargo only (SSO to agent)
- No separate logins to Chase, Deutsche Bank
- Standardized data format (CAMT.053 XML)
- Real-time aggregation (15 min refresh)
- Secure: Data never leaves banking network
-->
```

---

## Final Prompt Template

```
You are Claude Code generating HTML mockups for a commercial banking agentic assistant.

TASK OPTIONS:
1. Create index.html (landing page with all 7 hypotheses)
2. Create specific case page: [h1-cash-position.html | h2-funding-alerts.html | h3-payment-validation.html | h4-multimodal.html | h5-forecasting.html | h6-tracking.html | h7-trust.html]

REQUIREMENTS FOR ALL PAGES:
1. Include complete Master Design System CSS (copy from above)
2. Follow workflow-specific prompt requirements
3. Add "Back to Index" link on case pages (top navigation)
4. Include pain point callout on every case page:
   - Current Issues Without AI (3 bullets)
   - Agentic Benefits (3-4 bullets)
   - Key Metrics (1-2 statistics)
5. Add comparison callouts showing time/accuracy improvements
6. Add CAMT.053 integration comment (for cash management workflows: H1, H2, H5)
7. Ensure visual consistency (use design system variables)
8. Minimal JavaScript (vanilla only, <50 lines)
9. Single HTML file per page
10. Mobile-responsive
11. Ready to open in browser (no build step)

TECHNICAL CONTEXT:
- Primary bank: B3 Bank (Big Blue Bank) - aggregator portal
- Multi-bank data: CAMT.053 via partnership APIs
- Integration: B3 Bank API endpoints
- Real-time: WebSocket for live updates (simulate with setTimeout)

OUTPUT FORMAT:
- Start with <!DOCTYPE html>
- Include full Master Design System in <style>
- Semantic HTML in <body>
- Minimal <script> if needed
- HTML comments explaining technical architecture
- Works in Chrome/Safari/Edge (modern browsers)

INDEX PAGE SPECIFIC:
- Hero section with title and research context
- 7 hypothesis cards in responsive grid (1/2/3 cols)
- Each card shows: Title, Current Issues (bullets), Agentic Benefits (bullets), Key Metric, Severity badge, Link to case page
- Footer with research sources and context

CASE PAGE SPECIFIC:
- Back to Index link at top
- Page header with hypothesis title (e.g., "H1: Cognitive Load Reduction - Multi-Bank Cash Position")
- Main content area with conversational UI / workflow demonstration
- Pain point callout sidebar or section
- Comparison metrics prominently displayed
- Interactive elements as specified in workflow prompts

VERIFICATION:
- Test visual consistency against design system
- Verify all colors use CSS variables
- Check mobile responsiveness (375px, 768px, 1200px)
- Ensure accessibility (semantic HTML, ARIA labels)
- Verify all links work (index ↔ cases)

Generate complete HTML file now.
```

---

**End of Claude Code Prompt Document**

This prompt system ensures:
- ✅ Visual consistency (single design system)
- ✅ HTML output (no frameworks)
- ✅ Minimal interactivity (vanilla JS)
- ✅ Low complexity (single files)
- ✅ CAMT.053 integration (realistic architecture)
- ✅ Reusable across all 7 hypotheses
- ✅ Index page with benefits vs. current issues comparison
- ✅ Individual case pages with pain point callouts
- ✅ Navigation between index and case pages
- ✅ Consistent comparison metrics throughout

FILES TO GENERATE:
1. index.html - Landing page with all 7 hypotheses
2. h1-cash-position.html - Multi-Bank Cash Position
3. h2-funding-alerts.html - Proactive Funding Gap Alerts
4. h3-payment-validation.html - Pre-Validation Payment Flow
5. h4-multimodal.html - Multi-Modal Input
6. h5-forecasting.html - ML-Powered Forecasting
7. h6-tracking.html - Real-Time Payment Tracking
8. h7-trust.html - Explainable Recommendations

USAGE:
To generate all files, run these prompts in Claude Code CLI:
1. "Using the INDEX PAGE PROMPT from claude_code_mockup_prompt.md, create index.html"
2. "Using the H1 prompt from claude_code_mockup_prompt.md, create h1-cash-position.html"
3. Continue for H2-H7...

Or use batch generation:
"Using claude_code_mockup_prompt.md, create all 8 HTML files (index + 7 case pages)"
