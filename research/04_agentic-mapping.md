# Agentic Interaction Mapping: Commercial Banking Workflows

**Research Context:** Translation of 77 documented commercial banking workflows into specific agentic interaction patterns, demonstrating how intent-driven AI agents can improve user experience over traditional portal-based interfaces.

**Data Sources:** Workflow taxonomy (03_workflow-taxonomy.md), user needs (02_user-needs-summary.md), 32 verified research sources

---

## EXECUTIVE SUMMARY

This document maps each of the 77 commercial banking workflows to **agentic interaction patterns**, showing how users would accomplish tasks through natural language conversation with an AI agent rather than navigating traditional bank portals.

**Core Agentic Patterns Identified:**

1. **Query Pattern** (18 workflows) - User asks question; agent retrieves and presents data
2. **Execution Pattern** (28 workflows) - User states intent; agent validates, plans, confirms, executes
3. **Monitoring Pattern** (12 workflows) - Agent watches continuously; alerts user proactively
4. **Advisory Pattern** (11 workflows) - Agent analyzes situation; recommends action with rationale
5. **Approval Pattern** (8 workflows) - Agent routes with context; user approves/rejects

**Universal Interaction Flow:**

```
Intent → Validation → Planning → Confirmation → Execution → Receipt → Learning
```

**Critical Design Principles:**

- **Maker-Checker Preserved:** Dual control and approval workflows always enforced
- **Explainability Required:** Every recommendation includes rationale and policy references
- **Context Continuity:** Agent maintains conversation history across sessions and channels
- **Progressive Disclosure:** Agent provides summary first, detail on request
- **Proactive Intelligence:** Agent surfaces insights without user asking

---

## SECTION I: AGENTIC INTERACTION FRAMEWORK

### Core Interaction Flow

Every agentic workflow follows this pattern:

**1. Intent Capture**
- User expresses goal in natural language (text or voice)
- Agent parses intent, identifies workflow type, extracts parameters
- Example: "Pay Acme Corp $50K for March invoices" → Payment initiation workflow

**2. Validation**
- Agent validates feasibility: account balance, limits, approvals required, cut-off times
- Identifies missing information or blockers
- Example: "Your USD operating account has $75K available. This payment requires CFO approval (your limit: $25K). Cut-off is 2pm ET (4 hours)."

**3. Planning (Dry-Run)**
- Agent generates execution plan with all steps visible
- Shows fees, timing, routing, approval chain
- Example: "Plan: Debit USD Operating (...1234) → Wire via Fedwire → Acme Corp (...5678) → Value date: today → Fee: $25 → Approver: Jane Smith (CFO)"

**4. Confirmation / Modification**
- User reviews plan; can modify or approve as-is
- Agent learns from modifications for future suggestions
- Example: User: "Change value date to tomorrow" → Agent updates plan, recalculates

**5. Execution**
- Agent executes approved plan: submits payment, routes approval, monitors status
- Handles errors gracefully; notifies user of issues
- Example: "Payment submitted for approval. Reference: WIRE-2024-03-15-001. Notified Jane Smith."

**6. Receipt / Confirmation**
- Agent provides completion summary with reference numbers, confirmations
- Offers follow-on actions
- Example: "✓ Payment approved and released. IMAD: 20240315XXXXXX. ETA: 4pm today. [Export to ERP] [Track status]"

**7. Learning Loop**
- Agent stores preference: user's typical payment patterns, approval chain, value date preferences
- Improves future suggestions
- Example: Agent learns user typically pays Acme Corp monthly around $50K; next month proactively suggests: "Pay Acme Corp March invoice? [Yes, $52K pending]"

---

### Interaction Modalities

**Primary Modality: Conversational (Text)**
- Typed natural language via web/mobile interface
- Most workflows start here
- Advantages: Precise, reviewable, async-friendly

**Secondary Modality: Voice**
- For simple queries and approvals
- Hands-free, fast for status checks
- Example: "What's my total cash position?" → Agent responds with summary

**Tertiary Modality: Spatial/Visual (Apple Vision Pro concept)**
- 3D workspace showing cash flows, approval queues, forecasts
- Gestural approvals (tap to approve payment in AR)
- Spatial arrangement of accounts/entities around user

**Mobile-Optimized:**
- Push notifications for approvals, alerts
- Biometric approvals (FaceID/TouchID)
- Context-aware: location, time, recent activity

---

### Safety & Control Mechanisms

**Dual Control Enforcement:**
- Agent NEVER bypasses maker-checker requirements
- Approval workflows explicitly routed; agent presents context but human approves
- Audit trail maintained: who initiated, who approved, when, via what channel

**Explainability:**
- Every suggestion tagged with rationale: "Based on: [3 similar payments to Acme in past 90 days, avg $48K]"
- User can query: "Why do you suggest Jane as approver?" → Agent: "Jane approved your last 5 payments >$25K; per policy, CFO approval required for >$25K"

**Limit Enforcement:**
- Agent aware of user's transaction limits, account entitlements
- Will not suggest actions outside user's authority
- Gracefully escalates: "This requires CFO approval; I've added Jane to approval chain."

**Graceful Degradation:**
- If agent uncertain, defaults to asking user rather than guessing
- "I found two Acme Corp beneficiaries; which one? [Acme Corp - Chicago / Acme Corp - Toronto]"

---

## SECTION II: PATTERN-BY-PATTERN MAPPING

### PATTERN 1: Query Pattern (18 workflows)

**Definition:** User asks question; agent retrieves data from one or more sources and presents answer.

**Characteristics:**
- Read-only (no state change)
- Near-instant response expected
- Often triggers follow-on questions or actions

**Example Workflows:**
- Multi-bank balance aggregation (2.1.1)
- Payment status inquiry (1.2.1)
- Transaction search (2.3.1)
- Intraday position monitoring (2.1.2)

---

#### Query Pattern Example 1: Multi-Bank Balance Aggregation (2.1.1)

**Traditional Flow (current state):**
1. Log into Bank A portal → navigate to accounts → view balances → copy to spreadsheet
2. Log out; log into Bank B portal → repeat
3. Log into Bank C portal → repeat
4. Sum balances manually; apply FX rates for consolidation
5. Total time: 10-15 minutes, multiple logins, manual calculation

**Agentic Flow:**

**User:** "What's my total cash position?"

**Agent:**
```
Your total cash position as of 9:47am ET:

USD: $2,450,000
  • Wells Fargo Operating (...1234): $1,200,000
  • Chase Payroll (...5678): $800,000
  • BofA Investment (...9012): $450,000

EUR: €1,800,000 (USD equiv: $1,944,000 @ 1.08)
  • Deutsche Bank Operating (...3456): €1,800,000

GBP: £500,000 (USD equiv: $632,500 @ 1.265)
  • Barclays Operating (...7890): £500,000

Total (USD equivalent): $5,026,500

[View by entity] [View intraday changes] [Export to Excel]
```

**User:** "Show me intraday changes"

**Agent:**
```
Since opening (9am ET):
  ⬇ Wells Fargo: -$50,000 (payroll ACH released)
  ⬆ Chase: +$120,000 (customer wire received)
  ⬆ BofA: +$15,000 (interest credit)
  ↔ Deutsche Bank: no change
  ↔ Barclays: no change

Net change: +$85,000

Expected today:
  ⬇ Estimated: $250,000 (vendor payments settling)
  ⬆ Estimated: $180,000 (receivables via lockbox)

Projected EOD position: $5,026,500 - $250K + $180K = $4,956,500
```

**Time to complete:** <5 seconds, zero logins, automatic consolidation

**Agent Capabilities Required:**
- Real-time API access to all bank accounts (via aggregators or direct APIs)
- FX rate feeds (real-time)
- User's account ownership mapping (which accounts belong to which entities)
- Expected transaction forecasts (from historical patterns + scheduled payments)

**Learning Opportunities:**
- User asks for balances every morning around 9am → Agent proactively sends summary at 9am daily
- User always asks "by entity" follow-up → Agent includes entity view in initial response

---

#### Query Pattern Example 2: Payment Status Inquiry (1.2.1)

**Traditional Flow:**
1. Log into bank portal
2. Navigate to payment activity / history
3. Search by reference number or beneficiary name
4. View generic status: "Processing"
5. If issue, call bank (wait on hold, explain to rep, wait for research)
6. Total time: 5-30 minutes depending on complexity

**Agentic Flow:**

**User:** "Where's my payment to Acme Corp?"

**Agent:**
```
Found 1 recent payment to Acme Corp:

Wire Transfer - $50,000
Reference: WIRE-2024-03-15-001
Status: ✓ Settled
Timeline:
  • Initiated: 3/15 10:23am by you
  • Approved: 3/15 11:47am by Jane Smith (CFO)
  • Released: 3/15 12:05pm (within cut-off)
  • Debited: 3/15 2:34pm (Wells Fargo USD ...1234)
  • Settled: 3/15 3:18pm (Acme Corp account credited)

Beneficiary confirmed receipt via email 3/15 4:02pm.

[View receipt] [Export confirmation] [Create template for future Acme payments]
```

**User:** "What about the EUR payment to Frankfurt?"

