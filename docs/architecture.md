# System architecture

## Process flow

```mermaid
flowchart LR
    Infeed[Baggage infeed] --> Main[Main conveyors]
    Main --> Decision[Operator suspect flag]
    Decision --> Normal[Nominal delivery route]
    Decision --> Sorter[Pivot-arm sorter]
    Sorter --> Inspection[Separate inspection area]
    Normal --> Carousel[Delivery carousel]
    Main --> RFID1[RFID reader 1]
    RFID1 --> History[Identification record]
    RFID2[RFID reader 2] --> Check[Identification check]
    History --> Check
    Check --> Alarm[Visual and audible alarm]
```

The diagram summarizes functional relationships. Consult the scene for the actual physical ordering and branches. The simulation's suspect flag comes from an operator control.

## PLC organization described in the report

OB1 calls a communication function and dedicated application blocks. The detailed chapter describes ten networks, including seven FBs and two RFID FCs. The report abstract's shorter block count is superseded here by that detailed listing.

| Block | Reported role |
| --- | --- |
| FC9000 | Factory I/O template memory communication function |
| FB1 | Main start/stop control and CA conveyor route |
| FB2 | CD route control and passage conditions |
| FB3 | Up/down counting and inspection-area state |
| FB4 | Suspect-baggage handling and pivot-arm sorter |
| FB5 | Restart conditions and roller stops |
| FB6 | Arrival counting and numeric display |
| FC1 | First RFID reader and identification processing |
| FC2 | Second RFID reader, checking, and alarms |
| FB7 | Carousel command |

The report describes a CTU counter, a CTUD counter with a preset of five, and a six-second TON for the diversion sequence. These are described configuration values whose behavior should be verified in the supplied project.

## RFID revisions

The early design writes and checks a simple RFID value. The validation chapter describes alarm behavior using that flag-based revision.

The later design reads a baggage ID, captures it after a 100 ms timer, and stores timestamped records in DB11. It describes `Current_Data` and an ID-history array `MEMORY-RFID[0..100]`. The second reader searches the recorded IDs and triggers an alarm when the read ID is absent. The report also describes manual alarm clearing in this revision.

![SCL identification-history logic](../media/rfid-history-scl.png)

*Original SCL screenshot from the report's revised FC1 section.*

![RFID data block](../media/rfid-data-block.png)

*Original DB11 screenshot from the project report.*

Confirm the revision implemented in the supplied project before interpreting a particular input value as accepted or rejected. The document contains both designs and their descriptions are not interchangeable.

## Reference I/O addresses

| Signal | Report address |
| --- | --- |
| Start BHS | `%I16.4` |
| Stop BHS | `%I16.5` |
| Suspect flag | `%I16.6` |
| Clear | `%I16.7` |
| Emergency-stop input | `%I17.0` |
| RFID presence sensors | `%I17.2`, `%I17.3` |
| RFID read data | `%ID38`, `%ID42` |
| RFID command registers | `%QD34`, `%QD38` |
| Numeric display | `%QD30` |
| Alarm siren | `%Q20.0` |
| Warning light | `%Q24.0` |

This table transcribes selected report addresses. Verify them against the actual PLC and scene mapping. The report uses a normal Stop BHS signal and a separate emergency-stop input. Its terminology occasionally conflates them, so the control implementation needs to be checked independently before any hardware use.

## Controller configuration

The report identifies a CPU 1511-1 PN, part number `6ES7 511-1AK00-0AB0`, firmware V1.8, and a reference Ethernet address of `192.168.0.1`. The package was inspected as files during publication. The configured device has not been reopened in TIA Portal during that preparation.

![TIA Portal hardware configuration](../media/plc-hardware.png)
