# Polar Shortest Path

This repository computes and visualizes the shortest path in a polar grid sector using Dijkstra's algorithm.


## Parameters

| Name | Description |
|------|-------------|
| I    | Inner radius of the polar grid |
| O    | Outer radius of the polar grid |
| T    | Total angle in degrees         |
| K    | Number of angular divisions    |
| H    | Number of radial divisions     |

## How to Run

```bash
python main.py -I 7 -O 10 -T 75 -K 14 -H 5
```
Or use default parameters:
```bash
python main.py
```

## Output
- Prints start/goal node IDs, shortest path node sequence, and path length.
- Displays a matplotlib plot of the polar grid with the shortest path highlighted.

## Example Visualization
Parameters used for the example plot:
* I = 7
* O = 10
* T = 75
* K = 14
* H = 5

![Example Output](example_plot.png)