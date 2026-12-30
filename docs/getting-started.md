# Open and run the project

## Software requirements

Use Windows with a licensed TIA Portal installation capable of opening the supplied V17 project, matching S7-PLCSIM, and a Factory I/O edition that supports the Siemens simulation driver. Install the products separately. Their installers and licenses are outside this repository.

The exact Factory I/O version used to save the scene was not established during packaging. Record your installed versions when reproducing the project.

## Open the Siemens project

1. Download `tia-portal-project.zip` from the v1.0.0 release.
2. Check its SHA-256 against `siemens/SHA256SUMS.txt`.
3. Extract the ZIP into a writable local folder. Keep the complete directory tree together.
4. In TIA Portal V17, select **Open existing project**, browse into the extracted `FactoryIO_Template_S7-1500_ TESTE PFE_V18 - Copy` folder, and open `FactoryIO_Template_S7-1500_ TESTE PFE_V18.ap17`.
5. Inspect the configured CPU, program blocks, PLC tags, and HMI objects. Compile the project and review any diagnostic messages.

The ZIP is a standard compressed folder. Extract it with Windows before opening the `.ap17` project. Its accompanying `System` and `IM` files remain necessary project context. A newer TIA Portal version may request an upgrade. Preserve the supplied archive and upgrade a separate extracted copy.

## Start PLC simulation

Select the S7-1500 device, use **Start simulation**, load the compiled configuration and software into the matching simulator, then place the simulated CPU in **RUN**. Check the simulator and TIA Portal diagnostics before connecting the scene.

The supplied project is derived from a Factory I/O simulation template. Preserve its communication function and OB1 call when evaluating it. Factory I/O documents the template and input-address requirements for S7-PLCSIM. [Factory I/O S7-PLCSIM driver guide](https://docs.factoryio.com/manual/drivers/s7-plcsim/)

## Open Factory I/O

1. Download `factory-io/final-inchalah.factoryio` using GitHub's raw-file download, or clone/download the repository.
2. Open the scene through Factory I/O's file menu.
3. Open the Drivers window with **F4** and inspect the saved driver and mapping.
4. For a standard S7-PLCSIM setup, select the matching Siemens S7-PLCSIM model and configuration. Keep the supplied scene mapping and PLC address ranges aligned.
5. Connect the driver, confirm its connected indication, and start the scene in Run mode.

Factory I/O describes driver selection, tag mapping, the connection indication, and scene execution in its controller tutorial. [Controlling with a PLC](https://docs.factoryio.com/getting-started/controlling-with-a-plc/)

The report also discusses the Ethernet Siemens S7-1200/1500 driver. That is a separate controller connection path. Use it only when your actual controller or supported simulator provides the required endpoint, and match its CPU/IP configuration. [Siemens Ethernet driver](https://docs.factoryio.com/manual/drivers/s7-1200-1500/)

## Reproduce the reported scenarios

Start with normal flow and observe the conveyors, carousel, and counter. Then flag a bag with the supplied suspect control and observe diversion. Exercise the configured RFID condition and observe the visual/audio alarm. Compare the actual block logic against the two RFID revisions described in `docs/architecture.md`.

Use the result screenshots as reference evidence and record a new test outcome for your software versions.

## Troubleshooting

| Symptom | Checks |
| --- | --- |
| TIA Portal cannot open the file | Confirm V17 compatibility, a complete extracted folder, a writable local path, and available components |
| Upgrade requested | Preserve the original ZIP and upgrade an extracted copy |
| Scene fails to connect | Check the selected driver/model, simulator RUN state, and the template communication function |
| Sensors or outputs map incorrectly | Compare the scene mapping with the actual PLC tag table and configured offsets |
| RFID behavior differs from the report | Identify whether the opened project implements the early flag-based logic or the later ID-history logic |

The supplied archive preserves generated WinCC runtime databases and original backup files. These account for much of its download size.
