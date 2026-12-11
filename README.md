# EcoSync – Smart Energy Monitoring System

## 1. Project Overview
EcoSync is an AI-powered smart energy monitoring prototype designed to help manufacturing industries monitor machine energy consumption, production output and energy efficiency.

It provides a dashboard with machine-wise energy details and a voice assistant for accessing energy insights.

## 2. Problem Statement
Manufacturing industries may face difficulties identifying abnormal energy consumption and monitoring machine-level energy efficiency.

EcoSync aims to make energy monitoring easier through a centralized dashboard and voice-based interaction.

## 3. Key Features
- Machine-wise energy monitoring
- Energy consumption and production tracking
- Energy consumption per unit calculation
- Machine status monitoring
- Energy insights and recommendations
- Interactive energy report
- Voice-based question and answer
- Speech-to-text and text-to-speech integration
- Dark green dashboard interface

## 4. Technologies Used
- HTML
- CSS
- JavaScript
- Python
- Flask
- Vachana AI API (Speech-to-Text and Text-to-Speech)

## 5. Project Architecture
Frontend (HTML, CSS, JavaScript)  
↓  
Flask Backend (Python)  
↓  
Speech API Integration  
↓  
Voice Response and Energy Insights

## 6. Machine Demo Data

| Machine | Status | Energy | Production |
|---|---|---:|---:|
| Machine 01 | Running | 42.5 kWh | 100 units |
| Machine 02 | Idle | 18 kWh | 0 units |
| Machine 03 | Running | 68 kWh | 80 units |

Total Energy Consumption: 128.5 kWh  
Total Production: 180 units

*Note: These are illustrative prototype values, not live industrial measurements.*

## 7. How to Run the Project

1. Open the EcoSync project folder in VS Code.
2. Install the required Python packages.
3. Configure the API key in the `.env` file.
4. Activate the required Python environment.
5. Run the backend:

```bash
python app.py
```

6. Open `index.html` in a browser.
7. Test the dashboard and voice assistant.

## 8. Expected Outcome
EcoSync provides a simple way to monitor machine energy consumption, understand production-related energy usage and access energy insights through voice interaction.

## 9. Future Enhancements
- Real-time IoT sensor integration
- Live industrial machine data
- Advanced AI-based energy prediction
- Historical energy analytics
- Automated energy optimization recommendations

## 10. Project Name
**EcoSync – Smart Energy Monitoring System**