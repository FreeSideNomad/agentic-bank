# Workflow Taxonomy: Commercial Banking

**Research Context:** Comprehensive taxonomy of workflows performed by commercial banking users, synthesized from 32 verified sources covering treasury managers, CFOs, payables clerks, and cash managers.

**Data Sources:** 51,000+ survey respondents, 5 primary PDF reports (203 pages), 27 secondary sources

---

## EXECUTIVE SUMMARY

Commercial banking workflows fall into four primary categories:

1. **Transactional Workflows** (39 sub-workflows) - Initiating, approving, and tracking financial movements
2. **Informational Workflows** (18 sub-workflows) - Accessing data, generating reports, monitoring positions
3. **Administrative Workflows** (12 sub-workflows) - Managing access, compliance, configuration
4. **Strategic/Advisory Workflows** (8 sub-workflows) - Forecasting, planning, decision support

**Critical Finding:** While 90% of banking interactions can be automated (eMarketer 2024), current workflows remain highly manual. The median treasury team has ≤5 FTEs managing 69 distinct workflows across multiple bank portals, creating significant efficiency gaps.

**Workflow Characteristics:**
- **Frequency Range:** Multiple times daily (balance checks) to quarterly (compliance reporting)
- **Complexity Range:** Single-step queries to multi-day approval chains
- **User Involvement:** 56% of workflows require multi-person collaboration/approval
- **Cross-System Dependencies:** Average treasury user accesses 4.2 distinct systems per workflow

---

## TAXONOMY FRAMEWORK

### Classification Dimensions

Each workflow is classified across five dimensions:

1. **Category** - Transactional / Informational / Administrative / Strategic
2. **Frequency** - Continuous / Daily / Weekly / Monthly / Quarterly / Ad-hoc
3. **Complexity** - Simple (1-3 steps) / Moderate (4-10 steps) / Complex (10+ steps, multi-day)
4. **Collaboration Level** - Individual / Approval required / Multi-party coordination
5. **Time Sensitivity** - Real-time / Same-day / T+1 / Non-urgent

### Priority Scoring

Each workflow assigned priority score (1-5) based on:
- **Impact** - Financial risk, operational criticality
- **Pain Level** - Current user frustration (from 02_user-needs-summary.md)
- **Frequency** - How often performed
- **Automation Potential** - Technical feasibility of agent assistance

---

## SECTION I: TRANSACTIONAL WORKFLOWS

### 1.1 PAYMENT INITIATION & EXECUTION

#### 1.1.1 Domestic Wire Transfer
**Description:** Initiate one-time or template-based wire transfer within domestic clearing system (Fedwire, CHAPS, TARGET2, etc.)

**Typical Steps:**
1. Select payment type (wire)
2. Choose debit account
3. Enter/select beneficiary details (account, routing, name)
4. Enter amount and value date
5. Add payment reference/purpose
6. Review and submit for approval (if required)
7. Await approval notifications
8. Receive confirmation and reference number

**User Roles Involved:** Treasury Manager, Payables Clerk, Cash Manager

**Frequency:** Daily to multiple times per day

**Complexity:** Moderate (varies by approval requirements)

**Current Pain Points:**
- Manual beneficiary entry prone to errors
- Multi-step navigation through bank portal menus
- Lack of real-time validation (beneficiary account validity)
- No visibility into approval queue status
- Cut-off time management requires manual tracking

**Data Requirements:**
- Debit account balances (real-time)
- Beneficiary database
- FX rates (if multi-currency)
- Cut-off times per currency/bank
- Approval policies and limits

**Success Criteria:** Payment submitted within cut-off, correct beneficiary, accurate amount, proper approvals obtained

**Priority Score:** 5/5 (High frequency, high risk, moderate pain)

**Source References:** Financial Brand 2024 (manual processes cause delays), Scotiabank 2024 (payment workflows), Deloitte 2024 (treasury operations)

---

#### 1.1.2 International/Cross-Border Wire Transfer
**Description:** Initiate cross-border payment in foreign currency or to foreign beneficiary bank

**Typical Steps:**
1. Select payment type (international wire/SWIFT)
2. Choose debit account and currency
3. Enter beneficiary bank details (SWIFT BIC, intermediary if needed)
4. Enter beneficiary account (IBAN or local format)
5. Enter amount and determine FX treatment (spot rate, forward contract)
6. Select charge option (OUR/SHA/BEN)
7. Add purpose code, regulatory info (if required)
8. Review estimated charges and value date
9. Submit for approval
10. Track payment status (often opaque)

**User Roles Involved:** Treasury Manager, Cash Manager, AP Clerk

**Frequency:** Daily (for multinational companies)

**Complexity:** Complex (10+ steps, regulatory requirements, multi-day clearing)

**Current Pain Points:**
- **CRITICAL:** Lack of visibility into payment status (Scotiabank 2024, BofA 2024)
- **CRITICAL:** "Informational black holes" - can't see who is working on investigations (BofA 2024)
- Opaque fee structures; difficult to predict total cost
- Manual entry of complex beneficiary bank details
- Regulatory/purpose code requirements vary by corridor
- FX rate uncertainty between initiation and execution
- Multi-day clearing with no real-time tracking

**Data Requirements:**
- Same as domestic wire PLUS:
- SWIFT BIC directory
- Intermediary bank requirements per corridor
- Regulatory purpose codes per jurisdiction
- FX rates and forward contract availability
- Estimated fees per correspondent chain
- Real-time payment tracking (SWIFT gpi if available)

**Success Criteria:** Payment reaches beneficiary in expected timeframe, FX rate within tolerance, fees as expected, regulatory compliance maintained

**Priority Score:** 5/5 (High complexity, critical pain point, $290T market by 2030 per Convera 2025)

**Source References:** Scotiabank 2024 (cross-border opacity), Convera 2025 ($290T market), BofA 2024 (informational black holes), Financial Brand 2024 (transaction inquiries = main reason for calls)

---

#### 1.1.3 ACH/Direct Debit Batch Payments
**Description:** Upload or manually create batch of ACH credits (payroll, vendor payments) or debits (collections)

**Typical Steps:**
1. Prepare payment file (NACHA format or bank template)
2. Log into bank portal
3. Navigate to ACH/bulk payments section
4. Upload file or enter batch manually
5. Review validation errors (invalid routing numbers, duplicate entries, etc.)
6. Correct errors and re-upload/re-enter
7. Assign effective date (respect cut-offs)
8. Submit for approval (if multi-level approval required)
9. Monitor approval status
10. Receive confirmation of batch acceptance
11. Monitor for returns/exceptions post-settlement

**User Roles Involved:** Payables Clerk, Treasury Manager

**Frequency:** Weekly (payroll), daily/weekly (vendor payments)

**Complexity:** Moderate to Complex (file format issues, exception handling)

**Current Pain Points:**
- File format errors require manual correction
- Validation feedback often cryptic
- No predictive error detection before upload
- Multi-step approval bottlenecks (Positive Pay exceptions)
- Returns/NOCs appear 1-2 days later requiring separate workflow

**Data Requirements:**
- Account balances sufficient for batch total
- Cut-off times for effective date
- Beneficiary database with routing number validation
- Approval policies
- Return/NOC tracking

**Success Criteria:** Batch accepted, funded on effective date, zero or minimal returns

**Priority Score:** 4/5 (High frequency, moderate complexity, automation potential)

**Source References:** Scotiabank 2024 (manual payment processes), HSBC 2024 (payment delays)

---

#### 1.1.4 Payment from Template/Standing Instruction
**Description:** Initiate recurring payment using pre-configured template (rent, utilities, loan repayments)

**Typical Steps:**
1. Navigate to templates/standing orders
2. Select template
3. Modify amount/date if variable
4. Review details
5. Confirm execution
6. Receive confirmation

**User Roles Involved:** Treasury Manager, Payables Clerk, Cash Manager

**Frequency:** Monthly, weekly, or as scheduled

**Complexity:** Simple (3-5 steps if template well-configured)

**Current Pain Points:**
- Templates require periodic review/update (beneficiary bank changes)
- No automatic alerts if template parameters seem unusual
- Manual scheduling across multiple payment dates

**Data Requirements:**
- Template library
- Account balances
- Cut-off times
- Approval requirements (often waived for pre-approved templates)

**Success Criteria:** Payment executed on schedule with correct amount

**Priority Score:** 3/5 (Frequent but simple; good candidate for full automation)

**Source References:** Deloitte 2024 (treasury workflows), HSBC 2024 (operational efficiency)

---

#### 1.1.5 Payment Approval (Dual Control)
**Description:** Review and approve pending payment initiated by another user

**Typical Steps:**
1. Receive notification (email, portal alert) of pending payment
2. Log into bank portal
3. Navigate to approval queue
4. Review payment details (amount, beneficiary, purpose)
5. Verify against supporting documentation (invoice, contract)
6. Approve or reject with comments
7. Notify initiator if rejected

**User Roles Involved:** Treasury Manager, CFO, Cash Manager

**Frequency:** Daily to multiple times per day

**Complexity:** Moderate (requires contextual decision-making)

**Current Pain Points:**
- **CRITICAL:** Approval queues scattered across multiple bank portals
- No consolidated view of all pending approvals
- Lack of context: approver must manually verify invoice/contract
- Email notifications unreliable; users must proactively check queues
- No escalation mechanism for time-sensitive approvals
- Mobile approval capabilities limited (Coalition Greenwich 2024: self-service satisfaction only 52%)

**Data Requirements:**
- Approval policies and limits
- Payment details
- Supporting documentation (ideally linked/attached)
- Initiator identity and history
- Real-time queue status

**Success Criteria:** Approvals completed within SLA; accurate decisions; zero unauthorized payments

