\# Red Pitaya Signal Acquisition Toolkit



\## Overview

This repository contains a Python-based framework for automated signal generation and acquisition using \*\*Red Pitaya\*\* (SDR \& Laboratory instruments). 



I transitioned the core logic from legacy \*\*MATLAB\*\* scripts to a modern \*\*Object-Oriented Python\*\* architecture to improve scalability and integration with data science workflows.



\## Key Features

\- \*\*SCPI Communication\*\*: Robust TCP/IP interface for instrument control.

\- \*\*Hardware Abstraction\*\*: Includes a "Mock Mode" to simulate signal acquisition without physical hardware.

\- \*\*DSP Ready\*\*: Designed to export raw data for spectral analysis and filtering.



\## Tech Stack

\- \*\*Language\*\*: Python 3.x

\- \*\*Libraries\*\*: NumPy (Data processing), Matplotlib (Visualization)

\- \*\*Protocol\*\*: SCPI over TCP/IP



\## How to use

1\. Install dependencies: `pip install -r requirements.txt`

2\. Run the client: `python src/redpitaya\_client.py`

