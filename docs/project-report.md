# English technical project report

## Purpose and context

This final-year electrical engineering project investigates baggage handling, suspect-baggage diversion, and RFID traceability in the context of an ONDA internship concerning Rabat–Salé Airport. The author identifies manual isolation of flagged bags and limited downstream tracking as motivating problems.

The implemented educational environment combines a virtual handling line in Factory I/O with Siemens PLC logic. The author's stated development period is March 3–July 16, 2026. This English account is derived from the supplied French report and project files.

## Functional requirements

The main requirements are coordinated conveyor start/stop control, routing of an operator-flagged suspect bag to a separate area, identification at two RFID reading points, indication of an identification mismatch, baggage counting, and delivery-carousel operation.

The operator flag represents the inspection decision. The simulation models the handling response to that decision. Controls and sensors in Factory I/O exchange process data with the PLC environment.

## Mechanical and process model

The scene represents conveyor routes, sensors, a pivot-arm sorter, roller stops, a separate inspection route, and a carousel. The report discusses two process levels and the transport between them. The virtual scene lets the author observe component coordination and the impact of control sequences without constructing a physical baggage line.

The project's mechanical study describes component placement and routing constraints. Factory I/O supplies the simulated parts and environment.

## Automation design

The PLC program uses modular blocks called cyclically from OB1. Ladder logic expresses state commands, set/reset behavior, counters, and timed transitions. SCL supports the revised RFID history-processing logic.

The detailed block listing separates main-flow control, the secondary route, inspection-state tracking, diversion, restart and roller stops, counting, RFID handling, and the carousel. A template communication function connects the simulation to the PLC environment.

The report identifies a Siemens S7-1500 CPU 1511-1 PN. It describes timer and counter instances and maps scene sensors and actuators to PLC addresses. The complete Siemens folder is supplied as a release archive so readers can inspect the actual project.

## Suspect-baggage sequence

The operator flags a bag. The PLC stores the suspect state and uses the sorter-area sensor to initiate diversion. The described outputs coordinate the pivot-arm mechanism and related conveyors. A TON timer participates in restoring the mechanism after the described diversion interval.

Inspection-area occupancy, count values, clear/restart controls, and roller-stop outputs coordinate retention and release. The interaction of these conditions should be reproduced against the scene and actual program blocks.

## RFID traceability

The report includes two stages of RFID development. The earlier implementation writes and checks a simple tag value. The later implementation reads identifiers and stores timestamped records in DB11, using a history array and a downstream search.

The revised first-reader logic includes a 100 ms timer before capturing the ID. A departure edge participates in archiving. The revised second-reader logic compares the detected ID with the history and activates an alarm when it cannot find a match.

The earlier validation text and the later design describe different alarm conditions. This repository preserves that distinction. Readers should identify the implemented version in TIA Portal and record test expectations from that version.

## Counting and carousel

The report describes an arrival counter driven by a sensor edge, with its current value copied to Factory I/O's numeric display. An up/down counter tracks bags within a monitored area and supplies conditions used by the handling sequence.

The carousel uses its own block and start/stop state. The detailed report describes a group of carousel conveyor outputs under that state. Its coordinated behavior is part of the nominal process scenario.

## Validation and results

Four functional scenarios are reported, covering normal baggage flow, suspect-baggage diversion, RFID checking and alarms, and counting. Factory I/O screenshots and TIA Portal monitoring provide the original visual evidence reproduced in `docs/results.md`.

The author reports coherent operation of the simulated handling sequences. The report provides scenario-level conclusions. It does not establish measured production throughput gains or physical installation reliability. The source package has been archived and checked for file integrity during publication, while the software has not been reopened and run in that preparation session.

## Feasibility and economic discussion

The original report includes a feasibility and cost discussion for equipment, integration, operation, maintenance, and prospective gains. Such figures are planning assumptions. Their applicability depends on supplier quotations, actual installation constraints, and measured operating conditions. This repository makes no financial return or deployment-performance claim from those estimates.

## Further development described in the report

The report identifies browser-accessible supervision, integration with airport allocation systems, and industrial data analysis as further development directions. They are prospective work in the report. The published package focuses on the supplied simulation and PLC project.

## Original contribution and supporting tools

The portfolio presents the author's system analysis, process modelling, control-program organization, RFID logic development, and simulation validation as documented in the report. Siemens provides the engineering and PLC simulation environment. Real Games provides Factory I/O and its process parts, and the PLC template includes a third-party communication function. Those supporting tools and components retain their applicable terms.
