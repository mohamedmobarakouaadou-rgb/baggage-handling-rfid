# RFID Baggage Handling and Traceability

A university final-year project combining Siemens PLC programming, RFID traceability, and a Factory I/O baggage-handling simulation.

**Author — Mohamed Mobarak Ouaadou**  
**Development period — March 3 to July 16, 2026**

![Baggage-handling simulation with conveyors and a sorting area](media/baggage-system-overview.png)

*Original Factory I/O screenshot extracted from the final project report.*

## What the project does

The system coordinates baggage conveyors, diverts an operator-flagged suspect bag toward a separate inspection area, tracks bags with two simulated RFID readers, triggers alarms, counts arrivals, and controls a delivery carousel.

The project was developed in the context of an ONDA internship concerning baggage handling at Rabat–Salé Airport. The supplied evidence demonstrates an academic simulation. The operator supplies the suspect-baggage signal in the simulation.

## Why it is useful

Automated diversion supports inspection while maintaining the intended main-flow operation. RFID records provide an identification history, while alarms and counters make system behavior visible during testing. The modular PLC design also provides a practical example of organizing an industrial control application into reusable functional blocks.

## Explore and download

- [Factory I/O scene](factory-io/final-inchalah.factoryio)
- [Complete Siemens project ZIP](https://github.com/mohamedmobarakouaadou-rgb/baggage-handling-rfid/releases/download/v1.0.0/tia-portal-project.zip)
- [Opening and simulation guide](docs/getting-started.md)
- [System and PLC architecture](docs/architecture.md)
- [Original screenshots and reported results](docs/results.md)
- [English technical project report](docs/project-report.md)
- [File provenance and verification](docs/provenance.md)
- [Historical publication notes](docs/history.md)

## Tools and supplied files

| Item | Supplied baseline |
| --- | --- |
| PLC platform | Siemens S7-1500, CPU 1511-1 PN described in the report |
| PLC languages | Ladder Diagram and SCL |
| Siemens project | `.ap17`, internal project version `17.0.0.0` |
| Process simulation | `final-inchalah.factoryio` |
| Validation evidence | Original Factory I/O and TIA Portal screenshots from the report |
| Distribution | Repository for documentation and the scene, release asset for the complete Siemens folder |

The Siemens folder and project filename contain `V18`, while the supplied project file identifies V17. Start with TIA Portal V17 and matching S7-PLCSIM. Consult the opening guide before upgrading a copy.

## Reported validation scenarios

| Scenario | Reported observation |
| --- | --- |
| Normal baggage flow | Main conveyors and carousel operate through the nominal route |
| Suspect baggage | A pivot-arm sorter redirects a flagged bag |
| RFID checking | Reader logic and the alarm path respond to the configured identification condition |
| Counting | A PLC counter updates the Factory I/O numeric display |

![Suspect baggage diversion in Factory I/O](media/suspect-baggage-diversion.png)

*Original report evidence of the diversion scenario. Detailed result interpretation is available in the results document.*

The report contains an initial RFID flag-based design and a later ID-history design. Their behavior is documented separately so readers can compare the report against the supplied PLC project. Reopening and executing the supplied files was not performed during repository preparation.

## Repository layout

```text
baggage-handling-rfid/
  README.md
  factory-io/
    final-inchalah.factoryio
  siemens/
    README.md
    manifest.csv
    SHA256SUMS.txt
  docs/
  media/
  tools/
```

## Historical calendar

The author supplied March 3–July 16, 2026 as the development period. The historical calendar is reconstructed during publication, using weekdays, weekends in the final two weeks, and Moroccan holiday exclusions. Its varying entry volumes and timestamps are assigned for presentation. They do not establish original daily work or commit counts. The supplied source folder contains no original Git history. See the historical publication notes for the schedule and references.