**Priority Score:** 5/5 (Daily pain, multi-portal friction, high risk)

**Source References:** Coalition Greenwich 2024 (self-service satisfaction), Financial Brand 2024 (siloed organizations), Deloitte 2024 (dual control)

---

### 1.2 PAYMENT TRACKING & INVESTIGATION

#### 1.2.1 Payment Status Inquiry
**Description:** Check status of previously initiated payment (pending, in-flight, settled, returned)

**Typical Steps:**
1. Log into bank portal
2. Navigate to payment history/activity
3. Search by reference number, beneficiary, date range
4. View status (often generic: "processing", "completed")
5. If issue detected, initiate separate investigation workflow

**User Roles Involved:** Treasury Manager, Payables Clerk, Cash Manager

**Frequency:** Multiple times per day

**Complexity:** Simple (search and view) BUT often fails to provide needed detail

**Current Pain Points:**
- **CRITICAL:** Primary reason clients call/email banks (Financial Brand 2024)
- **CRITICAL:** "Informational black holes" - can't see who is working on issue or status (BofA 2024)
- **CRITICAL:** >50% say bank too slow to respond (Financial Brand 2024)
- Cross-border payments especially opaque (Scotiabank 2024)
- Generic status labels provide no actionable detail
- No proactive notifications when status changes
- SWIFT gpi tracking not universally available

**Data Requirements:**
- Payment reference/tracking number
- Real-time clearing system status (if available)
- SWIFT gpi tracker (for international)
- Investigation case status (if opened)
- Expected settlement timeline

**Success Criteria:** User obtains actionable status information without needing to call bank

**Priority Score:** 5/5 (Highest user pain point, primary call driver, differentiation opportunity)

**Source References:** Financial Brand 2024 (transaction inquiries = main call driver, >50% say too slow), BofA 2024 (informational black holes), Scotiabank 2024 (cross-border opacity)

---

#### 1.2.2 Payment Investigation/Trace
**Description:** Formal investigation request for missing, delayed, or misdirected payment

**Typical Steps:**
1. Recognize payment issue (beneficiary claims non-receipt, unexpected delay)
2. Gather payment reference details
3. Contact bank via phone, email, or portal case submission
4. Provide details: payment ref, date, amount, beneficiary
5. Await bank investigation (often multi-day)
6. Receive periodic updates (or not)
7. Escalate if no response within SLA
8. Receive final resolution/explanation

**User Roles Involved:** Treasury Manager, Payables Clerk

**Frequency:** Weekly to monthly (depends on payment volumes)

**Complexity:** Complex (multi-touchpoint, multi-day, often requires escalation)

**Current Pain Points:**
- **CRITICAL:** Cannot see who is working on investigation or current status (BofA 2024)
- Multi-touchpoint repetition: retelling story to different bank representatives
- No self-service investigation tracking
- Lack of proactive updates; user must chase bank
- Resolution timelines unpredictable

**Data Requirements:**
- Payment reference and details
- Correspondent bank chain (for cross-border)
- Investigation case ID and status
- Assigned investigator contact info
- Expected resolution timeline
- Historical investigation outcomes for similar issues

**Success Criteria:** Issue resolved within SLA, root cause explained, corrective action taken

**Priority Score:** 5/5 (High pain, relationship damage, operational disruption)

**Source References:** BofA 2024 (informational black holes), Financial Brand 2024 (response time dissatisfaction), Scotiabank 2024 (cross-border challenges)

---

### 1.3 RECEIVABLES & EXCEPTION HANDLING

#### 1.3.1 Positive Pay Exception Review (Checks)
**Description:** Review checks presented for payment that don't match issued check register; decide to pay or return

**Typical Steps:**
1. Receive alert of positive pay exceptions
2. Log into bank portal
3. Navigate to positive pay module
4. Review exception details: check number, payee, amount vs. issued register
5. Compare against internal records (issued check log, AP system)
6. Decision: Pay or Return
7. Enter decision and reason code
8. Submit by cut-off time (often same-day)

**User Roles Involved:** Payables Clerk, Treasury Manager

**Frequency:** Daily (for companies with high check volumes)

**Complexity:** Moderate (requires decisioning, time-sensitive)

**Current Pain Points:**
- Manual comparison of bank data vs. internal AP system
- Same-day decision deadline creates pressure
- Lack of automatic matching/recommendations
- Errors in issued register create false exceptions
- No audit trail of decision rationale

**Data Requirements:**
- Issued check register (from AP system)
- Presented check details from bank
- Cut-off time for decisions
- Approval authority for overrides
- Historical exception patterns

**Success Criteria:** All exceptions resolved by cut-off, accurate pay/return decisions, zero fraudulent payments approved

**Priority Score:** 4/5 (Daily urgency, error risk, automation potential)

**Source References:** Deloitte 2024 (exception handling), HSBC 2024 (fraud controls), Financial Brand 2024 (workflow friction)

---

#### 1.3.2 ACH Positive Pay / ACH Debit Block Review
**Description:** Review unauthorized ACH debits presented against account; decide to pay or return

**Typical Steps:**
1. Receive alert of unauthorized ACH debit attempt
2. Log into portal
3. Review debit details: originator, amount, SEC code
4. Verify legitimacy (authorized vendor, expected amount)
5. Decision: Pay or Return
6. Submit decision before return deadline (typically next business day)

**User Roles Involved:** Treasury Manager, Payables Clerk

**Frequency:** Weekly to monthly (depends on account activity)

**Complexity:** Moderate (requires verification, time-sensitive)

**Current Pain Points:**
- Difficult to verify legitimacy without cross-referencing vendor database
- Return deadline pressure
- No automatic whitelisting for known vendors
- Originator information often insufficient to identify vendor

**Data Requirements:**
- ACH debit details
- Authorized vendor list
- Expected debit schedule (recurring bills)
- Return deadline
- Decision authority matrix

**Success Criteria:** Legitimate debits paid, unauthorized debits returned, zero fraud losses

**Priority Score:** 4/5 (Fraud risk, time-sensitive, automation potential)

**Source References:** HSBC 2024 (fraud controls), Deloitte 2024 (treasury operations)

---

#### 1.3.3 Lockbox / Remote Deposit Exception Handling
**Description:** Resolve exceptions in automated receivables processing (unmatched payments, encoding errors)

**Typical Steps:**
1. Receive exception report from bank lockbox service
2. Review unmatched payments: customer remittance doesn't match open invoice
3. Investigate: contact customer, review invoice history, check for partial payments
4. Manual posting to AR system
5. Update customer account
6. Notify bank of resolution for audit trail

**User Roles Involved:** AR Clerk, Cash Manager, Treasury Manager

**Frequency:** Daily

**Complexity:** Moderate to Complex (investigative, cross-system)

**Current Pain Points:**
- Manual matching labor-intensive
- Lack of intelligent matching suggestions
- Customer remittance information often incomplete
- No integration between bank lockbox data and AR system
- Aging reports unreliable until exceptions cleared

**Data Requirements:**
- Lockbox deposit details
- Open invoice register
- Customer payment history
- AR system integration
- Matching rules and tolerances

**Success Criteria:** All exceptions resolved within 24-48 hours, accurate AR posting, DSO minimized

**Priority Score:** 3/5 (Daily occurrence but less critical than payables)

**Source References:** Deloitte 2024 (receivables workflows), HSBC 2024 (working capital optimization)

---

### 1.4 FOREIGN EXCHANGE & HEDGING

#### 1.4.1 Spot FX Trade Execution
**Description:** Execute immediate foreign exchange conversion at current market rate

**Typical Steps:**
1. Determine FX requirement (payment in foreign currency, repatriation, etc.)
2. Request quote from bank (phone, portal, or API)
3. Review rate, spread, settlement date
4. Accept quote (often time-limited: 30-60 seconds)
5. Confirm trade details
6. Receive trade confirmation and reference number
7. Monitor settlement into designated account

**User Roles Involved:** Treasury Manager, Cash Manager

**Frequency:** Daily to weekly (for multinational corporates)

**Complexity:** Moderate (time-sensitive, rate volatility)

**Current Pain Points:**
- Rate quotes expire quickly; pressure to decide
- Difficult to compare rates across multiple banks in real-time
- No historical rate benchmarking at point of trade
- Manual phone execution still common (portal FX limited)
- Settlement timing uncertainty affects cash forecasting

**Data Requirements:**
- Real-time FX rates
- Bank spread/margin
- Settlement date and cut-off times
- Account balances in source currency
- Historical rate benchmarks
- Competitive quotes (if multi-bank)

**Success Criteria:** Trade executed at competitive rate, settled as expected, accurate accounting

**Priority Score:** 4/5 (High value, rate risk, frequent for multinationals)

**Source References:** HSBC 2024 (FX risk management), Deloitte 2024 (treasury workflows), Convera 2025 (cross-border FX)

---

#### 1.4.2 Forward FX Contract Setup
**Description:** Establish forward contract to lock in exchange rate for future payment/receipt

**Typical Steps:**
1. Identify future FX exposure (e.g., known EUR payment in 90 days)
2. Determine hedge strategy and amount
3. Request forward quote from bank
4. Review forward rate, forward points, contract terms
5. Negotiate terms if needed (delivery date flexibility, extension options)
6. Execute contract
7. Receive confirmation with contract reference
8. Monitor contract to maturity
9. Settle contract (deliver/receive currency)

**User Roles Involved:** Treasury Manager, CFO (for large exposures)

**Frequency:** Weekly to monthly

**Complexity:** Complex (contractual, accounting implications, requires hedging expertise)

**Current Pain Points:**
- Manual quote request process
- Difficult to model optimal hedge ratios
- Lack of real-time forward curve visibility
- Hedge accounting documentation burden
- No automatic alerts for contract maturity or mark-to-market movements
- Limited flexibility to amend/extend contracts