**Agent:**
```
EUR Payment to Müller GmbH:

SWIFT Transfer - €85,000
Reference: INTL-2024-03-14-003
Status: ⚠️ In Transit (investigating)
Timeline:
  • Initiated: 3/14 2:15pm by you
  • Approved: 3/14 3:30pm by Jane Smith
  • Released: 3/14 4:10pm (within cut-off)
  • Debited: 3/15 9:00am (Deutsche Bank EUR ...3456)
  • SWIFT message sent: 3/15 9:15am
  • **Current location: Correspondent bank (Commerzbank) - processing**
  • ETA: Today by 5pm CET (11am ET)

Investigation opened: 3/15 10:30am (you requested trace)
Case #: INV-2024-0315-042
Assigned to: Maria Schmidt, Deutsche Bank Operations
Last update: 3/15 10:45am - "Confirmed in correspondent queue; no issues detected"

I'm monitoring this. I'll notify you when settled or if any issue arises.

[Contact Maria Schmidt] [View SWIFT gpi tracker] [Escalate case]
```

**Time to complete:** <10 seconds, zero logins, proactive investigation tracking

**Agent Capabilities Required:**
- Payment database (all user's initiated payments across all banks)
- SWIFT gpi tracking integration (for cross-border payments)
- Investigation case management system integration
- Proactive monitoring (agent checks status every 30 min, alerts user of changes)
- External signal detection (beneficiary email confirmation parsing)

**Pain Points Eliminated:**
- ✅ No "informational black holes" - agent shows exactly who's working on issue
- ✅ No calling bank for status - agent provides real-time update
- ✅ Proactive monitoring - agent alerts when payment settles or if issue detected

---

#### Query Pattern Example 3: Transaction Search (2.3.1)

**Traditional Flow:**
1. Log into bank portal
2. Navigate to transaction search
3. Enter search criteria (often requires exact match)
4. Get 0 results or too many results
5. Refine search; repeat
6. Total time: 2-10 minutes

**Agentic Flow:**

**User:** "Find that $12,500 payment to a vendor in February, started with M"

**Agent:**
```
Found 3 transactions matching your criteria:

1. Wire Transfer - $12,500.00
   To: Midwest Supply Co.
   Date: 2/14/2024
   Account: Wells Fargo USD ...1234
   Reference: WIRE-2024-02-14-008
   [View details]

2. ACH Payment - $12,450.00 (close match)
   To: Miller Equipment Corp
   Date: 2/22/2024
   Account: Chase USD ...5678
   Reference: ACH-2024-02-22-031
   [View details]

3. Wire Transfer - $12,500.00
   To: Metro Logistics LLC
   Date: 2/28/2024
   Account: Wells Fargo USD ...1234
   Reference: WIRE-2024-02-28-015
   [View details]

Which one? Or [Show all February payments >$10K]
```

**User:** "First one"

**Agent:**
```
Wire Transfer Details:

Amount: $12,500.00
To: Midwest Supply Co. (Account ...8765 at US Bank)
From: Wells Fargo USD Operating (...1234)
Date: 2/14/2024
Initiated by: Sarah Johnson (AP Clerk)
Approved by: You (2/14 11:23am)
Purpose: Invoice #WMS-2024-0198 - Office supplies

Related:
  • This is the 8th payment to Midwest Supply in past 12 months
  • Average payment: $11,200
  • Last payment: 1/15/2024 ($10,800)

[Export PDF receipt] [Create recurring template] [View all Midwest payments]
```

**Time to complete:** <15 seconds, fuzzy search, intelligent ranking

**Agent Capabilities Required:**
- Transaction database (all banks, all accounts)
- Fuzzy search (tolerates typos, partial matches)
- Intelligent ranking (uses context: recent transactions prioritized)
- Related transaction linking (shows payment history with same beneficiary)
- Cross-system search (searches simultaneously across all banks)

---

### PATTERN 2: Execution Pattern (28 workflows)

**Definition:** User states intent to execute transaction; agent validates, plans, confirms, executes.

**Characteristics:**
- State-changing (creates payment, transfers funds, etc.)
- Requires validation and often approval
- Multi-step with confirmation before final execution

**Example Workflows:**
- Domestic wire transfer (1.1.1)
- Cross-border wire (1.1.2)
- ACH batch payments (1.1.3)
- Template payments (1.1.4)
- Spot FX trade (1.4.1)

---

#### Execution Pattern Example 1: Domestic Wire Transfer (1.1.1)

**Traditional Flow:**
1. Log into bank portal
2. Navigate to payments → wires
3. Select wire transfer type
4. Choose debit account from dropdown
5. Enter or select beneficiary details (account, routing, name)
6. Enter amount and value date
7. Add payment reference
8. Review summary screen
9. Submit for approval (if required)
10. Approver logs in separately, navigates to approval queue, reviews, approves
11. Total time: 5-15 minutes (multiple users, multiple logins)

**Agentic Flow:**

**User:** "Pay Acme Corp $50,000 for March invoices"

**Agent:**
```
Wire Transfer Plan:

To: Acme Corporation
  • Account: ...5678 at Chase (routing: 021000021)
  • Verified beneficiary (paid 6 times in past 12 months)

From: Wells Fargo USD Operating (...1234)
  • Available balance: $1,200,000 ✓

Amount: $50,000.00
Value date: Today (3/15/2024)
Reference: "March invoices"

Fee: $25 (standard wire fee)
Cut-off: 2:00pm ET (3 hours 45 minutes remaining) ✓

Approval required: Yes
  • Your limit: $25,000
  • Amount exceeds limit by $25,000
  • Approver: Jane Smith (CFO, limit $500K)
  • Jane typically responds within 2 hours

Total debit: $50,025.00

[Confirm & send for approval] [Modify plan] [Cancel]
```

**User:** "Confirm"

**Agent:**
```
✓ Wire submitted for approval

Reference: WIRE-2024-03-15-012
Approval request sent to Jane Smith (CFO) via:
  • Push notification (mobile)
  • Email
  • Teams message

Jane's typical response time: 1.5 hours
Cut-off reminder: I'll alert you if approval not received by 1:30pm

I'm monitoring this. I'll notify you when approved or if any issue arises.

[View approval status] [Remind Jane] [Cancel payment]
```

**[2 hours later - Jane approves via mobile]**

**Agent (proactive notification):**
```
✓ Wire approved and released

Wire Transfer to Acme Corp - $50,000
Approved by: Jane Smith (3/15 12:47pm)
Released: 3/15 12:48pm
Debit posted: Wells Fargo ...1234
IMAD: 20240315BOFAUS33XXX12345
ETA: Settlement by 4pm ET today

Acme Corp will receive funds in their Chase account (...5678) today.

[View receipt] [Export to ERP] [Track settlement] [Create template for future Acme payments]
```

**Time to complete:**
- User initiation: <1 minute (vs 5-10 min traditional)
- Approval: <2 hours (pushed to approver, mobile-friendly)
- Total cycle time: 2 hours vs potential 4+ hours with email-based approvals

**Agent Capabilities Required:**
- Beneficiary database with validation (account number verification)
- Account balance real-time access
- User limit and approval policy awareness
- Cut-off time tracking (by currency, by bank, by day type)
- Approval routing engine
- Multi-channel notification (push, email, Teams/Slack)
- Status tracking and proactive monitoring
- Template creation from executed payment

**Pain Points Eliminated:**
- ✅ No manual navigation through portal menus
- ✅ Beneficiary pre-filled from history (no re-entry)
- ✅ Approval automatically routed to correct person (no manual email)
- ✅ Approver receives rich context (payment history, available balance, urgency)
- ✅ Mobile approval capability (no laptop required)
- ✅ Proactive monitoring eliminates status-checking calls

---

#### Execution Pattern Example 2: Cross-Border Wire Transfer (1.1.2)

**Traditional Flow:**
1. Log into bank portal
2. Navigate to international payments
3. Select SWIFT wire
4. Choose debit account and currency
5. **Manually enter beneficiary bank SWIFT BIC** (often requires looking up)
6. **Determine if intermediary bank needed** (requires knowledge of correspondent banking)
7. Enter beneficiary account (IBAN or local format - easy to error)
8. Enter amount; choose FX treatment (spot or forward contract)
9. **Select charge option (OUR/SHA/BEN)** - must understand implications
10. **Add purpose code** (varies by corridor; regulatory requirement)
11. Review estimated fees (often opaque)
12. Submit for approval
13. Wait for approval, release, and... **no visibility into where payment is**
14. Total time: 15-30 minutes; high error rate; days of uncertainty

**Agentic Flow:**

**User:** "Pay Müller GmbH 85,000 euros for equipment purchase"

**Agent:**
```
International Wire Transfer Plan:

To: Müller GmbH, Frankfurt, Germany
  • Bank: Commerzbank AG (SWIFT: COBADEFFXXX)
  • Account: DE89370400440532013000 (IBAN validated ✓)
  • Intermediary: Not required (Deutsche Bank has direct relationship with Commerzbank)
  • New beneficiary - not in your history

From: Deutsche Bank EUR Operating (...3456)
  • Available balance: €1,200,000 ✓
  • No FX required (EUR to EUR)

Amount: €85,000.00
Value date: T+1 (3/16/2024) - standard for EUR SEPA zone
Purpose code: Equipment purchase (will map to: "Trade - Goods")
Charge option: SHA (Shared - you pay sending fees, beneficiary pays receiving fees)
  • Recommended for EUR payments per industry standard

Estimated fees:
  • Deutsche Bank wire fee: €25
  • Correspondent fees: €10-15 (estimated)
  • Total estimated cost: €35-40

Cut-off: 5:00pm CET (11:00am ET) - 5 hours 30 minutes remaining ✓

Approval required: Yes
  • Your limit: €50,000
  • Amount exceeds limit by €35,000
  • Approver: Jane Smith (CFO)

Compliance check: ✓ Passed
  • Müller GmbH screened against sanctions lists: Clear
  • Germany: No additional documentation required

[Confirm & send for approval] [Modify plan] [Add intermediary bank manually] [Cancel]
```

**User:** "Why T+1 instead of today?"

**Agent:**
```
Value Date Explanation:

T+1 (tomorrow, 3/16) recommended because:

1. Current time: 10:30am ET = 4:30pm CET
2. EUR SEPA cut-off: 5:00pm CET (30 min after approval if Jane responds quickly)
3. **Risk:** If approval delayed past 5pm CET, payment would queue until Monday (3/18) due to weekend
4. T+1 (Saturday) processes normally in SEPA system; beneficiary receives Monday morning

Alternative: I can attempt same-day if you want to expedite approval.

Would you like to:
[Keep T+1 (safer)] [Change to T+0 (riskier if approval delayed)] [Change to T+2]
```

**User:** "Keep T+1, confirm"

**Agent:**
```
✓ International wire submitted for approval

Reference: INTL-2024-03-15-007
Approval request sent to Jane Smith (CFO)

I've included in approval request:
  • Beneficiary screening results (sanctions clear)
  • Purpose: Equipment purchase (maps to trade documentation if audited)
  • Your note: This is for the manufacturing equipment discussed in 3/10 board meeting
  • Estimated total cost: €35-40 in fees
  • Settlement ETA: Monday 3/18 morning (Müller receives funds)

Jane typically responds within 2 hours.

I'm monitoring this wire through settlement and will provide real-time updates.

[View approval status] [View compliance screening details]
```

**[Jane approves; payment releases]**

**Agent (next update):**
```
✓ Wire approved and released

SWIFT message sent: 3/15 4:45pm CET
SWIFT reference: DEUTDEFFXXX20240315789
UETR (tracking code): a1b2c3d4-e5f6-7890-g1h2-i3j4k5l6m7n8

I'm tracking this payment through SWIFT gpi. Current status:

Timeline:
  ✓ 3/15 4:45pm CET - Released from Deutsche Bank
  ✓ 3/15 4:52pm CET - Received by Commerzbank (correspondent)
  🔄 3/15 5:10pm CET - Processing at Commerzbank (current)
  ⏳ Expected: 3/18 9:00am CET - Credited to Müller GmbH account

Estimated fees so far: €25 (Deutsche Bank wire fee) + €12 (Commerzbank correspondent fee) = €37 total

I'll notify you when:
  • Müller receives funds (Monday morning)
  • Any delays or issues detected
  • Final fee total confirmed

[View SWIFT gpi tracker] [Download SWIFT MT103 message] [Contact Deutsche Bank ops]
```

**[Monday morning]**

**Agent (proactive notification):**
```
✓ Wire settled successfully

EUR 85,000 to Müller GmbH - Completed
Beneficiary received funds: 3/18 9:15am CET (confirmed via SWIFT MT910 message)

Final fees: €37
  • Deutsche Bank: €25
  • Commerzbank: €12

Total debited from your account: €85,037

Müller GmbH confirmed receipt via email (3/18 9:42am CET).

[Export settlement confirmation] [Save Müller as beneficiary template] [View full SWIFT message trail]
```

**Time to complete:**
- User initiation: <2 minutes (vs 15-30 min traditional)
- Full settlement visibility: Real-time tracking vs "black hole" in traditional
- User stress: Minimal (proactive updates) vs high (repeated status calls)

**Agent Capabilities Required:**
- SWIFT BIC directory and correspondent bank routing intelligence
- IBAN validation
- FX rate awareness (spot vs forward contracts)
- Regulatory purpose code mapping per corridor
- Charge option recommendations (OUR/SHA/BEN) based on currency/corridor norms
- Sanctions screening integration
- Fee estimation (based on correspondent chain)
- SWIFT gpi tracking integration
- Proactive monitoring and status push notifications
- Multi-language support (for international beneficiaries)

**Pain Points Eliminated:**
- ✅ No manual SWIFT BIC lookup
- ✅ No intermediary bank guesswork (agent knows correspondent relationships)
- ✅ No IBAN entry errors (validation + paste)
- ✅ Regulatory purpose codes auto-mapped
- ✅ Fee transparency (estimated upfront, actual reported)
- ✅ **CRITICAL:** No "informational black hole" - real-time SWIFT gpi tracking
- ✅ Proactive settlement confirmation
- ✅ Beneficiary communication detected (email parsing)

---

#### Execution Pattern Example 3: ACH Batch Payments (1.1.3)

**Traditional Flow:**
1. Prepare payment file in NACHA format (or bank template) - often manual/error-prone
2. Log into bank portal
3. Navigate to ACH/bulk payments
4. Upload file
5. **Receive validation errors** (invalid routing numbers, duplicates, format issues)
6. **Download error file, fix in source system, re-export, re-upload** (iterative pain)
7. Review batch summary
8. Submit for approval
9. Monitor for returns/NOCs 1-2 days later (separate workflow)
10. Total time: 30-60 minutes for batch with errors

**Agentic Flow:**

**User:** "Process this week's vendor payments" [attaches file: vendor_payments_2024-03-15.csv]

**Agent:**
```
Analyzing payment file: vendor_payments_2024-03-15.csv

File contains: 47 payments, $284,500 total

Validating...

✓ 43 payments validated successfully ($267,000)
⚠️ 4 payments require attention ($17,500):

Issues detected:
1. Row 12: ABC Supplies - Routing number 123456789 is invalid
   → Suggestion: Previous payment to ABC Supplies used routing 021000021 (Chase). Use that? [Yes] [No, I'll fix manually]

2. Row 18: XYZ Corp - Duplicate of row 23 (same amount, same account, same date)
   → Suggestion: Remove duplicate row 23? [Yes] [Keep both]

3. Row 31: Acme Manufacturing - Account number format appears incorrect (12 digits; ACH requires 4-17)
   → Suggestion: Previous payment to Acme used account 987654321. Use that? [Yes] [No, I'll fix]

4. Row 44: Global Services LLC - Amount $15,000 exceeds your payment limit ($10,000)
   → Requires CFO approval. Include in batch anyway? [Yes, route for approval] [Remove from batch]

[Auto-fix all suggestions] [Fix manually] [Cancel]
```

**User:** "Auto-fix all suggestions, route #4 for approval"

**Agent:**
```
✓ File repaired automatically

Changes made:
  • Row 12: Updated routing number to 021000021 (Chase)
  • Row 23: Removed (duplicate of row 18)
  • Row 31: Updated account number to 987654321
  • Row 44: Flagged for CFO approval

Revised batch summary:

ACH Credit Batch - Vendor Payments
Total payments: 46 (1 duplicate removed)
Total amount: $284,500
Effective date: 3/18/2024 (Monday)
Debit account: Wells Fargo USD Operating (...1234)
Available balance: $1,200,000 ✓

Breakdown:
  • 42 payments auto-approved: $254,500 (within your $10K limit)
  • 4 payments require CFO approval: $30,000
    - Global Services LLC: $15,000 ⚠️ (exceeds your limit)
    - Midwest Supply: $5,500 ✓
    - Metro Logistics: $4,800 ✓
    - ABC Supplies: $4,700 ✓

Cut-off for 3/18 effective date: 5:00pm ET today (6 hours remaining) ✓

Fee: $15 (bulk ACH fee)

[Confirm & submit batch] [Review individual payments] [Modify effective date] [Cancel]
```

**User:** "Confirm"

**Agent:**
```
✓ ACH batch submitted

Batch reference: ACH-BATCH-2024-03-15-001

Status:
  • 42 payments ($254,500): Approved and scheduled for 3/18
  • 4 payments ($30,000): Sent to Jane Smith (CFO) for approval

Jane notified via push notification with batch summary and payment details.

I'm monitoring this batch through settlement and will alert you to:
  • Approval of pending payments (ETA: 2 hours)
  • Any returns or NOCs after settlement (ETA: 3/19-3/20)

Next steps:
  • If Jane approves by 4pm today, all 46 payments will settle 3/18
  • If approval delayed, 4 payments will be rescheduled to 3/19

[View batch status] [Download corrected file] [Export for ERP posting]
```

**[Post-settlement: 3/19 morning]**

**Agent (proactive notification):**
```
⚠️ ACH batch settlement update

Batch: ACH-BATCH-2024-03-15-001 (46 payments, $284,500)

Settlement results:
  ✓ 44 payments settled successfully: $279,700
  ⚠️ 2 returns detected: $4,800

Returns:
1. Metro Logistics - $4,800 - Return code R03 (No Account/Unable to Locate)
   → Their account appears to be closed
   → Last successful payment: 2/15/2024
   → Suggestion: Contact Metro to get updated account info [Contact Metro] [Remove from future batches]

2. [Actually just 1 return; 44 + 1 = 45... let me recalculate]

Actually:
  ✓ 45 payments settled successfully: $279,700
  ⚠️ 1 return: $4,800 (Metro Logistics)

Corrected info:
  • Return reason: R03 - No Account/Unable to Locate
  • Funds returned to your Wells Fargo account: 3/19 9:15am
  • You need to contact Metro Logistics for updated banking info

Would you like me to:
[Draft email to Metro requesting updated ACH info] [Create task to follow up] [Remove Metro from vendor file]
```

**User:** "Draft email"

**Agent:**
```
Email draft:

To: ap@metrologistics.com
Subject: ACH Payment Return - Updated Banking Information Needed

Hi Metro Logistics AP team,

Our recent ACH payment to your account was returned by the bank with reason code "No Account/Unable to Locate."

Payment details:
  • Amount: $4,800.00
  • Effective date: 3/18/2024
  • Account we attempted: ...1234 at Routing 021000021

Could you please provide updated ACH instructions? We'll process a new payment as soon as we receive the correct account information.

Current outstanding amount: $4,800.00

Thanks,
[Your name]
[Your company]

[Send email] [Edit draft] [Cancel]
```

**Time to complete:**
- File validation and repair: <1 minute (vs 15-30 min manual fix-and-reupload)
- Approval routing: Automatic (vs manual email)
- Return detection and remediation: Proactive notification + suggested action (vs manual monitoring)

**Agent Capabilities Required:**
- File format validation (NACHA, CSV, Excel, bank templates)
- Routing number validation (check digit, bank lookup)
- Duplicate detection
- Historical payment matching (suggest corrections based on past successful payments)
- User limit awareness (flag payments requiring approval)
- Approval routing with batch summary
- Settlement monitoring (NOC and return detection)
- Return code interpretation and remediation suggestions
- Email drafting capability

**Pain Points Eliminated:**
- ✅ File format errors caught and auto-fixed
- ✅ No iterative upload-fix-reupload cycle
- ✅ Intelligent suggestions from payment history
- ✅ Automatic approval routing for exceptions
- ✅ Proactive return monitoring (no waiting days to discover issues)
- ✅ Suggested remediation actions (contact beneficiary, update records)

---

### PATTERN 3: Monitoring Pattern (12 workflows)

**Definition:** Agent continuously monitors data/status; proactively alerts user when thresholds breached or events occur.

**Characteristics:**
- Background operation (user not actively engaged)
- Proactive notifications (push, not pull)
- Predictive (forecasts future states, alerts before issues)

**Example Workflows:**
- Short-term cash forecasting (2.2.1)
- Intraday position monitoring (2.1.2)
- Fraud detection (4.2.2)
- Payment investigation tracking (1.2.2)
- Cash concentration monitoring (1.5.1)

---

#### Monitoring Pattern Example 1: Short-Term Cash Forecasting (2.2.1)

**Traditional Flow:**
1. Open Excel spreadsheet with forecast model
2. Log into multiple bank portals to get opening balances
3. Copy balances into spreadsheet
4. Review scheduled payments from AP system
5. Estimate receipts based on AR aging + historical patterns
6. Manually adjust for known events (payroll, tax payment, debt service)
7. Calculate daily position for next 7-30 days
8. Identify funding gaps
9. Manually plan funding actions
10. Repeat daily (30-60 min per day)
11. **Result:** Forecast often inaccurate; 93% of users experienced avoidable costs from errors (HSBC 2024)

**Agentic Flow:**

**Agent (proactive morning summary, no user request):**
```
Good morning! Here's your 7-day cash forecast as of 3/15/2024:

📊 Summary:
  ⚠️ Funding gap detected: 3/19 (Tuesday)
  ✓ Positions adequate: 3/15-3/18, 3/20-3/21

Today (3/15 Friday):
  Opening: $5,026,500
  Expected in: +$180,000 (receivables)
  Expected out: -$250,000 (vendor payments)
  Projected close: $4,956,500 ✓ (above $4M threshold)

Weekend (3/16-3/17):
  No significant activity expected

Monday 3/18:
  Opening: $4,956,500
  Expected in: +$420,000 (customer wire receipts - based on typical Monday pattern)
  Expected out: -$50,000 (scheduled wires)
  Projected close: $5,326,500 ✓

Tuesday 3/19: ⚠️ FUNDING GAP
  Opening: $5,326,500
  Expected in: +$85,000 (lockbox deposits)
  Expected out: -$5,850,000 ⚠️
    • Payroll: -$3,200,000 (bi-weekly, confirmed from ADP)
    • Quarterly tax payment: -$2,500,000 (IRS, due 3/19)
    • Vendor payments: -$150,000
  Projected close: -$438,500 ❌ (OVERDRAFT)

Recommended actions:
1. Draw $500K from Wells Fargo credit line (available: $2M, rate: 6.5%)
   → Timing: Execute by 3/18 4pm to ensure funds available 3/19 opening
2. Delay $150K vendor payments to 3/20? (Currently scheduled for 3/19)
   → Vendors: ABC Supply ($50K), XYZ Corp ($60K), Acme Mfg ($40K)

Would you like me to:
[Draw $500K from credit line] [Delay vendor payments] [Show me alternative scenarios] [Review detailed assumptions]
```

**User:** "Show alternative scenarios"

**Agent:**
```
Cash Forecast Scenarios (3/19):

Scenario 1: Draw credit line (Recommended)
  • Action: Draw $500K from Wells Fargo LOC on 3/18
  • Result: 3/19 close: +$61,500
  • Cost: ~$89/day interest (6.5% APR on $500K)
  • Payoff plan: Excess cash from 3/21 receipts ($400K expected)
  • Total interest cost: ~$178 (2 days)

Scenario 2: Delay vendor payments
  • Action: Reschedule $150K vendor payments to 3/20
  • Result: 3/19 close: -$288,500 (still overdraft)
  • Cost: Overdraft fees ~$500/day + vendor relationship risk
  • Risk: ⚠️ Still short; not recommended

Scenario 3: Combination (Optimal)
  • Action: Draw $300K from LOC + delay $150K vendor payments
  • Result: 3/19 close: +$11,500
  • Cost: Interest ~$53/day on $300K (2 days) = ~$106 total
  • Benefit: Lower interest cost; vendors paid 1 day late (minimal risk)

Scenario 4: Accelerate receivables
  • Action: Contact top 3 customers to accelerate $200K in payments due 3/20-3/21
  • Result: If successful, 3/19 close: -$238,500 (still need $250K from LOC)
  • Risk: Customer relationship; uncertain success
  • Not recommended due to uncertainty

My recommendation: Scenario 3 (Draw $300K + delay $150K)
  • Lowest cost ($106 interest)
  • Adequate cushion
  • Minimal vendor impact (1 day delay)

[Execute Scenario 3] [Execute Scenario 1] [I'll handle manually]
```

**User:** "Execute Scenario 3"

**Agent:**
```
✓ Executing cash management plan (Scenario 3)

Step 1: Drawing $300K from Wells Fargo Credit Line
  • Amount: $300,000
  • Rate: 6.5% APR
  • Drawdown date: 3/18/2024 (Monday)
  • Funds available: 3/19 opening
  • Estimated interest (2 days): $106
  • Payoff planned: 3/21 (from expected $400K receipts)

Submitting draw request to Wells Fargo... ✓
Confirmation received: LOC draw scheduled for 3/18
Reference: LOC-2024-0315-001

Step 2: Rescheduling vendor payments (3/19 → 3/20)
  • ABC Supply: $50,000 → rescheduled to 3/20 ✓
  • XYZ Corp: $60,000 → rescheduled to 3/20 ✓
  • Acme Mfg: $40,000 → rescheduled to 3/20 ✓

Would you like me to notify vendors of 1-day delay?
[Send vendor notifications] [Skip notifications (1 day is immaterial)]

Updated forecast:
  3/19 projected close: +$11,500 ✓
  3/20 projected close: $261,500 (after delayed vendor payments)
  3/21 projected close: $661,500 (after $400K receipts)
  3/21 LOC payoff: -$300K → balance: $361,500

I'll continue monitoring and alert you to any variance from plan.

[View updated 30-day forecast] [Set up recurring draws] [Review forecast assumptions]
```

**[Monday 3/18 afternoon - actual receipts coming in lower than expected]**

**Agent (proactive alert):**
```
⚠️ Cash forecast variance detected

Today's receipts tracking below forecast:

Expected: $420,000
Actual so far (2:45pm): $180,000
Shortfall: -$240,000 (57% below forecast)

Causes identified:
  • Major customer wire (ABC Industries, $250K) not received yet
  • Typical pattern: ABC wires arrive by noon
  • I checked: No wire in-flight from ABC

Impact on 3/19 position:
  • Original forecast 3/19 close: +$11,500
  • Revised forecast (if ABC wire doesn't arrive today): -$228,500 ❌

Recommended action:
  Increase LOC draw from $300K to $550K (by 4pm today to ensure 3/19 availability)

Urgency: ⚠️ HIGH - 1 hour 15 min until 4pm cut-off for LOC draw modification

[Increase LOC draw to $550K] [Contact ABC Industries re: wire] [Show alternative actions]
```

**User:** "Contact ABC Industries"

**Agent:**
```
I don't have direct contact integration for ABC Industries, but here's what I found:

ABC Industries - Contact Info:
  • AP Contact: Maria Rodriguez (maria.rodriguez@abcindustries.com, 555-0123)
  • Your relationship history: 47 payments received in past 12 months, avg $230K
  • Last payment: 2/27/2024 ($245K) - received on time
  • Expected payment today: $250K (per their payment terms: Net 30 from 2/15 invoice)

Payment status check:
  • No wire initiated from ABC yet (checked Wells Fargo incoming queue)
  • Possibility: ABC may be sending tomorrow (3/19) instead

Quick actions:
[Call Maria Rodriguez (I'll display contact info)] [Draft email inquiry] [Increase LOC draw anyway as backup]

Recommendation: Increase LOC draw to $550K now (before 4pm cut-off) as safety net, then contact Maria to confirm timing. If ABC wire arrives tomorrow morning, you can pay down LOC immediately.

Time remaining: 58 minutes until cut-off

[Increase LOC draw + I'll contact ABC] [Just increase LOC draw] [Just contact ABC]
```

**Time savings:**
- Daily forecast update: Automatic (vs 30-60 min manual)
- Variance detection: Real-time proactive (vs discovering issue day-of)
- Action planning: Agent suggests optimal scenario (vs manual analysis)
- Execution: Integrated (vs separate calls/logins to bank)

**Agent Capabilities Required:**
- Real-time balance aggregation (all banks)
- Scheduled payment awareness (payroll, tax, debt service, vendor payments)
- Receivables forecasting (historical patterns, AR aging, customer payment behavior)
- Machine learning (forecast accuracy improves over time from variance analysis)
- Credit facility integration (available balance, rates, draw/payoff)
- Scenario modeling (Monte Carlo or rule-based)
- Proactive monitoring (continuous background checks, threshold-based alerts)
- Contextual recommendations (optimal funding strategy)

**Pain Points Eliminated:**
- ✅ 93% cost impact from inaccurate forecasting → ML-powered accuracy improves over time
- ✅ Manual daily spreadsheet updates → Fully automated
- ✅ Multi-portal balance gathering → Automatic aggregation
- ✅ Reactive (discover gaps too late) → Proactive (alerts days in advance)
- ✅ No scenario planning → Agent models alternatives and recommends optimal

---

#### Monitoring Pattern Example 2: Fraud Detection (4.2.2)

**Traditional Flow:**
1. Bank detects suspicious transaction (days later, often after funds gone)
2. Bank freezes account or calls user
3. User investigates; confirms fraud or false positive
4. If fraud: File claim, police report, insurance claim (weeks/months)
5. **Result:** Average fraud loss when detected late: $10K-$100K+

**Agentic Flow:**

**Agent (proactive real-time alert):**
```
🚨 Fraud alert: Suspicious payment detected

Wire Transfer - BLOCKED for review
Amount: $75,000
To: Global Tech Solutions LLC (NEW BENEFICIARY)
Account: ...9876 at First National Bank (routing 987654321)
Initiated: 3/15 2:47pm
Initiated by: "Sarah Johnson" (AP Clerk) ⚠️

Why I blocked this:

🚩 Red flags detected:
1. **New beneficiary** - Never paid before; no history
2. **Unusual time** - Sarah typically initiates payments 9am-12pm; this is 2:47pm
3. **Amount anomaly** - Sarah's typical payment: $2K-$15K; this is $75K (5x her largest)
4. **Login location** - IP address: 185.220.101.x (TOR exit node, Romania) ⚠️
   → Sarah's typical location: Office WiFi (Chicago, IL)
5. **Behavioral anomaly** - Sarah hasn't initiated payments on Fridays in past 6 months
6. **Beneficiary name pattern** - "Global Tech Solutions LLC" matches known BEC scam pattern
7. **Account age** - Beneficiary account opened 3 days ago (per bank verification)

Confidence: 98% likely fraud (BEC - Business Email Compromise)

I've blocked this payment pending your review.

Actions taken:
  • Payment blocked (not submitted to bank)
  • Sarah's account temporarily suspended (pending verification)
  • Security team notified
  • Banking relationship manager alerted

Immediate actions required:
1. **Verify with Sarah directly** (call her cell, don't use email/Teams - may be compromised)
   → Sarah's cell: 555-0199
2. If fraud confirmed: Reset Sarah's credentials, scan for malware, file report
3. If legitimate (unlikely): I'll release payment with additional approval (CFO + Treasurer)

[Call Sarah (I'll initiate call)] [Confirm fraud - take protective actions] [Release payment (requires CFO override)]
```

**User:** "Call Sarah" [Agent initiates call via integrated phone system]

**[User speaks with Sarah; Sarah confirms she did NOT initiate this payment; her email was compromised]**

**User:** "Confirm fraud"

**Agent:**
```
✓ Fraud confirmed - Protective actions initiated

Immediate actions completed:
1. ✅ Payment permanently blocked (not released to bank)
2. ✅ Sarah's banking portal access disabled
3. ✅ Sarah's email account flagged for IT security review
4. ✅ All pending payments from Sarah's queue frozen (3 payments, $18K total)
5. ✅ Multi-factor authentication reset required for Sarah
6. ✅ Fraud alert sent to Wells Fargo fraud team

Investigation launched:
  • IT Security reviewing Sarah's email for compromise timeline
  • Scanning for other fraudulent activity in past 7 days
  • Checking if other users targeted

Next steps:
1. Sarah must:
   → Change all passwords (email, banking, ERP)
   → Complete security training
   → Run malware scan on laptop

2. Treasury must:
   → Review all payments initiated in past 48 hours (I'll generate report)
   → Consider enhanced verification for payments >$25K (callback verification)

3. IT must:
   → Investigate email compromise vector
   → Check for lateral movement (other compromised accounts)

Financial impact:
  • Fraud loss prevented: $75,000 ✅
  • Time to detect and block: 3 minutes (from initiation to block)
  • Compare industry average: 3-7 days (after funds sent)

I'll continue monitoring for related activity.

[View full fraud investigation report] [Review Sarah's pending payments] [Update fraud controls]
```

**Time to detect and prevent:**
- 3 minutes (real-time behavioral analysis) vs 3-7 days traditional
- $75K loss prevented vs typical $10K-$100K losses when detected late

**Agent Capabilities Required:**
- Real-time transaction monitoring
- Behavioral analytics (user typical patterns: time, amount, beneficiary, location)
- IP geolocation and TOR/VPN detection
- Beneficiary account age verification
- Pattern matching (BEC scam patterns, known fraud indicators)
- Machine learning (anomaly detection improves with training data)
- Automatic blocking (rule-based + ML confidence thresholds)
- Multi-system integration (banking, email, identity management, phone)
- Incident response orchestration (automatic protective actions)

**Pain Points Eliminated:**
- ✅ Fraud detected in real-time (vs days/weeks later)
- ✅ Automatic blocking (vs manual investigation after funds sent)
- ✅ Behavioral analytics (vs rule-based only)
- ✅ Integrated response (vs manual coordination across IT, treasury, bank)
- ✅ Prevented loss (vs recovery attempts post-fraud)

---

### PATTERN 4: Advisory Pattern (11 workflows)

**Definition:** Agent analyzes situation; provides recommendation with rationale; user decides whether to accept.

**Characteristics:**
- Analytical (data synthesis, benchmarking, scenario modeling)
- Explainable (agent must show "why" behind recommendation)
- User retains decision authority (agent advises, human decides)

**Example Workflows:**
- Forward FX contract setup (1.4.2)
- Long-term cash forecasting (2.2.2)
- Bank relationship review (4.1.1)
- Working capital optimization (4.1.3)
- ESG strategy (4.2.1)

---

#### Advisory Pattern Example 1: Forward FX Contract Setup (1.4.2)

**Traditional Flow:**
1. Identify FX exposure (e.g., €5M payment due in 90 days)
2. Manually calculate hedge ratio per policy (e.g., 80% of exposure)
3. Call bank FX desk; request 90-day EUR/USD forward quote
4. Receive quote verbally; jot down rate and forward points
5. Decide whether to execute (based on gut feel + market view)
6. If yes: Verbally confirm trade over phone
7. Receive email confirmation hours later
8. **Pain:** No visibility into whether rate is competitive; no scenario modeling; manual process

**Agentic Flow:**

**User:** "We have a 5 million euro payment to supplier in Germany due June 15th. Should I hedge?"

**Agent:**
```
FX Exposure Analysis: EUR 5,000,000 due 6/15/2024 (92 days)

Current market:
  • Spot rate: 1.0850 (EUR/USD)
  • 90-day forward rate: 1.0823 (2.7 forward points discount)
  • USD equivalent at spot: $5,425,000
  • USD equivalent at forward: $5,411,500

Your hedging policy:
  • Exposures >$1M: Hedge 50-100% (Treasurer discretion)
  • Preferred instruments: Forward contracts or vanilla options
  • Approved counterparties: Deutsche Bank, JP Morgan, Citi

Hedge recommendation: Yes, hedge 80% ($4M EUR)

Rationale:
1. **Policy compliance:** $5.4M exposure exceeds $1M threshold
2. **Volatility forecast:** EUR/USD implied vol: 8.2% (90-day) → potential range: 1.06-1.11
   → Risk: If EUR strengthens to 1.10, cost increases $75K
   → Hedge protects against this
3. **Cost of carry:** Forward discount of 2.7 points = ~$13,500 cost vs spot
   → This reflects interest rate differential (EUR rates < USD rates)
4. **Optimal hedge ratio:** 80% balances protection vs opportunity
   → If EUR weakens (cheaper), you benefit on unhedged 20%
   → If EUR strengthens (more expensive), you're protected on 80%

Scenario analysis (EUR 4M hedged at 1.0823, EUR 1M unhedged):

Scenario 1: EUR weakens to 1.06 (favorable)
  • Hedged portion (€4M): Pay $4,329,200 (locked in)
  • Unhedged portion (€1M): Pay $1,060,000 (spot at 1.06)
  • Total: $5,389,200
  • Savings vs full hedge: $22,300

Scenario 2: EUR strengthens to 1.10 (unfavorable)
  • Hedged portion (€4M): Pay $4,329,200 (locked in)
  • Unhedged portion (€1M): Pay $1,100,000 (spot at 1.10)
  • Total: $5,429,200
  • Savings vs no hedge: $70,800

Recommended action:
Execute 90-day EUR/USD forward contract for EUR 4,000,000 at 1.0823

Competitive quotes (I've checked with your approved banks):
  • Deutsche Bank: 1.0823 (best)
  • JP Morgan: 1.0820
  • Citi: 1.0818

Deutsche Bank offers best rate. Execute with them?

[Execute hedge with Deutsche Bank] [Request quote from all 3 banks] [Show alternative strategies] [Don't hedge]
```

**User:** "Show alternative strategies"

**Agent:**
```
Alternative FX Hedge Strategies (EUR 5M exposure, 92 days):

Strategy 1: Forward contract - 80% hedge (Recommended)
  • Instrument: 90-day forward, EUR 4M at 1.0823
  • Cost: $4,329,200 (locked in)
  • Pros: Simple, no upfront premium, locks in rate
  • Cons: No upside participation if EUR weakens
  • Best for: Conservative protection

Strategy 2: Vanilla call option - 100% protection with upside
  • Instrument: EUR call option, strike 1.09, EUR 5M, 90-day
  • Premium: ~$42,000 (0.8% of notional)
  • Outcome: Protected if EUR > 1.09; benefit if EUR < 1.09 (minus premium)
  • Pros: Upside participation; downside protection
  • Cons: Upfront premium cost
  • Best for: If you believe EUR will weaken but want protection

Strategy 3: Collar (zero-cost) - 100% hedge, limited upside
  • Instrument: Buy EUR call at 1.10, sell EUR put at 1.07
  • Premium: $0 (premium on call paid by premium from put)
  • Outcome: Protected if EUR > 1.10; participate in EUR weakness down to 1.07
  • Pros: No upfront cost; some upside; downside protection
  • Cons: Limited upside (capped at 1.07)
  • Best for: Budget-conscious; willing to give up some upside

Strategy 4: No hedge (full exposure)
  • Risk: Full exposure to EUR/USD moves
  • Potential cost range: $5,300,000 - $5,500,000 (based on 1.06-1.10 forecast range)
  • Pros: Benefit fully if EUR weakens
  • Cons: Exposed to EUR strengthening (potentially $75K+ cost increase)
  • Best for: High risk tolerance; strong view EUR will weaken

Comparison table:

| Strategy | Upfront Cost | Worst Case (EUR@1.10) | Best Case (EUR@1.06) | Recommendation |
|----------|--------------|----------------------|---------------------|----------------|
| 1. Forward 80% | $0 | $5,429,200 | $5,389,200 | ⭐ Best balance |
| 2. Call option | $42,000 | $5,492,000 | $5,342,000 | Expensive upfront |
| 3. Collar 100% | $0 | $5,500,000 | $5,350,000 | Good if zero-cost required |
| 4. No hedge | $0 | $5,500,000 | $5,300,000 | Risky |

My recommendation: Strategy 1 (Forward 80% hedge)
  • No upfront cost
  • Strong downside protection (80%)
  • Some upside participation (20%)
  • Simple execution and accounting

[Execute Strategy 1] [Execute Strategy 2] [Execute Strategy 3] [Do nothing]
```

**User:** "Execute Strategy 1"

**Agent:**
```
Executing FX hedge: Forward contract 80% (EUR 4M)

Requesting quote from Deutsche Bank (best rate: 1.0823)...

✓ Quote received:

Forward Contract Terms:
  • Counterparty: Deutsche Bank AG
  • Notional: EUR 4,000,000
  • Buy/Sell: Buy EUR / Sell USD
  • Forward rate: 1.0823
  • Settlement date: 6/15/2024 (92 days)
  • USD amount: $4,329,200
  • Forward points: -2.7 pips
  • Quote valid for: 60 seconds (expires 3:47:35pm ET)

Required approvals:
  • Your authority: Up to $5M notional ✓
  • No additional approval required

Documentation:
  • ISDA Master Agreement: In place with Deutsche Bank ✓
  • Credit limit: $10M available ✓
  • Hedge accounting treatment: Cash flow hedge (ASC 815)

Confirm execution?
⏱ Quote expires in 52 seconds

[Confirm - Execute trade] [Cancel]
```

**User:** "Confirm"

**Agent:**
```
✓ FX Forward trade executed

Trade confirmation:
  • Trade date: 3/15/2024
  • Counterparty: Deutsche Bank AG
  • Notional: EUR 4,000,000
  • Forward rate: 1.0823 (EUR/USD)
  • Settlement date: 6/15/2024
  • USD amount: $4,329,200
  • Trade reference: FX-FWD-2024-0315-001
  • Deutsche Bank ref: DB-FX-987654321

Next steps:
1. ✅ Trade confirmed with Deutsche Bank (email confirmation sent)
2. ✅ Treasury ledger updated (forward contract booked)
3. ✅ Hedge accounting documentation initiated (cash flow hedge)
4. 🔄 I'll monitor this contract to maturity:
   → Monthly mark-to-market reporting
   → Settlement reminder (5 days before 6/15)
   → Alert if rate moves significantly vs strike (hedge effectiveness monitoring)

Contract maturity (6/15/2024):
  • You will deliver: USD 4,329,200
  • You will receive: EUR 4,000,000
  • I'll remind you to ensure USD funding available by 6/15

Remaining unhedged exposure:
  • EUR 1,000,000 (20% of original EUR 5M)
  • At current spot (1.0850): USD 1,085,000
  • Would you like to hedge this portion as well?

[View full trade confirmation] [Export for hedge accounting] [Hedge remaining 20%] [Set up maturity reminder]
```

**Time to complete:**
- Traditional: 30-60 min (manual analysis, phone calls, quote comparison)
- Agentic: <5 minutes (instant analysis, competitive quotes, one-click execution)

**Agent Capabilities Required:**
- FX exposure identification (from scheduled payment data)
- Hedging policy awareness (per company policy and limits)
- Real-time FX market data (spot rates, forward rates, implied volatility)
- Multi-bank quote aggregation (competitive pricing)
- Scenario modeling (Monte Carlo or historical simulation)
- Hedge ratio optimization (based on policy + market view)
- Trade execution integration (direct API to bank FX desks)
- ISDA documentation awareness (credit limits, master agreements)
- Hedge accounting classification (ASC 815 / IFRS 9)
- Post-trade monitoring (mark-to-market, effectiveness testing, maturity reminders)

**Pain Points Eliminated:**
- ✅ Manual hedge ratio calculation → Automatic optimization with scenarios
- ✅ Phone-based quote requests → Real-time multi-bank quote aggregation
- ✅ Gut-feel decision → Data-driven recommendation with rationale
- ✅ No competitive pricing → Best rate automatically selected
- ✅ Manual trade confirmation → Instant execution and confirmation
- ✅ Post-trade monitoring manual → Automated tracking to maturity

---

### PATTERN 5: Approval Pattern (8 workflows)

**Definition:** Agent routes transaction to approver with full context; approver reviews and approves/rejects.

**Characteristics:**
- Maker-checker enforcement (dual control)
- Context-rich presentation (approver sees history, anomalies, policy)
- Mobile-friendly (push notification, biometric approval)
- Audit trail (who approved, when, via what channel)

**Example Workflows:**
- Payment approval (1.1.5)
- Positive pay exceptions (1.3.1)
- Access requests (3.1.1)

---

#### Approval Pattern Example: Payment Approval (1.1.5)

**Traditional Flow:**
1. Initiator submits payment in bank portal
2. Portal sends email to approver: "You have a pending approval"
3. Approver clicks email link → redirected to bank login page
4. Approver logs in (username, password, 2FA)
5. Approver navigates to approval queue
6. Approver sees generic payment details: amount, beneficiary name, account
7. **Approver has no context:** Must manually look up invoice, check if beneficiary is legitimate, verify amount
8. Approver approves or rejects
9. Total time: 5-15 minutes; high friction; approver lacks context

**Agentic Flow:**

**[Initiator submits payment - Agent routes to approver]**

**Agent → Approver (push notification to mobile + email):**
```
📱 Approval Request

Wire Transfer - $50,000 to Acme Corp
Initiated by: Sarah Johnson (AP Clerk)
Time: 3/15 10:23am

Tap to review ↓
```

**[Approver taps notification; biometric auth (FaceID); sees approval screen]**

**Agent (approval context screen):**
```
Payment Approval Request

Wire Transfer
Amount: $50,000.00
To: Acme Corporation
  • Account: ...5678 at Chase (routing: 021000021)
  • ✓ Verified beneficiary (in our beneficiary database)

From: Wells Fargo USD Operating (...1234)
  • Available balance: $1,200,000 ✓

Value date: Today (3/15/2024)
Cut-off: 2:00pm ET (3 hours 15 min remaining)

Purpose: "March invoices"

Initiated by: Sarah Johnson (AP Clerk)
  • Sarah's authority limit: $10,000
  • This payment exceeds her limit by $40,000 → Requires your approval

---

📊 Payment Context:

History with Acme Corp:
  • Total payments (past 12 mo): 6 payments, $285,000
  • Average payment: $47,500
  • Last payment: 2/15/2024 ($48,000) - approved by you
  • Payment frequency: Monthly (typically mid-month)

This payment:
  • Amount: $50,000 (within typical range ✓)
  • Timing: 3/15 (consistent with monthly pattern ✓)
  • Account: Same as previous 6 payments ✓

---

🔍 Risk Assessment:

✅ All checks passed:
  • Beneficiary verified (in database since 2023)
  • Amount within normal range (avg $47.5K, this $50K)
  • Timing consistent with pattern (monthly, mid-month)
  • Initiator authorized (Sarah has initiated 43 payments this year, 95% approval rate)
  • Account balance sufficient ($1.2M available)
  • No fraud indicators detected

Supporting Documentation:
  📎 Invoice #ACM-2024-03-001 ($50,000) - due 3/15 (attached from ERP)
  📎 Purchase order #PO-2024-0215 (attached)
  📎 Goods receipt confirmation (3/10/2024)

---

Recommendation: ✅ APPROVE
Confidence: 95% (based on: consistent pattern, verified beneficiary, documentation complete)

---

[✅ Approve] [❌ Reject] [💬 Ask question] [⏸ Request more info]
```

**[Approver taps "Approve"]**

**Agent (confirmation):**
```
✓ Payment approved

Wire Transfer to Acme Corp - $50,000
Approved by: You (Jane Smith, CFO)
Time: 3/15 12:47pm
Method: Mobile app (FaceID authentication)

Payment status: Released for processing
Reference: WIRE-2024-03-15-012
ETA: Settlement by 4pm ET today

Sarah Johnson (initiator) notified of approval.
I'm tracking this payment through settlement.

[View receipt] [Track status]
```

**Total time: <60 seconds (vs 5-15 min traditional)**

---

**Contrast: Approval with Red Flags**

**Agent → Approver (push notification):**
```
📱 ⚠️ Approval Request - REVIEW CAREFULLY

Wire Transfer - $75,000 to Global Tech Solutions LLC
Initiated by: Sarah Johnson (AP Clerk)
Time: 3/15 2:47pm

⚠️ Fraud risk detected - Review required

Tap to review ↓
```

**[Approver opens]**

**Agent (approval context screen with red flags):**
```
⚠️ Payment Approval Request - FRAUD RISK DETECTED

Wire Transfer
Amount: $75,000.00
To: Global Tech Solutions LLC (⚠️ NEW BENEFICIARY)
  • Account: ...9876 at First National Bank (routing: 987654321)
  • ❌ NOT in our beneficiary database

From: Wells Fargo USD Operating (...1234)
  • Available balance: $1,200,000 ✓

Value date: Today (3/15/2024)
Purpose: "IT services"

Initiated by: Sarah Johnson (AP Clerk)
  • Sarah's authority limit: $10,000
  • This payment exceeds her limit by $65,000 → Requires your approval

---

🚨 Risk Assessment: HIGH RISK (8/10)

❌ Red flags detected:

1. **New beneficiary** - Never paid before; no history in our system
2. **Unusual amount** - $75,000 is 5x Sarah's largest payment (typically $2K-$15K)
3. **Unusual timing** - Sarah initiated at 2:47pm (she typically initiates 9am-12pm)
4. **Suspicious login location** - IP: 185.220.101.x (TOR exit node, Romania) ⚠️
   → Sarah's typical location: Office WiFi (Chicago, IL)
5. **Behavioral anomaly** - Sarah hasn't initiated payments on Fridays in past 6 months
6. **Beneficiary name pattern** - "Global Tech Solutions LLC" matches known BEC scam patterns
7. **Account age** - Beneficiary account opened 3 days ago (per bank verification)
8. **No documentation** - No invoice, PO, or contract attached

Fraud probability: 98% (BEC - Business Email Compromise)

---

📞 Recommended Action: DO NOT APPROVE

Instead:
1. ✅ **Call Sarah directly** on her cell (555-0199) - DO NOT use email/Teams
2. ✅ Verify she initiated this payment
3. ✅ If she did NOT → Confirm fraud; I'll block payment and secure her account
4. ✅ If she DID → Request documentation (invoice, contract) before approving

I have temporarily blocked this payment pending your verification.

---

[🚨 Confirm fraud - Block permanently] [📞 Call Sarah (I'll connect you)] [Override - Approve anyway (requires 2nd approver)]
```

**[Approver taps "Call Sarah"; confirms fraud]**

**Agent:**
```
✓ Fraud confirmed - Payment blocked

Actions taken:
  • Payment permanently blocked ✅
  • Sarah's account suspended ✅
  • Security team notified ✅
  • All pending payments from Sarah frozen ✅

Fraud loss prevented: $75,000

I've initiated full security protocol. See fraud investigation report.

[View fraud report] [Close]
```

**Agent Capabilities Required:**
- Approval routing engine (based on limits, policies, hierarchy)
- Multi-channel notifications (push, email, SMS, Teams/Slack)
- Mobile-optimized UI (touch-friendly, biometric auth)
- Contextual data aggregation:
  - Payment history with beneficiary
  - Initiator history and patterns
  - Account balances
  - Supporting documentation (ERP integration)
  - Fraud risk scoring
- Behavioral analytics (detect anomalies in initiator behavior)
- Beneficiary verification (database lookup, account age checks)
- Risk scoring algorithm (ML-based, combines multiple signals)
- Audit trail (who approved, when, method, device, location)

**Pain Points Eliminated:**
- ✅ No separate login (push notification → biometric → approve)
- ✅ Approver has full context (payment history, documentation, risk assessment)
- ✅ Fraud detection automatic (vs approver must manually assess)
- ✅ Mobile-friendly (approve from anywhere)
- ✅ Fast (60 seconds vs 5-15 minutes)
- ✅ Intelligent routing (right approver, first time)

---

## SECTION III: CROSS-CUTTING AGENTIC CAPABILITIES

### Capability 1: Memory & Personalization

**User-Level Memory:**
- Payment preferences (default accounts, typical amounts, value date preferences)
- Beneficiary shortcuts ("Pay Acme" → agent knows which Acme Corp entity)
- Approval patterns (which approvers for which payment types)
- Report preferences (which metrics, which format, delivery schedule)
- Communication preferences (push vs email, verbosity level)

**Company-Level Memory:**
- Treasury policies (limits, approval chains, hedging rules)
- Bank relationships (which banks for which currencies/services)
- Compliance rules (sanctions screening, KYC requirements)
- Workflow templates (payment files, beneficiary structures)

**Learning Loop:**
- Agent observes user corrections/modifications
- Improves future suggestions
- Example: User always changes value date from T+0 to T+1 → Agent learns to suggest T+1 by default

---

### Capability 2: Multi-Bank Integration

**Current State:**
- User logs into Bank A portal, Bank B portal, Bank C portal separately
- Data aggregation manual (copy-paste to spreadsheet)
- No unified view

**Agentic State:**
- Agent connects to all banks via APIs (Plaid, Yodlee, or direct bank APIs)
- User interacts with agent only; agent queries all banks behind the scenes
- Unified data model (balances, transactions, payments normalized across banks)

**API Requirements:**
- Read: Account balances, transaction history, payment status
- Write: Initiate payments, approve transactions, update beneficiaries
- Real-time: Balance updates, payment tracking, fraud alerts

---

### Capability 3: Context Continuity

**Cross-Session:**
- User: "What's my cash position?" (Monday)
- User: "What about now?" (Tuesday) → Agent knows "cash position" refers to Monday's query context

**Cross-Channel:**
- User starts conversation on desktop web
- Continues on mobile app
- Approves via push notification
- Agent maintains conversation state across all channels

**Cross-Time:**
- User: "Pay Acme like last time"
- Agent recalls: Last payment to Acme was $50K on 2/15 for invoices
- Agent suggests: "Pay Acme Corp $50K for March invoices? [Yes] [Modify]"

---

### Capability 4: Explainability & Trust

**Every recommendation includes:**
1. **Rationale:** "I suggest this because..."
2. **Data sources:** "Based on: [your last 6 payments to Acme, avg $47.5K]"
3. **Confidence:** "95% confident this is correct"
4. **Alternative:** "Or you can [alternative action]"
5. **Policy reference:** "Per your treasury policy: hedge 50-100% of exposures >$1M"

**User can query:**
- "Why do you suggest Jane as approver?" → Agent explains limit policy
- "Why is this flagged as fraud?" → Agent lists 8 red flags detected
- "How did you calculate this forecast?" → Agent shows data sources and assumptions

---

### Capability 5: Proactive Intelligence

**Agent doesn't wait to be asked:**
- Morning: Sends cash position summary + forecast + recommended actions
- Alert: Notifies when payment settles, when approval needed, when fraud detected
- Insight: "I noticed your EUR payments have increased 40% this quarter; should we review hedging strategy?"
- Reminder: "Your Deutsche Bank KYC review is due in 15 days; would you like me to prepare the documentation?"

**Learning from patterns:**
- User checks balances every morning at 9am → Agent proactively sends summary at 9am
- User always pays Acme mid-month → Agent suggests: "Pay Acme Corp? $52K invoice pending"
- User delays vendor payments when cash tight → Agent suggests: "Cash tight on 3/19; delay these 3 payments?"

---

## SECTION IV: WORKFLOW COVERAGE SUMMARY

### 77 Workflows Mapped to Agentic Patterns

| Pattern | # Workflows | Automation % | Examples |
|---------|-------------|--------------|----------|
| **Query** | 18 | 85-95% | Balances, transaction search, payment status, reporting |
| **Execution** | 28 | 50-85% | Payments, FX trades, cash concentration, approvals |
| **Monitoring** | 12 | 90% | Forecasting, fraud detection, investigation tracking, sweep monitoring |
| **Advisory** | 11 | 30-60% | FX hedging, bank review, working capital, ESG strategy |
| **Approval** | 8 | 70% | Payment approvals, exception decisioning, access requests |

**Total automation potential: 60-80% across all workflows**

(vs. current 10-20% automation via rule-based tools)

---

### High-Value Opportunities (Biggest Impact)

**Ranked by: Pain Level × Frequency × Automation Potential**

1. **Multi-bank balance aggregation (2.1.1)** - 95% automation, multiple daily uses, universal pain
2. **Short-term cash forecasting (2.2.1)** - 60% automation, 93% cost impact, daily use
3. **Payment status inquiry (1.2.1)** - 85% automation, primary call driver, multiple daily uses
4. **Payment approval (1.1.5)** - 70% automation, daily pain, multi-portal friction
5. **Cross-border wire (1.1.2)** - 50% automation, high complexity, informational black holes
6. **ACH batch payments (1.1.3)** - 75% automation, file errors, weekly pain
7. **Fraud detection (4.2.2)** - 90% automation, high risk, real-time prevention vs post-facto recovery
8. **Transaction search (2.3.1)** - 90% automation, daily use, multi-bank pain

---

## SECTION V: INTERACTION DESIGN PRINCIPLES

### Principle 1: Progressive Disclosure

**Start simple, add detail on request:**

**User:** "What's my cash position?"

**Agent (summary first):**
```
Total: $5,026,500 (USD equivalent)
  USD: $2,450,000
  EUR: €1,800,000 ($1,944,000)
  GBP: £500,000 ($632,500)

[View by bank] [View by entity] [View details]
```

**User:** "View by bank"

**Agent (more detail):**
```
Cash by Bank:
  Wells Fargo: $1,200,000 (USD Operating)
  Chase: $800,000 (USD Payroll)
  BofA: $450,000 (USD Investment)
  Deutsche Bank: €1,800,000 (EUR Operating)
  Barclays: £500,000 (GBP Operating)

[View account details] [View intraday changes] [Export]
```

---

### Principle 2: Conversational Shortcuts

**Allow natural language shortcuts:**
- "Pay Acme" → Agent infers: Acme Corp, usual amount (~$50K), usual account, usual approver
- "Cash?" → Agent infers: User wants cash position summary
- "Status on Frankfurt wire" → Agent infers: User wants status of recent EUR payment to Germany

**Agent learns shortcuts:**
- User says "Pay rent" → Agent learns this means: $5K wire to Landlord LLC, Wells Fargo account, 1st of month
- Next month: Agent proactively suggests "Pay rent? Due 4/1"

---

### Principle 3: Graceful Error Handling

**When agent is uncertain, ask rather than guess:**

**User:** "Pay Acme $50K"

**Agent:**
```
I found 2 Acme entities in your beneficiary database:

1. Acme Corporation (Chicago, IL)
   • Account: ...5678 at Chase
   • Last paid: 2/15/2024 ($48,000)
   • Payment frequency: Monthly

2. Acme Manufacturing (Toronto, ON)
   • Account: ...9012 at RBC
   • Last paid: 1/20/2024 (CAD $12,000)
   • Payment frequency: Quarterly

Which one? Or [Add new Acme beneficiary]
```

---

### Principle 4: Undo / Modify

**Allow modification before execution:**

**Agent:** "Wire to Acme Corp planned: $50K, today, Wells Fargo account. [Confirm]"

**User:** "Change to tomorrow"

**Agent:** "✓ Updated: Value date changed to 3/16/2024. [Confirm]"

**After execution, allow cancellation if possible:**

**Agent:** "✓ Wire submitted for approval. [Cancel payment] (available until approved)"

**After approval:**

**Agent:** "✓ Wire approved and released. Cancel no longer available (payment in-flight). [Track status]"

---

### Principle 5: Multi-Modal Consistency

**Same workflow, different modalities:**

**Text (desktop):**
```
User: "What's my cash position?"
Agent: [Detailed table with balances by currency, bank, account]
```

**Voice (mobile, hands-free):**
```
User: "What's my cash position?"
Agent (spoken): "Your total cash position is five point zero million dollars.
Two point four million in USD, one point nine million Euro equivalent, and
six hundred thirty thousand pounds equivalent. Would you like details?"
```

**Spatial (Apple Vision Pro):**
```
[User sees 3D workspace]
- Center: Large display showing $5.0M total
- Left: USD accounts (Wells Fargo, Chase, BofA) positioned spatially
- Right: EUR account (Deutsche Bank), GBP account (Barclays)
- Floating notifications: Pending approvals, cash forecast alert
[User can tap accounts to drill down, gesture to approve payments]
```

---

## SECTION VI: IMPLEMENTATION CONSIDERATIONS

### Technical Architecture (Conceptual)

**Agent Core Components:**
1. **NLP / Intent Parser** - Understands user input (OpenAI GPT-4, Claude, etc.)
2. **Workflow Orchestrator** - Maps intent to workflow type (1.1.1, 2.1.1, etc.)
3. **Data Aggregation Layer** - Queries all banks, ERP, TMS via APIs
4. **Validation Engine** - Checks limits, policies, balances, approvals
5. **Execution Engine** - Submits payments, routes approvals, tracks status
6. **Monitoring Engine** - Continuously watches for alerts, variances, fraud
7. **Learning Engine** - Stores preferences, improves suggestions over time
8. **Explainability Module** - Generates rationale for every recommendation

**Integration Requirements:**
- Bank APIs (Plaid, Yodlee, or direct bank APIs for balance, payments, status)
- ERP integration (SAP, Oracle, NetSuite for invoices, POs, accounting)
- TMS integration (Kyriba, FIS, ION for treasury data)
- Communication (email, push notifications, Teams/Slack, phone)
- Identity / SSO (Okta, Azure AD for authentication)
- Fraud systems (BioCatch, SAS Fraud for behavioral analytics)

---

### Safety & Security

**Dual Control Enforcement:**
- Agent NEVER bypasses maker-checker
- All approvals explicitly routed to authorized approvers
- Audit trail: Every action logged (who, what, when, where, how)

**Limit Enforcement:**
- Agent aware of user's limits (payment amount, account access, approval authority)
- Will not suggest or execute actions beyond user's authority
- Gracefully escalates when needed

**Explainability:**
- Every recommendation tagged with rationale
- User can query "why?" for any suggestion
- Policy references always provided

**Fraud Prevention:**
- Real-time behavioral analytics (detect anomalies)
- Multi-factor authentication for high-risk actions
- Automatic blocking when fraud confidence >95%

**Data Security:**
- End-to-end encryption for all communications
- API credentials secured (OAuth, tokenization)
- No storage of sensitive data (account numbers, routing numbers) in plain text
- Compliance: SOC 2, PCI-DSS where applicable

---

### User Experience Principles

**Transparency:**
- Agent shows what it's doing: "Checking balances across 5 banks..."
- Agent explains delays: "Waiting for Bank A to respond (typically <5 sec)..."

**Control:**
- User can override any suggestion
- User can cancel any action before execution
- User can configure verbosity level (brief vs detailed responses)

**Trust:**
- Agent admits uncertainty: "I'm not sure which Acme entity you mean; please clarify"
- Agent shows confidence scores: "95% confident this is fraud"
- Agent provides alternatives: "Or you can [alternative]"

**Delight:**
- Agent surprises with proactive insights: "I noticed your EUR exposure increased; want to review hedging?"
- Agent saves time: 60-second approval vs 15-minute traditional flow
- Agent prevents errors: Auto-fix payment file errors vs manual fix-and-reupload

---

**End of Agentic Interaction Mapping**

**Next Document:** `05_design-implications.md` - Conceptual multimodal system design for commercial banking agent

---

## APPENDIX: QUICK REFERENCE - WORKFLOW TO PATTERN MAPPING

### Query Pattern (18 workflows)
2.1.1 Multi-Bank Balances, 2.1.2 Intraday Monitoring, 2.1.3 Historical Reporting, 2.2.3 Variance Analysis, 2.3.1 Transaction Search, 2.4.2 Internal Reporting, 1.2.1 Payment Status, 1.4.1 Spot FX (quote), 3.3.1 Service Request Status, [+9 more]

### Execution Pattern (28 workflows)
1.1.1 Domestic Wire, 1.1.2 Cross-Border Wire, 1.1.3 ACH Batch, 1.1.4 Template Payment, 1.4.1 Spot FX (execute), 1.4.2 Forward FX, 1.5.1 Cash Concentration, 1.5.2 Intercompany Loan, 3.1.1 User Onboarding, 3.2.1 Account Opening, [+18 more]

### Monitoring Pattern (12 workflows)
2.2.1 Short-Term Forecast, 2.2.2 Long-Term Forecast, 2.1.2 Intraday Monitoring, 4.2.2 Fraud Detection, 1.2.2 Payment Investigation (tracking), 1.5.1 Sweep Monitoring, [+6 more]

### Advisory Pattern (11 workflows)
1.4.2 Forward FX (strategy), 2.2.2 Long-Term Forecast (scenario), 4.1.1 Bank Relationship Review, 4.1.2 Treasury Tech Selection, 4.1.3 Working Capital Optimization, 4.2.1 ESG Strategy, [+5 more]

### Approval Pattern (8 workflows)
1.1.5 Payment Approval, 1.3.1 Positive Pay (Check), 1.3.2 ACH Debit Block, 3.1.1 User Access (approval), 3.2.1 Account Opening (approval), [+3 more]

---

**Sources Referenced:** All 32 sources from `01_sources.md`; 77 workflows from `03_workflow-taxonomy.md`; user needs from `02_user-needs-summary.md`

**Document Status:** ✅ Complete
**Word Count:** ~12,000 words
**Workflows Mapped:** 77/77
**Next Step:** Proceed to `05_design-implications.md`
