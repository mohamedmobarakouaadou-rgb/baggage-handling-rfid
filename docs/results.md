# Original screenshots and reported results

The images below were extracted directly from the author's final-year report. They show the simulated process and PLC monitoring used in the report. English captions explain the evidence while preserving the original application labels visible in the captures.

## Normal baggage flow

![Normal operation](../media/normal-operation.png)

The report describes the conveyors carrying bags along the nominal route after a start command. The screenshot shows the running Factory I/O scene and its operator panel.

## Suspect-baggage diversion

![Suspect baggage diverted toward the inspection route](../media/suspect-baggage-diversion.png)

The report describes memorizing a suspect state and actuating a pivot-arm sorter when the bag reaches its detection point. A six-second TON participates in the described diversion reset sequence.

## RFID alarm scenario

![Visual RFID alarm in the simulation](../media/rfid-alarm.png)

The report associates this scene with a warning light and alarm siren. The validation chapter follows the earlier flag-based RFID design. A later chapter describes ID-history checking. Match a reproduced test to the program revision actually loaded.

## Baggage counting

![Baggage counter in the simulation](../media/baggage-counter.png)

The report describes incrementing the arrival counter on a sensor edge and transferring its value to a numeric display. The screenshot is the report's scene evidence for the counting scenario.

## Evidence limits

The report records functional scenario outcomes and monitoring screenshots. It supplies no measured throughput improvement, statistical RFID-read reliability, or field-deployment acceptance results. Screenshots support the reported simulation scenarios. The provided archive and scene still require a fresh end-to-end run to establish reproducibility on another installation.

## Suggested reproduction record

For each scenario, record the TIA Portal, S7-PLCSIM, and Factory I/O versions, the PLC revision, input actions, observed output sequence, and pass/fail outcome. A short new screen recording can accompany that record when available.