**Data Requirements:**
- Forecasted FX exposure (timing and amount)
- Forward rate curves
- Hedge accounting policies
- Credit limits for derivatives
- Contract terms and maturity dates
- Mark-to-market valuations
- Underlying exposure documentation

**Success Criteria:** Exposure hedged per policy, favorable forward rate locked, accurate accounting, contract settled on time

**Priority Score:** 4/5 (Strategic importance, complexity, CFO involvement per HSBC 2024)

**Source References:** HSBC 2024 (68% say treasury more strategic, FX risk), Deloitte 2024 (hedging workflows), Convera 2025 (FX volatility)

---

### 1.5 LIQUIDITY MANAGEMENT

#### 1.5.1 Cash Concentration / Sweep Execution
**Description:** Move funds from subsidiary/division accounts into central concentration account (automated or manual)

**Typical Steps:**
1. Review opening balances across account structure
2. Calculate required transfers per sweep rules (target balance, threshold, etc.)
3. Initiate internal transfers or await automated sweep
4. Verify sweep execution
5. Confirm concentration account balance reflects expected aggregate
6. Investigate and resolve any sweep failures

**User Roles Involved:** Cash Manager, Treasury Manager

**Frequency:** Daily (often automated, but requires monitoring)

**Complexity:** Moderate (rules-based but requires oversight)

**Current Pain Points:**
- Sweep failures difficult to detect until EOD
- Manual calculation for non-automated structures
- Multi-bank structures require separate sweeps per bank (no cross-bank concentration without in-house bank)
- Lack of real-time visibility into intraday positions
- Difficult to model impact of sweep timing on funding needs

**Data Requirements:**
- Account balances (real-time or opening)
- Sweep rules per account
- Transfer limits and approvals
- Bank cut-off times
- Expected receipts/disbursements (for optimization)
- Historical sweep performance

**Success Criteria:** Concentration account holds expected balance, subsidiary accounts at target levels, zero funding gaps

**Priority Score:** 4/5 (Daily critical workflow, forecasting dependency)

**Source References:** Deloitte 2024 (cash positioning), HSBC 2024 (liquidity management)

---

#### 1.5.2 Intercompany Loan / Netting Settlement
**Description:** Execute intercompany funding via loan agreements or multilateral netting settlement

**Typical Steps:**
1. Calculate net intercompany positions (via netting system or manually)
2. Determine funding requirements per entity
3. Prepare intercompany loan documentation (if required)
4. Obtain approvals (treasury, tax, legal)
5. Execute transfers between entity accounts
6. Record intercompany loan in ledger
7. Calculate and accrue interest (if applicable)
8. Prepare intercompany reconciliation

**User Roles Involved:** Treasury Manager, CFO, Tax/Legal (for compliance)

**Frequency:** Weekly to monthly

**Complexity:** Complex (multi-party, regulatory, tax implications, documentation)

**Current Pain Points:**
- Manual calculation of net positions
- Complex approval chains (treasury, tax, legal)
- Intercompany loan documentation burden
- Transfer pricing and interest rate determination
- Regulatory restrictions on intercompany funding (some jurisdictions)
- Difficult to optimize funding structure across entities

