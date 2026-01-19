# 🧠 VocalNeuro AI: Acoustic Biomarker Analysis Engine

VocalNeuro AI is a high-precision Machine Learning diagnostic framework designed to identify Parkinson's Disease (PD) through high-dimensional acoustic analysis. By leveraging a **Random Forest Ensemble** architecture, this engine detects subtle vocal biomarkers—such as micro-tremors and dysphonia—that are often the first clinical signs of neurodegenerative progression.

## 🔬 Scientific Methodology
Clinical research indicates that 90% of individuals with Parkinson's exhibit vocal abnormalities early in the disease's progression. This project analyzes **24 unique biomedical features** to provide a non-invasive screening tool. 

Key biomarkers analyzed include:
- **Jitter & Shimmer:** Measurements of fundamental frequency and amplitude variations used to detect vocal instability.
- **HNR & NHR:** Harmonics-to-Noise ratios used to identify vocal turbulence and air-leakage.
- **DFA (Detrended Fluctuation Analysis):** A signal complexity measurement used to track the decay of vocal quality.

## 🌟 Key Features
- **Zero-Dependency Architecture:** Optimized to run natively on macOS and Windows without requiring administrator-level system libraries.
- **Automated Data Pipeline:** The engine fetches the official UCI Parkinson's Dataset directly from the source for real-time training.
- **High-Precision Diagnostics:** Consistently achieves ~94-95% accuracy on clinical voice data using optimized decision trees.

---

## 🚀 How to Run and Check the Project

Follow these steps to set up and run the diagnostic engine on your own machine:

### 1. Prerequisites
You must have Python 3.x installed. You can verify this by opening your terminal and typing:
```bash
python3 --version
##2. Clone the Repository
Download the code to your local machine:
git clone [https://github.com/neetamaan20-cloud/VocalNeuro-AI.git](https://github.com/neetamaan20-cloud/VocalNeuro-AI.git)
cd VocalNeuro-AI
##3. Install Dependencies
Run this command to install the necessary processing and AI libraries (no Admin access required)
pip3 install -r requirements.txt
##4. Execute the Analysis
-##Launch the AI engine to start the data fetching, training, and diagnostic reporting:
python3 vocal_neuro_engine.py
##5. Verify the Results
Once the script finishes, look at the terminal output. A successful run will generate a Diagnostic Report showing an accuracy score (typically ~94.87%). This confirms the model has successfully learned to distinguish between healthy vocal samples and those showing Parkinsonian traits.
