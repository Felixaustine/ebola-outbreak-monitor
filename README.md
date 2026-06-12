Ebola Outbreak Monitor

An interactive public-health dashboard for exploring the Ebola outbreak in the Democratic Republic of the Congo and Uganda, regional preparedness in Kenya, historical outbreak patterns and short-term forecasting performance.

Project purpose

Ebola outbreak data is often published through separate situation reports and at irregular intervals. This project brings the information together in one dashboard so users can explore reported cases, deaths, geographic spread, contact-tracing activity and model performance.

Dashboard sections

- Current outbreak situation
- Regional preparedness
- Geographic and operational risk
- Historical Ebola outbreak comparison
- Seven-day forecast evaluation
- Data sources and project limitations

Data science work

The project involved:

- collecting and cleaning historical and current outbreak data
- harmonising irregular reporting dates
- creating case, death and risk indicators
- engineering lag and rolling-window features
- comparing baseline and machine-learning forecasting methods
- evaluating models using chronological validation
- presenting the findings in an interactive Streamlit dashboard

The seven-day rolling baseline was retained because it performed better than the more complex models during chronological testing.

Tools

- Python
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Streamlit

Important note

This dashboard is an analytical and educational project. It is not an official surveillance platform and should not replace information from ministries of health, WHO, Africa CDC, CDC or other public-health authorities.

Run locally

Install the required packages:

pip install -r requirements.txt

Then launch the dashboard:

streamlit run app.py
