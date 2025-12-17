# NSC-Exosome Therapy Simulation for Spinal Cord Injury

## Project Overview
This project simulates the therapeutic effects of Neural Stem Cell-derived Exosomes (NSC-Exos) on secondary spinal cord injury (SCI). 

Based on current research, secondary injury following SCI is driven by neuroinflammation, characterized by high levels of pro-inflammatory cytokines such as **TNF-α** and **IL-6**. This Python simulation models the biological mechanism where NSC-Exosome treatment modulates microglia activity, leading to a reduction in these inflammatory markers and promoting tissue repair.

This tool was developed as part of the **BS21010** module group project.

## Features
* **Data Generation:** Creates a simulated dataset of SCI patients with acute inflammation levels.
* **Treatment Logic:** Models the immunomodulatory effect of exosomes (reduction of TNF-α/IL-6).
* **Data Visualization:** Generates a bar chart comparing pre-treatment and post-treatment cytokine levels.
* **Robustness:** Includes error handling for file operations and data processing.

## Prerequisites
To run this simulation, you need:
* **Python 3.x** installed on your machine.
* **Matplotlib** library for generating the graph.

## Installation
1.  Clone this repository or download the `sci_exosome_simulation.py` file.
2.  Install the required library using pip:
    ```bash
    pip install matplotlib
    ```

## How to Run
1.  Open your terminal or command prompt.
2.  Navigate to the folder containing the script.
3.  Run the following command:
    ```bash
    python sci_exosome_simulation.py
    ```

## Output
* **Console:** The script will print a summary of patient outcomes (Recovery vs. Chronic Inflammation) to the terminal.
* **Files:** * `sci_patient_data.csv`: Contains the raw simulated patient data.
    * `exosome_treatment_results.png`: A bar chart visualizing the reduction in inflammation.

## Authors
* **Ghulam Mohiuddin** - Code Development
* **Shrestha Mahapatra** - Research/Documentation
* **Hajrana batool** - Research/Design
