# Benchmark Map Analysis — cars-cranes-obd-j1939

Mapped offline against **Mercor's US Benchmark Map** (`29` benchmarks · `22` O*NET 30.0 families · `923` occupations · `18,797` leaf tasks). Independent open-source tool by October; not affiliated with Mercor.

## 1. Whitespace & Lab-Value Verdict

> **`GREENFIELD WHITESPACE`** — Over 85% of your mapped O*NET leaf tasks have NO benchmark coverage (>=5 prompts) on Mercor's map, and over half have zero prompts at all. High scarcity value for AI labs building novel RL environments, evals, and multimodal datasets.

| metric | value |
|---|---:|
| Mapped innermost O*NET leaf tasks | **40** |
| Uncovered (0 prompts in all 29 benchmarks) | **37** (92.5%) |
| Sparse (1–4 prompts, below Mercor's 5-prompt bar) | **1** (2.5%) |
| Covered (>=5 prompts) | **2** (5.0%) |
| Competing domain benchmarks in Mercor's 29-index | **4** |

## 2. Matched O*NET Job Families

| job family | matched occs | family occ coverage (>=5) | family task coverage (>=5) | domain benchmarks in index |
|---|---:|---:|---:|---|
| Installation, Maintenance, and Repair | 7 | 14.0% | 1.4% | AssetOpsBench, PHMForge |
| Transportation and Material Moving | 4 | 1.9% | 0.1% | NONE |
| Architecture and Engineering | 1 | 33.9% | 4.5% | AEC-Bench, CadEval, PHMForge |

## 3. Matched O*NET Occupations (SOC Level)

| SOC | occupation | family | status | tasks covered (>=5) | tasks >=1 | zero-prompt tasks | APEX >=5 |
|---|---|---|---|---:|---:|---:|---:|
| `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | Installation, Maintenance, and Repair | `covered` | 2/26 (8%) | 2/26 | 24/26 | 0 |
| `49-3023.00` | Automotive Service Technicians and Mechanics | Installation, Maintenance, and Repair | `sparse` | 0/30 (0%) | 7/30 | 23/30 | 0 |
| `49-3042.00` | Mobile Heavy Equipment Mechanics, Except Engines | Installation, Maintenance, and Repair | `uncovered` | 0/20 (0%) | 0/20 | 20/20 | 0 |
| `53-7021.00` | Crane and Tower Operators | Transportation and Material Moving | `uncovered` | 0/11 (0%) | 0/11 | 11/11 | 0 |
| `53-6051.07` | Transportation Vehicle, Equipment and Systems Inspectors, Except Aviation | Transportation and Material Moving | `uncovered` | 0/14 (0%) | 0/14 | 14/14 | 0 |
| `17-2141.02` | Automotive Engineers | Architecture and Engineering | `sparse` | 0/25 (0%) | 3/25 | 22/25 | 0 |
| `49-3011.00` | Aircraft Mechanics and Service Technicians | Installation, Maintenance, and Repair | `sparse` | 0/38 (0%) | 1/38 | 37/38 | 0 |
| `53-3032.00` | Heavy and Tractor-Trailer Truck Drivers | Transportation and Material Moving | `sparse` | 0/29 (0%) | 2/29 | 27/29 | 0 |
| `49-3041.00` | Farm Equipment Mechanics and Service Technicians | Installation, Maintenance, and Repair | `uncovered` | 0/14 (0%) | 0/14 | 14/14 | 0 |
| `49-3053.00` | Outdoor Power Equipment and Other Small Engine Mechanics | Installation, Maintenance, and Repair | `uncovered` | 0/14 (0%) | 0/14 | 14/14 | 0 |
| `53-3053.00` | Shuttle Drivers and Chauffeurs | Transportation and Material Moving | `uncovered` | 0/26 (0%) | 0/26 | 26/26 | 0 |
| `49-3051.00` | Motorboat Mechanics and Service Technicians | Installation, Maintenance, and Repair | `uncovered` | 0/13 (0%) | 0/13 | 13/13 | 0 |

## 4. Innermost Leaf O*NET Tasks — Uncovered & Sparse Gaps (Highest Scarcity)

| status | SOC | occupation | idx prompts | apex | innermost O*NET 30.0 leaf task |
|---|---|---|---:|---:|---|
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Raise trucks, buses, and heavy parts or equipment using hydraulic jacks or hoists. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Measure vehicle emissions to determine whether they are within acceptable limits. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Adjust or repair computer controlled exhaust emissions devices. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Diagnose and repair vehicle heating and cooling systems. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Rebuild gas or diesel engines. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Test drive trucks and buses to diagnose malfunctions or to ensure that they are working properly. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Install or repair accessories. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Inspect, repair, and maintain automotive and mechanical equipment and machinery, such as pumps and compressors. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Align front ends and suspension systems. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Repair or adjust seats, doors, or windows. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Dismount, mount, and repair or replace tires. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Rewire ignition systems, lights, and instrument panels. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Specialize in repairing and maintaining parts of the engine, such as fuel injection systems. |
| `uncovered` | `49-3042.00` | Mobile Heavy Equipment Mechanics, Except Engines | 0 | 0 | Diagnose faults or malfunctions to determine required repairs, using engine diagnostic equipment such as computerized test equipment and calibration devices. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Recondition and replace parts, pistons, bearings, gears, and valves. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Operate valve-grinding machines to grind and reset valves. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Perform routine maintenance such as changing oil, checking batteries, and lubricating equipment and machinery. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Adjust and reline brakes, align wheels, tighten bolts and screws, and reassemble equipment. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Examine and adjust protective guards, loose bolts, and specified safety devices. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Inspect and verify dimensions and clearances of parts to ensure conformance to factory specifications. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Disassemble and overhaul internal combustion engines, pumps, generators, transmissions, clutches, and differential units. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Follow green operational practices involving conservation of water or energy or reduction of solid waste. |
| `uncovered` | `49-3023.00` | Automotive Service Technicians and Mechanics | 0 | 0 | Troubleshoot fuel, ignition, and emissions control systems, using electronic testing equipment. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Inspect brake systems, steering mechanisms, wheel bearings, and other important parts to ensure that they are in proper operating condition. |
| `uncovered` | `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 0 | 0 | Maintain or repair vehicles with alternative fuel systems, including biodiesel, hybrid, or compressed natural gas vehicles. |

## 5. Innermost Leaf O*NET Tasks — Already Covered (>=5 Prompts)

| SOC | occupation | idx prompts | apex | innermost O*NET 30.0 leaf task |
|---|---|---:|---:|---|
| `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 5 | 0 | Attach test instruments to equipment, and read dials and gauges to diagnose malfunctions. |
| `49-3031.00` | Bus and Truck Mechanics and Diesel Engine Specialists | 5 | 0 | Inspect, test, and listen to defective equipment to diagnose malfunctions, using test instruments such as handheld computers, motor analyzers, chassis charts, or pressure gauges. |

## 6. Competing Benchmarks in Your Domains (from Mercor's 29-Benchmark Index)

| benchmark | released | institution | public tasks | grading | domains |
|---|---|---|---:|---|---|
| [AEC-Bench](https://arxiv.org/abs/2603.29199) | 2026-03 | Nomic AI | 196 | Programmatic | Architecture and Engineering, Construction and Extraction, Management |
| [AssetOpsBench](https://ibm.github.io/AssetOpsBench/) | 2025-06 | IBM Research | 467 | Hybrid | Installation, Maintenance, and Repair |
| [CadEval](https://github.com/wgpatrick/cadeval) | 2025-04 | Will Patrick (independent) | 25 | Programmatic | Architecture and Engineering |
| [PHMForge](https://github.com/DeveloperMindset123/PHMForge-A-Scenario-Driven-Agentic-Benchmark-for-Industrial-Asset-Lifecycle-Maintenance) | 2026-04 | Columbia, Georgia Tech and IBM | 75 | Programmatic | Architecture and Engineering, Installation, Maintenance, and Repair |

---
*Source data: Mercor US Benchmark Map (https://www.mercor.com/research/labor-index/benchmark-map/) & US DOL O*NET 30.0.*
