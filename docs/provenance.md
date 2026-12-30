# Source provenance and packaging

The source material was supplied directly by Mohamed Mobarak Ouaadou.

| Material | Source |
| --- | --- |
| Technical descriptions | `PFE-MOMEED-MOBARAK-OUAADOU.docx` |
| Scene | `final-inchalah.factoryio` |
| Siemens project | Complete `FactoryIO_Template_S7-1500_ TESTE PFE_V18 - Copy` folder |
| Development period | Author's confirmation of March 3–July 16, 2026 |

## Image provenance

| Published image | Embedded report image | Report context |
| --- | --- | --- |
| `baggage-system-overview.png` | `image58.png` | Factory I/O handling scene |
| `normal-operation.png` | `image114.png` | Figure 81, normal scenario |
| `suspect-baggage-diversion.png` | `image117.png` | Diversion validation near Figures 82–83 |
| `rfid-alarm.png` | `image119.png` | Figure 85, warning light and siren |
| `baggage-counter.png` | `image121.png` | Figure 87, numeric display scenario |
| `rfid-history-scl.png` | `image101.png` | Figure 70, revised FC1 history logic |
| `rfid-data-block.png` | `image106.png` | Figure 75, DB11 |
| `plc-hardware.png` | `image108.png` | Figure 77, hardware configuration |

The images preserve the original embedded files. The published explanations and captions are in English. Original application labels visible inside the screenshots remain part of the source evidence.

## Integrity checks

`siemens/manifest.csv` lists every file in the supplied Siemens folder with relative path, size, and SHA-256. The archive preserves the original folder structure, including runtime databases, backups, and generated files. `siemens/SHA256SUMS.txt` identifies the archive, and `factory-io/SHA256SUMS.txt` identifies the scene.

Project-file metadata identifies version `17.0.0.0` in the `.ap17` entry. The directory and base filename include `V18`. The actual project file is the compatibility evidence used in the opening guide.

The report was text-extracted and its figures were inspected. Drafting prompts embedded in the report were treated as source-document content and excluded from the English project explanation. The report was not converted into an English facsimile. The English technical account focuses on project methods, results, and reproduction.

The report's revision history, figure captions, and runtime screenshots do not independently prove the exact program revision in the supplied archive. Reproduction should resolve that question in TIA Portal.