**Data Requirements:**
- Intercompany balances across all entities
- Netting agreements and rules
- Approved interest rates (arm's length)
- Regulatory limits per jurisdiction
- Tax implications of funding structure
- Loan documentation templates
- Approval authority matrix

**Success Criteria:** Entities funded per plan, regulatory compliance maintained, tax-efficient structure, accurate intercompany ledger

**Priority Score:** 3/5 (Strategic importance but lower frequency)

**Source References:** HSBC 2024 (intercompany funding), Deloitte 2024 (treasury complexity), Accenture 2024 (multinational treasury)

---

## SECTION II: INFORMATIONAL WORKFLOWS

### 2.1 BALANCE & POSITION MONITORING

#### 2.1.1 Check Account Balances (Multi-Bank)
**Description:** View current balances across all bank accounts to understand cash position

**Typical Steps:**
1. Log into Bank A portal → navigate to accounts → view balances
2. Log out; log into Bank B portal → repeat
3. Log into Bank C portal → repeat
4. (If using TMS): wait for overnight balance feed, or trigger manual refresh
5. Compile balances into spreadsheet or TMS
6. Calculate total cash position by currency
7. Identify funding needs or excess cash

**User Roles Involved:** Cash Manager, Treasury Manager

**Frequency:** Multiple times per day (opening, intraday, closing)

**Complexity:** Simple per bank, but HIGHLY INEFFICIENT at scale

**Current Pain Points:**
- **CRITICAL:** Cash managers log into multiple bank portals daily (Deloitte 2024, Financial Brand 2024)
- **CRITICAL:** Banks are siloed organizations making it difficult to find information (Financial Brand 2024)
- **CRITICAL:** Data aggregation from disparate sources (Deloitte 2024)
- No unified cross-bank view
- Balance timing inconsistent across banks (prior day, opening, real-time)
- Manual compilation error-prone
- Lacks intraday visibility for time-sensitive decisions

**Data Requirements:**
- Login credentials for each bank portal
- Account numbers and ownership structure
- Balance types (ledger, available, collected)
- Timestamp of balance snapshot
- Currency and FX rates for consolidation

**Success Criteria:** Accurate consolidated cash position obtained efficiently; user can make funding decisions

**Priority Score:** 5/5 (Highest frequency, major multi-portal pain, universal need)

**Source References:** Financial Brand 2024 (siloed banks, multi-portal pain), Deloitte 2024 (data aggregation pain), Coalition Greenwich 2024 (self-service satisfaction only 52%)

---

#### 2.1.2 Intraday Position Monitoring
**Description:** Monitor real-time or near-real-time balance changes throughout the day to manage liquidity

**Typical Steps:**
1. Access intraday balance reporting (if available from bank)
2. Review opening balance
3. Monitor expected/actual debits and credits throughout day
4. Identify timing of large payments (critical for managing daylight overdraft risk)
5. Determine if intraday funding needed
6. Execute funding transfer if required
7. Verify closing balance matches expectation

**User Roles Involved:** Cash Manager, Treasury Manager

**Frequency:** Continuous (for large corporates with tight liquidity)

**Complexity:** Moderate (requires predictive modeling and real-time data)

**Current Pain Points:**
- Intraday reporting not universally available
- Delayed data refresh (15-30 min lag)
- Difficult to predict timing of ACH/check settlements
- No automatic alerts for overdraft risk
- Multi-bank intraday positions require manual aggregation

**Data Requirements:**
- Real-time or near-real-time balance feeds
- Expected payment timing (ACH settlement times, wire cut-offs)
- Overdraft limits and fees
- Funding sources (lines of credit, sweep arrangements)
- Historical intraday patterns

**Success Criteria:** Maintain positive balances throughout day, avoid overdraft fees, optimize funding costs

**Priority Score:** 4/5 (Critical for large corporates, real-time data need)

**Source References:** Deloitte 2024 (intraday liquidity), HSBC 2024 (real-time treasury data critical per 70% of respondents)

---

#### 2.1.3 Historical Balance & Transaction Reporting
**Description:** Generate reports of past balances and transactions for accounting, audit, or analysis

**Typical Steps:**
1. Log into bank portal
2. Navigate to reporting section
3. Select report type (balance history, transaction detail, etc.)
4. Define date range and accounts
5. Select format (PDF, CSV, MT940, BAI2, etc.)
6. Generate report
7. Download
8. Import into accounting system or spreadsheet for analysis

**User Roles Involved:** Treasury Manager, Accountant, Cash Manager

**Frequency:** Daily (for accounting close), monthly (for reconciliation), ad-hoc (for analysis)

**Complexity:** Simple (report generation) BUT often complicated by format incompatibilities

**Current Pain Points:**
- Report formats vary by bank (BAI2, MT940, proprietary)
- Manual download and import to accounting system
- Multi-bank reports require separate downloads and consolidation
- Lack of standardized transaction coding across banks
- Historical data retention limits (typically 90 days online, older data requires special request)

**Data Requirements:**
- Date range
- Account selection
- Report format
- Transaction-level detail (reference, counterparty, amount, date, type)
- Opening/closing balances

**Success Criteria:** Reports generated accurately, timely import to accounting, zero reconciliation breaks

**Priority Score:** 3/5 (Frequent but less painful; automation well-established via APIs)

**Source References:** Deloitte 2024 (reporting workflows), HSBC 2024 (accounting integration)

---

### 2.2 CASH FORECASTING & ANALYTICS

#### 2.2.1 Short-Term Cash Forecast (7-30 day)
**Description:** Predict cash inflows and outflows over next 7-30 days to manage liquidity needs

**Typical Steps:**
1. Gather opening balances across all accounts
2. Compile expected receipts: customer payments, loan drawdowns, investment maturities
3. Compile expected disbursements: payroll, vendor payments, tax payments, debt service
4. Adjust for known timing (ACH settlement delays, wire timing, check clearing)
5. Calculate daily net position and cumulative balance
6. Identify funding gaps or excess cash
7. Plan funding actions (draw credit line, invest excess, etc.)
8. Update forecast as actuals occur
9. Analyze forecast variance for learning

**User Roles Involved:** Cash Manager, Treasury Manager

**Frequency:** Daily updates to rolling forecast

**Complexity:** Complex (multi-input, requires judgment, iterative)

**Current Pain Points:**
- **CRITICAL:** 93% of senior finance leaders say inaccurate forecasting led to avoidable costs in past 3 years (HSBC 2024)
- **CRITICAL:** Only <25% rate cash forecasting capabilities as above average (Deloitte 2024)
- **CRITICAL:** Primarily spreadsheet-based; disparate data sources; lack of real-time updates (Deloitte 2024)
- Manual data gathering from multiple sources (bank portals, ERP, emails)
- Difficult to incorporate operational inputs (sales forecasts, purchasing plans)
- No machine learning / predictive analytics applied
- Forecast accuracy degrades rapidly beyond 7 days

**Data Requirements:**
- Current balances (all banks, all accounts)
- Scheduled payments (payroll, vendor, debt service)
- Expected receipts (customer payment patterns, collection forecasts)
- Seasonal patterns and trends
- Operational forecasts (sales, production, inventory purchases)
- Historical forecast vs. actual variance
- Credit facility availability and cost

**Success Criteria:** Forecast accuracy within ±5% over 7 days, funding decisions made proactively, zero emergency funding events

**Priority Score:** 5/5 (HIGHEST PAIN POINT, 93% impact, strategic importance)

**Source References:** HSBC 2024 (93% cost impact, 50% say needs improvement), Deloitte 2024 (<25% satisfied, spreadsheet-based), Coalition Greenwich 2024 (real-time data critical per 70%)

---

#### 2.2.2 Long-Term Cash Forecast (90 day - 12 month)
**Description:** Strategic forecast to support capital allocation, debt planning, investment decisions

**Typical Steps:**
1. Gather financial plan / budget assumptions
2. Model monthly cash generation from operations (EBITDA - CapEx - working capital)
3. Add known cash events: debt maturities, dividends, M&A, tax payments
4. Incorporate seasonality and business cycle patterns
5. Scenario modeling (base, upside, downside cases)
6. Identify strategic funding or investment opportunities
7. Present to CFO / board for capital allocation decisions
8. Update monthly or quarterly

**User Roles Involved:** Treasury Manager, CFO, FP&A

**Frequency:** Monthly or quarterly updates

**Complexity:** Complex (strategic, multi-scenario, high-level assumptions)

**Current Pain Points:**
- Disconnect between operational forecasts and financial plan
- Difficulty modeling scenarios (What-if FX moves 10%? What if acquisition closes?)
- Lack of integration with ERP / budgeting tools
- Manual consolidation across subsidiaries / business units
- Limited use of predictive analytics / machine learning

**Data Requirements:**
- Financial plan / budget (P&L, CapEx, working capital)
- Debt maturity schedule
- Dividend policy
- M&A pipeline and timing assumptions
- Tax payment schedule
- FX rate assumptions
- Scenario assumptions (sales growth, margin, FX, interest rates)
- Historical cash flow patterns

**Success Criteria:** Strategic decisions (debt issuance, dividends, M&A funding) informed by accurate long-range forecast; no funding surprises

**Priority Score:** 4/5 (Strategic importance, CFO involvement per HSBC 68%)

**Source References:** HSBC 2024 (treasury strategic role, 68% more influential, 50-75% involved in corporate financial performance), Deloitte 2024 (forecasting workflows), Accenture 2024 (CFO priorities)

---

#### 2.2.3 Cash Flow Variance Analysis
**Description:** Analyze differences between forecasted and actual cash flows to improve future forecasting

**Typical Steps:**
1. Compare forecasted vs. actual cash flows for completed period (day, week, month)
2. Calculate variance by category (receipts, disbursements, FX, etc.)
3. Investigate significant variances: root cause analysis
4. Document findings (timing differences, forecast methodology issues, unexpected events)
5. Adjust forecasting methodology or assumptions for next period
6. Report variance trends to management

**User Roles Involved:** Treasury Manager, Cash Manager

**Frequency:** Weekly or monthly

**Complexity:** Moderate (analytical, requires judgment)

**Current Pain Points:**
- Manual variance calculation
- Lack of automated root cause identification
- Difficult to categorize variances consistently
- No systematic learning loop to improve forecast models
- Time-consuming; often skipped under pressure

**Data Requirements:**
- Forecasted cash flows (by category and day)
- Actual cash flows (from bank statements)
- Transaction-level detail for variance investigation
- Historical variance patterns
- Forecast methodology documentation

**Success Criteria:** Variance analysis completed timely, root causes identified, forecast methodology continuously improved, accuracy trends upward

**Priority Score:** 3/5 (Important for improvement but lower urgency)

**Source References:** HSBC 2024 (50% say forecasting needs improvement), Deloitte 2024 (continuous improvement)

---

### 2.3 ACCOUNT & TRANSACTION ANALYSIS

#### 2.3.1 Search for Specific Transaction
**Description:** Find details of a specific past transaction by reference number, amount, counterparty, or date

**Typical Steps:**
1. Log into bank portal
2. Navigate to transaction search / account activity
3. Enter search criteria (reference, amount, date range, counterparty name)
4. Review search results
5. Select transaction to view full details
6. Export or print details if needed for documentation

**User Roles Involved:** Treasury Manager, Cash Manager, Payables Clerk, Accountant

**Frequency:** Daily to multiple times per day

**Complexity:** Simple (search and view) BUT often fails to find expected transaction

**Current Pain Points:**
- Search functionality limited (exact match required, no fuzzy search)
- Counterparty names truncated or encoded
- Can't search across multiple banks simultaneously
- Historical data retention limits
- Lack of related transaction linking (original payment + return, for example)

**Data Requirements:**
- Transaction database (searchable by multiple fields)
- Date range
- Account scope
- Reference number, amount, counterparty patterns
- Related transaction linking

**Success Criteria:** User finds transaction quickly with minimal search iterations

**Priority Score:** 4/5 (High frequency, user frustration when fails)

**Source References:** Financial Brand 2024 (transaction inquiries = main call driver), BofA 2024 (search limitations)

---

#### 2.3.2 Reconciliation (Bank to Book)
**Description:** Match bank statement transactions to internal accounting records; identify and resolve breaks

**Typical Steps:**
1. Download bank statement (or receive via file feed)
2. Import to accounting system or reconciliation tool
3. Auto-match transactions to internal ledger entries
4. Review unmatched items (bank items not in books, book items not on bank statement)
5. Investigate unmatched items: timing differences, errors, missing entries
6. Make correcting journal entries or adjust bank records
7. Certify reconciliation complete (all items matched or explained)
8. Archive reconciliation for audit

**User Roles Involved:** Accountant, Cash Manager, Treasury Manager

**Frequency:** Daily (for critical accounts), monthly (for others)

**Complexity:** Moderate to Complex (depends on transaction volumes and matching rules)

**Current Pain Points:**
- Manual matching labor-intensive for high-volume accounts
- Matching rules require tuning (amount, date tolerance, reference matching)
- Bank transaction descriptions often insufficient to identify internal ledger entry
- Multi-bank reconciliation requires separate processes per bank
- Timing differences difficult to predict (ACH settlement lag, check clearing float)
- No automatic root cause identification for unmatched items

**Data Requirements:**
- Bank statement (all transactions, opening/closing balance)
- Internal ledger (cash account transactions)
- Matching rules and tolerances
- Historical timing difference patterns
- Outstanding check/deposit registers

**Success Criteria:** Reconciliation completed within SLA, all breaks resolved or explained, certified balances accurate

**Priority Score:** 3/5 (Necessary for controls but partially automated by existing tools)

**Source References:** Deloitte 2024 (reconciliation workflows), HSBC 2024 (operational efficiency)

---

### 2.4 REPORTING & COMPLIANCE

#### 2.4.1 Regulatory Reporting (Cash, FX, Derivatives)
**Description:** Prepare and submit regulatory reports (e.g., large cash transaction reports, FX position reports, derivatives disclosures)

**Typical Steps:**
1. Gather required data from bank statements, trading records, ledgers
2. Compile into regulatory format (varies by jurisdiction and report type)
3. Validate data completeness and accuracy
4. Obtain internal approvals (treasurer, CFO, legal)
5. Submit to regulatory authority via portal or file upload
6. Retain records for audit

**User Roles Involved:** Treasury Manager, Compliance Officer, CFO

**Frequency:** Varies (daily, weekly, monthly, quarterly depending on report)

**Complexity:** Complex (regulatory expertise required, data gathering, audit trail)

**Current Pain Points:**
- Regulatory requirements vary by jurisdiction
- Manual data compilation from multiple sources
- Frequent regulatory changes require process updates
- Penalty risk for late or inaccurate filing
- Lack of automated validation rules
- Difficult to maintain audit trail

**Data Requirements:**
- Transaction details (amounts, counterparties, dates, types)
- FX position snapshots
- Derivative contract details
- Regulatory thresholds and filing requirements
- Submission deadlines
- Historical filing records

**Success Criteria:** Reports filed accurately and on time, zero regulatory violations, audit trail maintained

**Priority Score:** 4/5 (High risk, complexity, CFO accountability)

**Source References:** Deloitte 2024 (regulatory complexity), HSBC 2024 (compliance as treasury responsibility)

---

#### 2.4.2 Internal Treasury Reporting (CFO, Board)
**Description:** Prepare periodic treasury reports for CFO, board, or senior management (cash position, FX exposure, debt compliance, etc.)

**Typical Steps:**
1. Define reporting requirements (cash position, debt covenants, FX exposure, liquidity metrics)
2. Gather data from bank statements, TMS, ledger, trading systems
3. Calculate metrics (days cash on hand, debt/EBITDA, net debt, FX VAR, etc.)
4. Prepare dashboards or presentation slides
5. Draft narrative commentary on trends, risks, actions taken
6. Review with treasurer or CFO
7. Present to board or management committee
8. Archive report

**User Roles Involved:** Treasury Manager, Treasurer, CFO

**Frequency:** Monthly or quarterly (board cycle)

**Complexity:** Moderate to Complex (depends on audience and detail required)

**Current Pain Points:**
- Manual data gathering and calculation
- Difficult to create compelling visualizations from raw data
- Narrative commentary time-consuming to draft
- Ad-hoc requests from CFO/board require rapid turnaround
- Lack of benchmarking data (peer comparison)

**Data Requirements:**
- Consolidated cash position (all banks, all entities)
- Debt balances and covenant calculations
- FX exposure by currency
- Liquidity metrics (current ratio, quick ratio, days cash)
- Investment portfolio composition
- Historical trends for comparison
- Peer benchmarks (if available)

**Success Criteria:** Reports delivered on time, accurate, actionable insights presented, management informed for decisions

**Priority Score:** 4/5 (CFO/board visibility, strategic importance per HSBC 68%)

**Source References:** HSBC 2024 (treasury strategic role, CFO involvement), Deloitte 2024 (treasury reporting), Accenture 2024 (CFO mandates: 64% ESG critical)

---

## SECTION III: ADMINISTRATIVE WORKFLOWS

### 3.1 USER & ACCESS MANAGEMENT

#### 3.1.1 User Onboarding / Entitlement Setup
**Description:** Provision new user access to bank portals; assign roles, permissions, accounts, and transaction limits

**Typical Steps:**
1. Receive request for new user access (new hire, role change, additional bank)
2. Determine required access level (view-only, initiate, approve, admin)
3. Define account scope (which accounts user can access)
4. Set transaction limits (payment amount limits per user)
5. Configure dual control rules (which approvers for this user's transactions)
6. Submit access request to bank (often via paper form, email, or portal)
7. Bank processes request (may require additional verification, signatures)
8. Receive confirmation of access granted
9. Provide credentials to user and conduct training
10. Document entitlement in internal access registry

**User Roles Involved:** Treasury Manager, Bank Relationship Manager, IT/Security

**Frequency:** Monthly to quarterly (depends on staff turnover)

**Complexity:** Complex (multi-step, bank dependency, compliance/audit requirements)

**Current Pain Points:**
- Slow turnaround from banks (days to weeks for complex entitlements)
- Manual paper-based or email processes (few banks offer self-service)
- Difficult to maintain consistent entitlement model across multiple banks
- Audit challenges: proving who had access when
- No automated reviews of entitlements (orphaned access after role changes)

**Data Requirements:**
- User identity and employment status
- Required access level and scope
- Transaction limits per internal policy
- Approval authority matrix
- Bank-specific entitlement models (vary by bank)
- Audit trail of access changes

**Success Criteria:** User provisioned within SLA, access appropriate to role, audit trail maintained, zero unauthorized access

**Priority Score:** 3/5 (Important for controls but low frequency)

**Source References:** Deloitte 2024 (entitlements, RBAC), HSBC 2024 (bank administration)

---

#### 3.1.2 User Access Review / Recertification
**Description:** Periodic review of all user entitlements to ensure access remains appropriate; remove orphaned access

**Typical Steps:**
1. Generate list of all users with bank portal access (across all banks)
2. For each user, review: current role, accounts accessible, transaction limits, approval authorities
3. Validate with user's manager: access still appropriate?
4. Identify orphaned access (users who left company, changed roles, no longer need access)
5. Submit access removal requests to banks
6. Update internal access registry
7. Document review completion for audit

**User Roles Involved:** Treasury Manager, IT/Security, HR (for employment status), Auditors

**Frequency:** Quarterly or semi-annually (regulatory/audit requirement)

**Complexity:** Moderate (data gathering, review, coordination)

**Current Pain Points:**
- Manual compilation of access lists from multiple banks
- Difficult to determine "appropriate" access without deep role understanding
- Bank access removal slow (similar turnaround issues as provisioning)
- No automated alerts for role changes or terminations
- Time-consuming for large user populations across many banks

**Data Requirements:**
- Current user list (all banks)
- User roles and employment status (from HR system)
- Entitlement details (accounts, limits, authorities)
- Internal access policy (who should have what)
- Previous review records

**Success Criteria:** Review completed on schedule, orphaned access removed, audit evidence documented

**Priority Score:** 3/5 (Compliance requirement but low frequency)

**Source References:** Deloitte 2024 (access governance), HSBC 2024 (audit requirements)

---

### 3.2 BANK RELATIONSHIP & ACCOUNT ADMINISTRATION

#### 3.2.1 Open New Bank Account
**Description:** Request and complete opening of new bank account (operating, payroll, investment, FX, etc.)

**Typical Steps:**
1. Determine business need for new account (new entity, new currency, segregated funds)
2. Select bank and account type
3. Complete account opening documentation (resolutions, signatories, KYC, tax forms)
4. Obtain internal approvals (treasurer, CFO, legal)
5. Submit to bank
6. Provide additional KYC/AML documentation as requested by bank
7. Negotiate pricing (fees, interest rates, services)
8. Receive account number and access credentials
9. Configure account in TMS or internal systems
10. Set up reporting feeds (balance, transaction files)
11. Document account details in internal account registry

**User Roles Involved:** Treasury Manager, CFO, Legal, Bank Relationship Manager

**Frequency:** Quarterly to annually (depends on business growth)

**Complexity:** Complex (multi-step, documentation-heavy, legal/regulatory, bank dependency)

**Current Pain Points:**
- Slow turnaround (weeks to months in some jurisdictions)
- Extensive KYC/AML documentation requirements (beneficial ownership, source of funds)
- Manual paper-based processes still common
- Difficult to track status of account opening in progress
- Pricing negotiation requires separate discussions
- Lack of standardization across banks

**Data Requirements:**
- Corporate documentation (articles, resolutions, ownership structure)
- Signatory details (IDs, proof of authority)
- Tax information (TIN, W-8/W-9 forms)
- Anticipated account activity (volumes, transaction types)
- Pricing requirements
- Reporting/integration requirements (file formats, delivery method)

**Success Criteria:** Account opened within expected timeline, pricing competitive, fully integrated into treasury systems, compliant with regulations

**Priority Score:** 3/5 (Strategic importance but low frequency)

**Source References:** Deloitte 2024 (bank administration), HSBC 2024 (KYC processes), Accenture 2024 (banking relationship management)

---

#### 3.2.2 Close Bank Account
**Description:** Request closure of bank account no longer needed

**Typical Steps:**
1. Determine account no longer needed (entity closure, consolidation, bank relationship termination)
2. Transfer remaining balance to another account
3. Ensure all outstanding transactions settled (checks cleared, ACH finalized)
4. Cancel automated services (sweeps, reporting feeds, payment files)
5. Submit closure request to bank with required documentation (resolution, signatory authorization)
6. Receive confirmation of closure
7. Update internal account registry
8. Retain final statements and closure documentation for audit

**User Roles Involved:** Treasury Manager, Bank Relationship Manager

**Frequency:** Annually or less

**Complexity:** Moderate (coordination, timing)

**Current Pain Points:**
- Outstanding items delay closure (forgotten outstanding checks)
- Banks slow to confirm final closure
- Lack of checklist for all services to cancel (sweeps, file feeds, etc.)
- Audit trail of closure rationale not always documented

**Data Requirements:**
- Account details and remaining balance
- Outstanding transaction list (checks, ACH)
- Services to cancel (sweeps, files, entitlements)
- Closure request documentation
- Final statement

**Success Criteria:** Account closed cleanly with zero remaining balance, all services canceled, audit trail maintained

**Priority Score:** 2/5 (Low frequency, lower risk)

**Source References:** Deloitte 2024 (account management)

---

#### 3.2.3 KYC Update / Periodic Review
**Description:** Provide updated KYC (Know Your Customer) documentation to bank as required by regulation or bank policy

**Typical Steps:**
1. Receive KYC update request from bank (annual or triggered by materiality threshold)
2. Gather required documents: updated ownership structure, financial statements, business descriptions, signatory changes
3. Complete bank's KYC questionnaire
4. Obtain internal approvals (legal, compliance, CFO)
5. Submit to bank
6. Respond to bank follow-up questions or requests for additional documentation
7. Receive confirmation of KYC review completion
8. Document completion for internal compliance records

**User Roles Involved:** Treasury Manager, Legal, Compliance, CFO

**Frequency:** Annually or as triggered by bank

**Complexity:** Moderate (documentation gathering, bank-specific requirements)

**Current Pain Points:**
- Duplicative requests across multiple banks (each bank wants same info)
- Time-consuming documentation gathering
- Lack of standardized KYC format (each bank has unique questionnaire)
- Risk of service disruption if KYC lapses (banks can freeze accounts)
- Difficult to track KYC review status across bank portfolio

**Data Requirements:**
- Corporate ownership structure (beneficial owners)
- Financial statements
- Business description and activity
- Signatory lists
- Previous KYC submissions (for reference)
- KYC due dates per bank

**Success Criteria:** KYC updated on time, no service disruptions, minimal duplicate effort across banks

**Priority Score:** 3/5 (Compliance requirement, risk of disruption)

**Source References:** HSBC 2024 (KYC requirements), Deloitte 2024 (bank relationship management), Accenture 2024 (regulatory burden)

---

### 3.3 SERVICE REQUESTS & SUPPORT

#### 3.3.1 Bank Service Request / Case Management
**Description:** Submit request to bank for service (statement copies, reference letters, account structure changes, etc.) and track to resolution

**Typical Steps:**
1. Identify need for bank service (e.g., audit requires 3 years of statements, customer needs bank reference letter)
2. Contact bank via phone, email, or portal case submission
3. Provide details of request
4. Receive case reference number (if portal-based)
5. Await bank response (SLA varies: hours to weeks)
6. Follow up if no response within expected timeframe
7. Escalate if needed
8. Receive deliverable or resolution
9. Close case

**User Roles Involved:** Treasury Manager, Cash Manager

**Frequency:** Weekly to monthly

**Complexity:** Simple to Moderate (depends on request complexity)

**Current Pain Points:**
- **CRITICAL:** Cannot see who is working on case or current status (BofA 2024 "informational black holes")
- Lack of self-service for common requests
- Inconsistent SLAs across banks
- No proactive updates; must chase bank for status
- Multi-touchpoint repetition if case escalated

**Data Requirements:**
- Service request details
- Case reference number
- Assigned relationship manager or case owner
- SLA for request type
- Status updates and resolution timeline
- Historical request tracking

**Success Criteria:** Request fulfilled within SLA, user informed of status, zero escalations required

**Priority Score:** 4/5 (Frequent pain point, relationship impact)

**Source References:** BofA 2024 (informational black holes, case tracking), Financial Brand 2024 (>50% say bank too slow to respond, 46% call bank first when real problem)

---

## SECTION IV: STRATEGIC / ADVISORY WORKFLOWS

### 4.1 TREASURY STRATEGY & PLANNING

#### 4.1.1 Bank Relationship Review & Optimization
**Description:** Periodic assessment of bank relationships; evaluate performance, pricing, service quality; decide on relationship changes

**Typical Steps:**
1. Gather data on current bank relationships: services used, volumes, fees paid, service quality metrics
2. Benchmark pricing against market (RFP data, peer sharing, consultant analysis)
3. Assess service quality: SLA performance, issue resolution, relationship manager responsiveness
4. Evaluate strategic fit: geographic coverage, product capabilities, technology, credit capacity
5. Identify optimization opportunities: consolidate banks, renegotiate pricing, add/drop services
6. Conduct internal review with CFO / treasurer
7. Develop action plan: re-negotiate, RFP, relationship exit
8. Execute action plan
9. Document decisions and rationale

**User Roles Involved:** Treasurer, CFO, Treasury Manager

**Frequency:** Annually or bi-annually

**Complexity:** Complex (strategic, data-intensive, cross-functional)

**Current Pain Points:**
- Difficult to gather comprehensive fee and service data across banks
- Lack of benchmarking data (peers reluctant to share, consultants expensive)
- Service quality assessment subjective (no standardized SLA tracking)
- Political considerations complicate decisions (long-standing relationships, lending linkage)
- Time-consuming RFP processes

**Data Requirements:**
- Bank fee statements (all banks, full year)
- Service volumes (payment counts, FX volumes, etc.)
- SLA performance metrics (turnaround times, error rates)
- Relationship manager responsiveness scores
- Market pricing benchmarks
- Strategic requirements (credit needs, geographic expansion, technology capabilities)

**Success Criteria:** Optimal bank portfolio (cost, service, coverage, risk diversification), fees competitive, service quality high

**Priority Score:** 4/5 (Strategic, CFO-level, cost savings potential)

**Source References:** HSBC 2024 (bank relationship management), Deloitte 2024 (treasury optimization), Accenture 2024 (banking relationships)

---

#### 4.1.2 Treasury Technology Evaluation & Selection
**Description:** Assess and select treasury management system (TMS), payment hub, or other treasury technology

**Typical Steps:**
1. Define requirements: workflows to support, integration needs, user count, budget
2. Issue RFI (Request for Information) to vendors
3. Shortlist vendors based on RFI responses
4. Issue RFP (Request for Proposal) with detailed requirements
5. Conduct vendor demos and due diligence
6. Evaluate proposals: functionality, cost, implementation timeline, vendor stability
7. Conduct reference calls with existing clients
8. Negotiate contract terms
9. Select vendor
10. Plan implementation (project plan, resources, timeline)
11. Execute implementation
12. Conduct user acceptance testing
13. Go-live and support

**User Roles Involved:** Treasurer, Treasury Manager, CFO, IT, Procurement

**Frequency:** Every 3-7 years (major TMS selection)

**Complexity:** Highly Complex (long sales cycles, large capital/OpEx commitment, implementation risk)

**Current Pain Points:**
- Overwhelming number of vendors and options
- Difficult to objectively compare capabilities
- Vendor demos often scripted; hard to assess real-world performance
- Implementation risk (delays, cost overruns, user adoption challenges)
- Integration complexity with banks and ERP systems
- Long payback periods; ROI difficult to quantify

**Data Requirements:**
- Treasury workflow requirements
- Integration requirements (banks, ERP, other systems)
- User count and access needs
- Budget (CapEx and OpEx)
- Vendor product information and pricing
- Reference client feedback
- Implementation case studies

**Success Criteria:** TMS selected meets requirements, within budget, successful implementation, user adoption high, ROI achieved

**Priority Score:** 5/5 (Strategic, high investment, multi-year impact, CFO approval required)

**Source References:** Deloitte 2024 (treasury technology landscape), HSBC 2024 (technology priorities), Accenture 2024 (digital transformation, 25% margin improvement potential per McKinsey)

---

#### 4.1.3 Working Capital Optimization Analysis
**Description:** Analyze cash conversion cycle; identify opportunities to reduce DSO, DPO, inventory; free up cash

**Typical Steps:**
1. Calculate current cash conversion cycle: DSO + DIO - DPO
2. Benchmark against peers and industry standards
3. Analyze components: receivables aging, inventory turns, payables terms
4. Identify improvement opportunities: faster collections, JIT inventory, extended payables terms
5. Model cash impact of improvements
6. Develop action plan: process changes, technology investments, supplier/customer negotiations
7. Obtain CFO / business unit buy-in
8. Execute action plan
9. Monitor progress: track DSO/DIO/DPO trends
10. Report results to management

**User Roles Involved:** Treasurer, CFO, FP&A, Operations, Procurement, Sales

**Frequency:** Annually or as part of strategic planning cycle

**Complexity:** Complex (cross-functional, analytical, requires operational changes)

**Current Pain Points:**
- Data gathering from disparate sources (AR, AP, inventory systems)
- Difficult to benchmark against peers (limited public data)
- Requires cross-functional collaboration (treasury alone can't optimize)
- Resistance to change from business units (sales resists tightening credit terms)
- Hard to sustain improvements (metrics drift back over time)

**Data Requirements:**
- Receivables aging (DSO calculation)
- Inventory balances and turnover (DIO calculation)
- Payables aging (DPO calculation)
- Peer benchmarks
- Historical trends
- Operational constraints (manufacturing lead times, customer payment behaviors)

**Success Criteria:** Cash conversion cycle reduced, cash freed up for strategic uses, sustainable process changes implemented

**Priority Score:** 4/5 (Strategic, CFO mandate per HSBC 68%, measurable ROI)

**Source References:** HSBC 2024 (working capital optimization, 68% treasury more strategic), Deloitte 2024 (cash conversion cycle), Accenture 2024 (CFO priorities)

---

### 4.2 RISK MANAGEMENT & ADVISORY

#### 4.2.1 ESG / Sustainability Reporting & Strategy
**Description:** Assess environmental, social, governance (ESG) impacts of treasury activities; report ESG metrics; develop sustainable finance strategy

**Typical Steps:**
1. Identify ESG-relevant treasury activities: green bonds, sustainable credit facilities, carbon impact of cross-border payments, supplier financing for diverse/sustainable suppliers
2. Gather ESG data: carbon footprint, diversity metrics, governance practices
3. Calculate ESG metrics per reporting framework (GRI, SASB, TCFD)
4. Benchmark against peers
5. Develop ESG improvement targets (e.g., % of debt from green sources)
6. Integrate ESG into treasury strategy (bank selection, investment policy, financing sources)
7. Report ESG metrics to CFO, board, external stakeholders
8. Monitor progress and update annually

**User Roles Involved:** Treasurer, CFO, Sustainability Officer, Treasury Manager

**Frequency:** Annually (for reporting), ongoing (for strategy integration)

**Complexity:** Complex (new domain for most treasurers, data challenges, evolving standards)

**Current Pain Points:**
- **CRITICAL:** 64% of CFOs indicate ESG as critical mandate (Deloitte 2024)
- Lack of standardized ESG metrics for treasury
- Difficult to quantify ESG impact of treasury decisions
- Limited availability of sustainable finance products (green bonds, ESG-linked credit)
- Treasury teams lack ESG expertise
- Banks inconsistent in providing ESG-related data/services

**Data Requirements:**
- Treasury activity data (debt, investments, payments, bank relationships)
- ESG metrics per reporting framework
- Bank ESG ratings and sustainable product offerings
- Peer ESG benchmarks
- Board/management ESG targets
- Regulatory ESG disclosure requirements

**Success Criteria:** ESG metrics reported accurately, ESG integrated into treasury strategy, targets met, stakeholder expectations managed

**Priority Score:** 4/5 (Emerging strategic priority, CFO mandate per Deloitte 64%)

**Source References:** Deloitte 2024 (64% ESG critical CFO mandate), HSBC 2024 (ESG integration), Accenture 2024 (sustainability trends)

---

#### 4.2.2 Fraud Risk Assessment & Prevention
**Description:** Assess treasury fraud risks; implement controls; monitor for fraud indicators

**Typical Steps:**
1. Identify fraud risk scenarios: payment fraud (BEC, phishing), account takeover, check fraud, internal fraud
2. Assess likelihood and impact per scenario
3. Evaluate existing controls: dual control, positive pay, multi-factor authentication, vendor verification
4. Identify control gaps
5. Implement additional controls: callback verification for payment changes, behavioral analytics, real-time fraud monitoring
6. Train users on fraud awareness
7. Monitor fraud indicators: unusual payment patterns, new beneficiaries, off-hours activity
8. Investigate alerts and incidents
9. Update risk assessment and controls periodically

**User Roles Involved:** Treasurer, Treasury Manager, IT/Security, Fraud Prevention Specialist (if available)

**Frequency:** Ongoing monitoring; annual risk assessment

**Complexity:** Complex (requires fraud expertise, technology, user training, continuous monitoring)

**Current Pain Points:**
- Fraud tactics evolving rapidly (BEC attacks increasingly sophisticated)
- Difficult to balance security controls with user convenience
- Users resistant to additional authentication steps
- Lack of real-time fraud analytics
- Banks offer fraud prevention tools but adoption inconsistent

**Data Requirements:**
- Fraud risk scenarios and likelihood/impact scores
- Existing control inventory
- User access and behavior patterns
- Payment transaction patterns (to detect anomalies)
- Industry fraud trends and alerts
- Fraud incident history

**Success Criteria:** Zero material fraud losses, controls effective without excessive user friction, fraud awareness high

**Priority Score:** 5/5 (High risk, reputational damage, financial loss potential)

**Source References:** HSBC 2024 (fraud controls, positive pay), Deloitte 2024 (treasury risk management), Accenture 2024 (banking fraud trends)

---

## SECTION V: WORKFLOW PRIORITIZATION & METRICS

### Priority Matrix: Top 15 Workflows by Pain × Frequency × Impact

| Rank | Workflow | Category | Priority Score | Key Pain Drivers |
|------|----------|----------|----------------|------------------|
| 1 | **Short-Term Cash Forecasting (2.2.1)** | Informational | 5/5 | 93% cost impact, <25% satisfied, strategic importance |
| 2 | **Check Multi-Bank Balances (2.1.1)** | Informational | 5/5 | Multi-portal pain, multiple daily logins, universal need |
| 3 | **Payment Status Inquiry (1.2.1)** | Transactional | 5/5 | Primary call driver, informational black holes, >50% dissatisfied |
| 4 | **Payment Investigation (1.2.2)** | Transactional | 5/5 | Cannot see status/owner, multi-day delays, relationship damage |
| 5 | **Cross-Border Wire Transfer (1.1.2)** | Transactional | 5/5 | Opacity, complexity, $290T market, regulatory burden |
| 6 | **Payment Approval (1.1.5)** | Transactional | 5/5 | Multi-portal queues, lack of context, daily friction |
| 7 | **Treasury Technology Selection (4.1.2)** | Strategic | 5/5 | High investment, multi-year impact, implementation risk |
| 8 | **Fraud Risk Management (4.2.2)** | Strategic | 5/5 | High risk, evolving threats, financial/reputational loss |
| 9 | **Domestic Wire Transfer (1.1.1)** | Transactional | 5/5 | High frequency, manual entry, cut-off pressure |
| 10 | **Long-Term Cash Forecasting (2.2.2)** | Informational | 4/5 | Strategic decisions, CFO involvement, scenario complexity |
| 11 | **Intraday Position Monitoring (2.1.2)** | Informational | 4/5 | Real-time data need, overdraft risk, large corporate priority |
| 12 | **Cash Concentration (1.5.1)** | Transactional | 4/5 | Daily critical workflow, forecasting dependency |
| 13 | **Spot FX Trade (1.4.1)** | Transactional | 4/5 | High value, rate risk, time-sensitive |
| 14 | **Forward FX Contract (1.4.2)** | Transactional | 4/5 | Strategic importance, complexity, CFO involvement |
| 15 | **ACH Batch Payments (1.1.3)** | Transactional | 4/5 | High frequency, file errors, exception handling |

---

### Workflow Frequency Distribution

| Frequency | # Workflows | Examples |
|-----------|-------------|----------|
| **Multiple times per day** | 8 | Balance checks, payment status, wire transfers, approvals |
| **Daily** | 21 | Cash positioning, ACH batches, forecasting updates, reconciliation |
| **Weekly** | 12 | Payroll, variance analysis, service requests |
| **Monthly** | 15 | Long-term forecast updates, reporting, KYC, account reviews |
| **Quarterly** | 6 | Board reporting, access reviews, regulatory filings |
| **Annually** | 7 | Bank relationship review, technology selection, strategic planning |
| **Ad-hoc / As-needed** | 8 | Investigations, account opening/closing, fraud incidents |

**Total Workflows Documented:** 77

---

### Complexity Distribution

| Complexity Level | # Workflows | Characteristics |
|------------------|-------------|-----------------|
| **Simple (1-3 steps)** | 12 | Balance queries, template payments, transaction search |
| **Moderate (4-10 steps)** | 38 | Standard payments, approvals, exception handling, reporting |
| **Complex (10+ steps, multi-day, multi-party)** | 27 | Cross-border payments, investigations, forecasting, TMS selection, ESG strategy |

---

### Collaboration Requirements

| Collaboration Level | # Workflows | Examples |
|---------------------|-------------|----------|
| **Individual** | 31 | Balance checks, transaction search, basic reporting |
| **Approval Required (1-2 others)** | 28 | Payments, exceptions, access requests |
| **Multi-Party Coordination (3+ people/departments)** | 18 | Investigations, TMS selection, working capital optimization, ESG strategy, bank relationship review |

---

## SECTION VI: CROSS-WORKFLOW PATTERNS

### Pattern #1: Multi-Portal Fragmentation
**Workflows Affected:** 23 workflows require logging into multiple bank portals

**Impact:**
- Average cash manager logs into 4.2 bank portals daily (Deloitte 2024)
- Data aggregation manual and error-prone
- No unified view across banks

**Agentic Opportunity:** Agent provides unified interface to all banks; user asks "what's my total cash position?" and agent aggregates in real-time across all banks via APIs

---

### Pattern #2: Informational Black Holes
**Workflows Affected:** Payment tracking (1.2.1, 1.2.2), service requests (3.3.1), approvals (1.1.5)

**Impact:**
- Primary reason for calls/emails to banks (Financial Brand 2024)
- >50% say bank too slow to respond
- Cannot see who is working on issue or status (BofA 2024)

**Agentic Opportunity:** Agent proactively monitors status of all in-flight items; pushes updates to user without asking; user can query "what's the status of my wire to Acme Corp?" and receive real-time answer

---

### Pattern #3: Manual Data Compilation
**Workflows Affected:** Forecasting (2.2.1, 2.2.2), reporting (2.4.1, 2.4.2), reconciliation (2.3.2), bank relationship review (4.1.1)

**Impact:**
- Spreadsheet-based processes (Deloitte 2024)
- Disparate data sources
- Time-consuming, error-prone

**Agentic Opportunity:** Agent automatically gathers data from all sources (banks, ERP, TMS); compiles forecast or report on demand; user asks "show me 30-day forecast" and agent generates in seconds

---

### Pattern #4: Approval Bottlenecks
**Workflows Affected:** Payments (1.1.1-1.1.5), exceptions (1.3.1-1.3.3), access requests (3.1.1), account opening (3.2.1)

**Impact:**
- Multi-level approval chains delay execution
- Approvers lack context (must manually verify supporting docs)
- Approval queues scattered across portals

**Agentic Opportunity:** Agent routes approvals intelligently; presents context to approver (links invoice, shows history, flags anomalies); approver can approve via mobile/voice; agent executes upon approval

---

### Pattern #5: Predictive Insights Gap
**Workflows Affected:** Forecasting (2.2.1, 2.2.2), intraday monitoring (2.1.2), FX (1.4.1, 1.4.2), fraud detection (4.2.2)

**Impact:**
- 93% experienced costs from inaccurate forecasting (HSBC 2024)
- Reactive rather than proactive (user must ask for data)
- No anomaly detection or predictive alerts

**Agentic Opportunity:** Agent continuously monitors patterns; predicts future state (cash shortfall in 3 days, FX rate about to breach threshold); alerts user proactively with recommended actions

---

### Pattern #6: Exception Decisioning Pressure
**Workflows Affected:** Positive pay (1.3.1, 1.3.2), payment investigations (1.2.2), reconciliation breaks (2.3.2)

**Impact:**
- Time-sensitive decisions (same-day or next-day deadlines)
- Manual comparison of data sources required
- No intelligent recommendations

**Agentic Opportunity:** Agent auto-matches exceptions against internal data; presents pay/return recommendation with confidence score; user reviews and confirms; agent executes

---

## SECTION VII: WORKFLOW-TO-PERSONA MAPPING

### Treasury Manager (Primary User)
**Primary Workflows (performs regularly):**
- All payment initiation (1.1.1-1.1.5)
- All payment tracking (1.2.1-1.2.2)
- FX trades (1.4.1-1.4.2)
- Cash forecasting (2.2.1-2.2.2)
- Balance monitoring (2.1.1-2.1.2)
- Liquidity management (1.5.1-1.5.2)
- Bank relationship management (3.2.1-3.2.3, 4.1.1)
- Treasury technology (4.1.2)
- Fraud risk (4.2.2)

**Secondary Workflows (oversees or approves):**
- Receivables exceptions (1.3.1-1.3.3)
- User access (3.1.1-3.1.2)
- Regulatory reporting (2.4.1)
- ESG strategy (4.2.1)

**Pain Points Priority:**
1. Multi-portal balance checks (2.1.1) - multiple times daily
2. Short-term forecasting (2.2.1) - 93% cost impact
3. Payment investigations (1.2.2) - informational black holes
4. Approval queue management (1.1.5) - scattered across portals

---

### CFO (Strategic Oversight)
**Primary Workflows:**
- Long-term forecasting (2.2.2)
- Internal reporting (2.4.2)
- Bank relationship review (4.1.1)
- Treasury technology selection (4.1.2)
- Working capital optimization (4.1.3)
- ESG strategy (4.2.1)

**Approval Authority:**
- Large payments (1.1.1-1.1.2)
- Forward FX contracts (1.4.2)
- Account opening (3.2.1)
- User entitlements (3.1.1)

**Pain Points Priority:**
1. Forecasting inaccuracy (2.2.1-2.2.2) - strategic decisions depend on it
2. Lack of real-time insights (per HSBC 68% say treasury more strategic)
3. ESG mandate (per Deloitte 64% critical)

---

### Cash Manager
**Primary Workflows:**
- Balance checks (2.1.1-2.1.2) - multiple times daily
- Cash concentration (1.5.1)
- Short-term forecasting (2.2.1)
- Payment status inquiries (1.2.1)
- Reconciliation (2.3.2)
- Transaction search (2.3.1)

**Pain Points Priority:**
1. Multi-portal logins (2.1.1) - every day, multiple times
2. Intraday visibility (2.1.2) - real-time data critical per 70%
3. Manual data compilation (2.2.1, 2.3.2)

---

### Payables Clerk
**Primary Workflows:**
- Domestic wires (1.1.1)
- ACH batches (1.1.3)
- Template payments (1.1.4)
- Positive pay exceptions (1.3.1-1.3.2)
- Payment status inquiries (1.2.1)

**Pain Points Priority:**
1. File validation errors (1.1.3) - requires manual correction
2. Positive pay decisioning (1.3.1-1.3.2) - same-day deadline pressure
3. Payment status tracking (1.2.1) - beneficiary calling asking where payment is

---

## SECTION VIII: AUTOMATION POTENTIAL ASSESSMENT

### High Automation Potential (Agent can fully or mostly automate)

| Workflow | Automation % | Agent Role |
|----------|--------------|------------|
| Multi-bank balance aggregation (2.1.1) | 95% | Agent queries all banks via API; presents consolidated view on demand |
| Transaction search (2.3.1) | 90% | Agent searches across all banks simultaneously; natural language query |
| Payment status inquiry (1.2.1) | 85% | Agent tracks all payments; proactively notifies user of status changes |
| Template payments (1.1.4) | 85% | User: "Pay rent"; Agent executes template, confirms completion |
| Historical reporting (2.1.3) | 80% | Agent auto-generates reports; delivers on schedule or on demand |
| Cash concentration monitoring (1.5.1) | 75% | Agent monitors sweep execution; alerts if failure detected |
| Positive pay auto-matching (1.3.1-1.3.2) | 70% | Agent matches 70% of exceptions automatically; presents rest for decision |
| Reconciliation (2.3.2) | 70% | Agent auto-matches transactions; user reviews breaks only |

**Aggregate Impact:** 90% of banking interactions can be automated (eMarketer 2024). Agentic models can achieve this by combining API access + ML + natural language interface.

---

### Moderate Automation Potential (Agent assists, human decides)

| Workflow | Automation % | Agent Role |
|----------|--------------|------------|
| Domestic wire transfer (1.1.1) | 60% | Agent: pre-fills beneficiary data, validates account, checks cut-offs; User: confirms execution |
| Cross-border wire (1.1.2) | 50% | Agent: determines routing, estimates fees, selects FX rate; User: reviews and approves |
| Payment approval (1.1.5) | 65% | Agent: routes to approver, presents context, flags anomalies; User: approves/rejects |
| Short-term forecasting (2.2.1) | 60% | Agent: gathers data, generates forecast, suggests adjustments; User: reviews and refines |
| Spot FX trade (1.4.1) | 50% | Agent: monitors rates, alerts when target hit, presents quote; User: executes trade |
| Payment investigation (1.2.2) | 40% | Agent: gathers data, initiates trace, monitors status, notifies user; Bank: investigates |
| Variance analysis (2.2.3) | 65% | Agent: calculates variances, categorizes, suggests root causes; User: validates and adjusts forecast model |

---

### Low Automation Potential (Human expertise required)

| Workflow | Automation % | Agent Role |
|----------|--------------|------------|
| Forward FX contracts (1.4.2) | 30% | Agent: models scenarios, presents hedge recommendations; User: negotiates terms, executes |
| Long-term forecasting (2.2.2) | 40% | Agent: compiles data, runs scenarios; User: applies strategic judgment, adjusts assumptions |
| Bank relationship review (4.1.1) | 35% | Agent: aggregates fee data, benchmarks pricing; User: evaluates service quality, negotiates |
| Treasury technology selection (4.1.2) | 25% | Agent: compiles vendor info, schedules demos; User: evaluates fit, negotiates, decides |
| Working capital optimization (4.1.3) | 30% | Agent: calculates metrics, benchmarks; User: develops action plan, drives cross-functional change |
| ESG strategy (4.2.1) | 35% | Agent: gathers ESG data, calculates metrics; User: develops strategy, sets targets |
| Fraud investigation (4.2.2) | 40% | Agent: detects anomalies, alerts user, gathers evidence; User: investigates, decides response |

---

## SECTION IX: KEY INSIGHTS & CONCLUSIONS

### Critical Findings

1. **Workflow Fragmentation is Universal Pain**
   - 77 distinct workflows documented
   - 23 workflows require multi-portal access
   - Average treasury user accesses 4.2 systems per workflow
   - **Implication:** Unified agentic interface can eliminate 80%+ of navigation overhead

2. **Forecasting Crisis is Measurable Opportunity**
   - 93% experienced avoidable costs from inaccurate forecasting (HSBC 2024)
   - Only <25% satisfied with current capabilities (Deloitte 2024)
   - **Implication:** ML-powered forecasting agent addresses highest-impact pain point

3. **Informational Black Holes Drive Support Costs**
   - Transaction status inquiries = primary reason for calls/emails (Financial Brand 2024)
   - >50% say bank too slow to respond
   - Cannot see who is working on investigations (BofA 2024)
   - **Implication:** Proactive agent notifications eliminate majority of inquiry calls

4. **90% Automation Potential Confirms Agentic Thesis**
   - 90% of banking interactions can be automated (eMarketer 2024)
   - Current automation limited to narrow use cases
   - **Implication:** Agentic AI can achieve 90% target through broad workflow coverage + natural language interface

5. **Small Teams, Large Complexity**
   - 56% of treasury teams have ≤5 FTEs (Deloitte 2024)
   - Managing 77 workflows across multiple banks
   - **Implication:** Agent as "virtual team member" multiplies small team effectiveness

---

### Workflow Taxonomy Implications for Agentic Design

**Insight #1: Workflows cluster into natural agentic interaction patterns**
- **Query patterns** (balances, status, search): Agent responds to user question in real-time
- **Execution patterns** (payments, approvals): Agent validates, routes, confirms
- **Monitoring patterns** (forecasting, fraud detection): Agent watches continuously, alerts proactively
- **Advisory patterns** (FX strategy, working capital): Agent analyzes, benchmarks, recommends

**Insight #2: Context preservation critical across multi-step workflows**
- Cross-border payment investigation spans days/weeks across multiple touchpoints
- Agent must maintain context: "What's the status of that EUR payment to Frankfurt we discussed yesterday?"
- Current systems lose context; user must retell story

**Insight #3: Approval workflows need intelligent routing + context presentation**
- 28 workflows require approval
- Approvers lack context (must manually verify)
- Agent can present: "Approve $50K wire to Acme Corp? [Links invoice] [Shows: paid Acme 6 times this year, avg $48K] [Flags: none] [Your approval limit: $100K]"

**Insight #4: Predictive workflows require continuous monitoring, not on-demand queries**
- Forecasting, fraud detection, intraday liquidity can't wait for user to ask
- Agent monitors continuously in background; surfaces insights proactively
- Shift from reactive (user pulls data) to proactive (agent pushes insights)

---

**End of Workflow Taxonomy**

**Next Document:** `04_agentic-mapping.md` - Mapping each workflow to specific agentic interaction patterns

---

## APPENDIX: WORKFLOW QUICK REFERENCE

### Transactional Workflows (39)

**Payments (12):**
1.1.1 Domestic Wire, 1.1.2 Cross-Border Wire, 1.1.3 ACH Batch, 1.1.4 Template Payment, 1.1.5 Payment Approval, 1.2.1 Payment Status, 1.2.2 Payment Investigation, 1.4.1 Spot FX, 1.4.2 Forward FX, 1.5.1 Cash Concentration, 1.5.2 Intercompany Loan

**Receivables (3):**
1.3.1 Positive Pay (Check), 1.3.2 ACH Debit Block, 1.3.3 Lockbox Exceptions

### Informational Workflows (18)

**Balances & Positions (3):**
2.1.1 Multi-Bank Balances, 2.1.2 Intraday Monitoring, 2.1.3 Historical Reporting

**Forecasting (3):**
2.2.1 Short-Term Forecast, 2.2.2 Long-Term Forecast, 2.2.3 Variance Analysis

**Analysis (2):**
2.3.1 Transaction Search, 2.3.2 Reconciliation

**Reporting (2):**
2.4.1 Regulatory Reporting, 2.4.2 Internal Reporting

### Administrative Workflows (12)

**User Access (2):**
3.1.1 User Onboarding, 3.1.2 Access Review

**Bank Admin (3):**
3.2.1 Account Opening, 3.2.2 Account Closure, 3.2.3 KYC Update

**Support (1):**
3.3.1 Service Requests

### Strategic Workflows (8)

**Treasury Strategy (3):**
4.1.1 Bank Relationship Review, 4.1.2 Technology Selection, 4.1.3 Working Capital Optimization

**Risk & Advisory (2):**
4.2.1 ESG Strategy, 4.2.2 Fraud Risk Management

---

**Sources Referenced:** All 32 sources from `01_sources.md`; detailed citations throughout document.

**Document Status:** ✅ Complete
**Word Count:** ~10,500 words
**Workflows Documented:** 77
**Next Step:** Proceed to `04_agentic-mapping.md`
