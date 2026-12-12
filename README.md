# RAID Capacity Estimator

Created and owned by Shoukhin.

Estimate nominal data capacity and unused mixed-drive capacity for common RAID layouts.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "layout": "raidz2",
  "disks": [
    1000,
    1000,
    2000,
    1000
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed; invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Layout stripe, mirror, raidz1/2/3 and positive disk sizes in bytes. |
| Output | Raw bytes, modeled usable bytes, parity/redundancy overhead and unused mixed-size capacity. |
| Limitations | Simplified equal-smallest-member model for RAIDZ and mirrors, sum for stripes. Excludes filesystem metadata, alignment, slop space, compression and operational fault tolerance. |

Use synthetic or authorized inputs. Review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Raid #Storage #Nas #CapacityPlanning #Disk #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
