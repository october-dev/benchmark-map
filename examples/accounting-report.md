# Benchmark Map Analysis — accounting-audit

Mapped offline against **Mercor's US Benchmark Map** (`29` benchmarks · `22` O*NET 30.0 families · `923` occupations · `18,797` leaf tasks). Independent open-source tool by October; not affiliated with Mercor.

## 1. Whitespace & Lab-Value Verdict

> **`MIXED COVERAGE`** — Roughly half your mapped tasks overlap existing public benchmarks while key workflows remain uncovered. Focus dataset packaging and evals specifically on the uncovered leaf tasks below.

| metric | value |
|---|---:|
| Mapped innermost O*NET leaf tasks | **40** |
| Uncovered (0 prompts in all 29 benchmarks) | **6** (15.0%) |
| Sparse (1–4 prompts, below Mercor's 5-prompt bar) | **14** (35.0%) |
| Covered (>=5 prompts) | **20** (50.0%) |
| Competing domain benchmarks in Mercor's 29-index | **13** |

## 2. Matched O*NET Job Families

| job family | matched occs | family occ coverage (>=5) | family task coverage (>=5) | domain benchmarks in index |
|---|---:|---:|---:|---|
| Business and Financial Operations | 5 | 68.8% | 21.2% | APEX-1, APEX-Accounting, APEX-Agents, AutomationBench, CRMArena-Pro, EnterpriseOps-Gym, PRBench, SpreadsheetBench 2, The Agent Company, tau3-Banking |
| Office and Administrative Support | 4 | 41.2% | 8.6% | APEX-Accounting, AutomationBench, CRMArena-Pro, EnterpriseOps-Gym, SpreadsheetBench 2, The Agent Company, tau2-Bench Telecom, tau3-Banking |
| Management | 3 | 37.5% | 6.1% | AEC-Bench, SWE-Lancer |

## 3. Matched O*NET Occupations (SOC Level)

| SOC | occupation | family | status | tasks covered (>=5) | tasks >=1 | zero-prompt tasks | APEX >=5 |
|---|---|---|---|---:|---:|---:|---:|
| `13-2011.00` | Accountants and Auditors | Business and Financial Operations | `covered` | 19/29 (66%) | 27/29 | 2/29 | 8 |
| `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | Office and Administrative Support | `covered` | 9/28 (32%) | 22/28 | 6/28 | 3 |
| `11-3031.01` | Treasurers and Controllers | Management | `covered` | 7/22 (32%) | 11/22 | 11/22 | 0 |
| `13-2081.00` | Tax Examiners and Collectors, and Revenue Agents | Business and Financial Operations | `sparse` | 0/21 (0%) | 4/21 | 17/21 | 0 |
| `43-3051.00` | Payroll and Timekeeping Clerks | Office and Administrative Support | `covered` | 4/21 (19%) | 9/21 | 12/21 | 0 |
| `13-2061.00` | Financial Examiners | Business and Financial Operations | `covered` | 1/17 (6%) | 6/17 | 11/17 | 0 |
| `13-2052.00` | Personal Financial Advisors | Business and Financial Operations | `covered` | 10/21 (48%) | 15/21 | 6/21 | 0 |
| `13-2082.00` | Tax Preparers | Business and Financial Operations | `covered` | 6/12 (50%) | 10/12 | 2/12 | 0 |
| `43-4041.00` | Credit Authorizers, Checkers, and Clerks | Office and Administrative Support | `covered` | 1/16 (6%) | 4/16 | 12/16 | 0 |
| `11-3031.03` | Investment Fund Managers | Management | `covered` | 9/20 (45%) | 16/20 | 4/20 | 0 |
| `11-9199.08` | Loss Prevention Managers | Management | `sparse` | 0/27 (0%) | 2/27 | 25/27 | 0 |
| `43-4071.00` | File Clerks | Office and Administrative Support | `covered` | 1/19 (5%) | 5/19 | 14/19 | 0 |

## 4. Innermost Leaf O*NET Tasks — Uncovered & Sparse Gaps (Highest Scarcity)

| status | SOC | occupation | idx prompts | apex | innermost O*NET 30.0 leaf task |
|---|---|---|---:|---:|---|
| `sparse` | `13-2011.00` | Accountants and Auditors | 1 | 0 | Inspect cash on hand, notes receivable and payable, negotiable securities, and canceled checks to confirm records are accurate. |
| `sparse` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 3 | 0 | Calculate and prepare checks for utilities, taxes, and other payments. |
| `sparse` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 2 | 2 | Prepare and process payroll information. |
| `sparse` | `13-2011.00` | Accountants and Auditors | 4 | 1 | Examine inventory to verify journal and ledger entries. |
| `uncovered` | `11-3031.01` | Treasurers and Controllers | 0 | 0 | Conduct or coordinate audits of company accounts and financial transactions to ensure compliance with state and federal requirements and statutes. |
| `uncovered` | `13-2011.00` | Accountants and Auditors | 0 | 0 | Direct activities of personnel engaged in filing, recording, compiling, and transmitting financial records. |
| `sparse` | `13-2011.00` | Accountants and Auditors | 2 | 0 | Review taxpayer accounts, and conduct audits on-site, by correspondence, or by summoning taxpayer to office. |
| `uncovered` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 0 | 0 | Complete and submit tax forms and returns, workers' compensation forms, pension contribution forms, and other government documents. |
| `uncovered` | `11-3031.01` | Treasurers and Controllers | 0 | 0 | Prepare and file annual tax returns or prepare financial information so that outside accountants can complete tax returns. |
| `uncovered` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 0 | 0 | Transfer details from separate journals to general ledgers or data processing sheets. |
| `sparse` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 1 | 0 | Access computerized financial information to answer general questions as well as those related to specific accounts. |
| `sparse` | `13-2011.00` | Accountants and Auditors | 2 | 0 | Confer with company officials about financial and regulatory matters. |
| `sparse` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 1 | 0 | Maintain inventory records. |
| `sparse` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 3 | 1 | Reconcile records of bank transactions. |
| `uncovered` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 0 | 0 | Prepare trial balances of books. |
| `sparse` | `13-2011.00` | Accountants and Auditors | 3 | 0 | Examine records and interview workers to ensure recording of transactions and compliance with laws and regulations. |
| `sparse` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 2 | 0 | Monitor status of loans and accounts to ensure that payments are up to date. |
| `sparse` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 1 | 0 | Perform general office duties, such as filing, answering telephones, and handling routine correspondence. |
| `sparse` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 2 | 0 | Code documents according to company procedures. |
| `sparse` | `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 3 | 0 | Prepare purchase orders and expense reports. |

## 5. Innermost Leaf O*NET Tasks — Already Covered (>=5 Prompts)

| SOC | occupation | idx prompts | apex | innermost O*NET 30.0 leaf task |
|---|---|---:|---:|---|
| `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 14 | 2 | Compile statistical, financial, accounting, or auditing reports and tables pertaining to such matters as cash receipts, expenditures, accounts payable and receivable, and profits and losses. |
| `13-2011.00` | Accountants and Auditors | 32 | 4 | Compute taxes owed and prepare tax returns, ensuring compliance with payment, reporting, or other tax requirements. |
| `13-2011.00` | Accountants and Auditors | 5 | 5 | Audit payroll and personnel records to determine unemployment insurance premiums, workers' compensation coverage, liabilities, and compliance with tax laws. |
| `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 31 | 12 | Classify, record, and summarize numerical and financial data to compile and keep financial records, using journals and ledgers or computers. |
| `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 13 | 4 | Calculate, prepare, and issue bills, invoices, account statements, and other financial statements according to established procedures. |
| `13-2011.00` | Accountants and Auditors | 374 | 159 | Prepare, examine, or analyze accounting records, financial statements, or other financial reports to assess accuracy, completeness, and conformance to reporting and procedural standards. |
| `13-2011.00` | Accountants and Auditors | 69 | 7 | Prepare, analyze, or verify annual reports, financial statements, and other records, using accepted accounting and statistical procedures to assess financial condition and facilitate financial planning. |
| `13-2011.00` | Accountants and Auditors | 6 | 2 | Establish tables of accounts and assign entries to proper accounts. |
| `13-2011.00` | Accountants and Auditors | 173 | 99 | Review accounts for discrepancies and reconcile differences. |
| `13-2011.00` | Accountants and Auditors | 50 | 0 | Inspect account books and accounting systems for efficiency, effectiveness, and use of accepted accounting procedures to record transactions. |
| `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 10 | 3 | Debit, credit, and total accounts on computer spreadsheets and databases, using specialized accounting software. |
| `43-3031.00` | Bookkeeping, Accounting, and Auditing Clerks | 12 | 0 | Comply with federal, state, and company policies, procedures, and regulations. |
| `13-2011.00` | Accountants and Auditors | 98 | 0 | Examine and evaluate financial and information systems, recommending controls to ensure system reliability and data integrity. |
| `13-2011.00` | Accountants and Auditors | 8 | 1 | Report to management about asset utilization and audit results, and recommend changes in operations and financial activities. |
| `13-2011.00` | Accountants and Auditors | 71 | 0 | Advise clients in areas such as compensation, employee health care benefits, the design of accounting or data processing systems, or long-range tax or estate plans. |

## 6. Competing Benchmarks in Your Domains (from Mercor's 29-Benchmark Index)

| benchmark | released | institution | public tasks | grading | domains |
|---|---|---|---:|---|---|
| [AEC-Bench](https://arxiv.org/abs/2603.29199) | 2026-03 | Nomic AI | 196 | Programmatic | Architecture and Engineering, Construction and Extraction, Management |
| [APEX-1](https://www.mercor.com/apex/apex-v1-leaderboard/) | 2025-09 | Mercor | 100 | LLM judge (rubric) | Business and Financial Operations, Legal, Healthcare Practitioners and Technical |
| [APEX-Accounting](https://www.mercor.com/apex/apex-accounting-leaderboard/) | 2026-07 | Mercor | 10 | LLM judge (rubric) | Business and Financial Operations, Office and Administrative Support |
| [APEX-Agents](https://www.mercor.com/blog/introducing-apex-agents/) | 2026-01 | Mercor | 480 | LLM judge (rubric) | Business and Financial Operations, Legal |
| [AutomationBench](https://zapier.com/blog/introducing-automationbench/) | 2026-04 | Zapier | 600 | Programmatic | Business and Financial Operations, Office and Administrative Support, Sales and Related |
| [CRMArena-Pro](https://arxiv.org/abs/2505.18878) | 2025-05 | Salesforce AI Research | 4280 | Hybrid | Sales and Related, Office and Administrative Support, Business and Financial Operations |
| [EnterpriseOps-Gym](https://enterpriseops-gym.github.io/) | 2026-03 | ServiceNow | 649 | Programmatic | Office and Administrative Support, Computer and Mathematical, Business and Financial Operations |
| [PRBench](https://labs.scale.com/papers/prbench) | 2025-11 | Scale AI | 1100 | LLM judge (rubric) | Business and Financial Operations, Legal |
| [SWE-Lancer](https://arxiv.org/abs/2502.12115) | 2025-02 | OpenAI | 463 | Hybrid | Computer and Mathematical, Management |
| [SpreadsheetBench 2](https://arxiv.org/abs/2606.29955) | 2026-03 | Renmin University, AfterQuery, and others | 321 | Hybrid | Business and Financial Operations, Office and Administrative Support |
| [The Agent Company](https://the-agent-company.com) | 2024-12 | Carnegie Mellon University | 175 | Hybrid | Computer and Mathematical, Business and Financial Operations, Office and Administrative Support |
| [tau2-Bench Telecom](https://arxiv.org/abs/2506.07982) | 2025-06 | Sierra | 114 | Programmatic | Office and Administrative Support |
| [tau3-Banking](https://sierra.ai/blog/bench-advancing-agent-benchmarking-to-knowledge-and-voice) | 2026-03 | Sierra | 97 | Programmatic | Office and Administrative Support, Business and Financial Operations |

---
*Source data: Mercor US Benchmark Map (https://www.mercor.com/research/labor-index/benchmark-map/) & US DOL O*NET 30.0.*
