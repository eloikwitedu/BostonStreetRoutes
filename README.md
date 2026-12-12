# Boston Street Routes

**Course:** COMP 7010 – Advanced Algorithms  
**Institution:** Wentworth Institute of Technology  
**Semester:** Fall 2026  
**Authors:** Kevin Eloi, Hendrick Octavius, Gopesh Ganatra

## Project Overview

This research project implements and compares three shortest-path algorithms using Boston's real-world road network:

- Dijkstra's Algorithm
- Bidirectional Dijkstra's Algorithm
- A* Search Algorithm

The objective is to evaluate how these algorithms differ in computational efficiency while maintaining optimality when finding the shortest route between two locations.

## Installation

Python 3 is required to run this project.

Download or clone the repository and navigate to the project directory. Install the required Python dependencies using the following command:

`python3 -m pip install osmnx networkx pandas numpy matplotlib`

## Dataset

The Boston road network was retrieved from OpenStreetMap using the OSMnx Python library and stored in GraphML format.

| Property | Description |
|---|---|
| Geographic coverage | Boston, Massachusetts |
| Vertices | 11,465 |
| Edges | 26,167 |
| Graph type | Directed and weighted |
| Edge weights | Distance in meters |
| Vertex attributes | Geographic coordinates |
| Data source | OpenStreetMap |

## Running the Experiments

From the root directory of the project, execute:

`python3 project.py`

The experimental procedure consists of:

- Selecting 1,000 random source-destination pairs.
- Executing each of the three algorithms on the same pairs.
- Performing five trials per pair per algorithm and averaging the runtime.
- Validating shortest-path distances against NetworkX.

The following performance metrics are collected:

- Average runtime (milliseconds)
- Number of vertices explored
- Number of vertices in the final path
- Shortest-path distance (meters)

## Reproducing the Results

To execute the experiments and generate the corresponding plots with a single command, run:

`python3 project.py && python3 analysis.py`

To regenerate the plots using previously collected experimental data, run:

`python3 analysis.py`

The primary visualizations compare the average runtime and number of vertices explored across all three algorithms.

Runtime measurements may vary depending on the hardware, operating system, and available computational resources.

## References

- OpenStreetMap: https://www.openstreetmap.org/
- OSMnx: https://osmnx.readthedocs.io/
- NetworkX: https://networkx.org/
- Cormen, T. H., et al. *Introduction to Algorithms*, 3rd Edition. MIT Press, 2009.
- Levitin, A. *Introduction to the Design and Analysis of Algorithms*, 3rd Edition. Pearson, 2012.

## AI-Use Disclosure

OpenAI ChatGPT was used to assist with drafting and formatting this README.