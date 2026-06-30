# machine-learning-journey

Machine learning implementations, It separates the "Scratch Engines" (For learning) from the "Domain Logic" (For solve flood problems).

hydrology-ml-journey/
├── data/ # Raw and processed datasets (RWS, CAMELS, GloFAS)
├── notebooks/ # Exploratory work (Week01_Random_Search.ipynb)
├── src/ # Modular Source Code
│ ├── engine/ # SCRATCH LOGIC (grad_descent.py, scratch_lstm.py)
│ ├── hydrology/ # DOMAIN LOGIC (rws_api_client.py, signatures.py)
│ └── utils/ # HELPERS (metrics.py, plotting.py)
├── configs/ #.yaml files for training parameters
├── models/ # Saved weights and checkpoints
└── README.md # Operational contract for the Hydroverify challenge
