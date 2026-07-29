# Credit Scoring FastAPI

A small credit-scoring demonstration project built with FastAPI, scikit-learn, and Streamlit. It exposes a model-backed HTTP endpoint and a simple application form that calls that endpoint.

The project is intended for learning and prototyping. It is not a production credit-decision system and must not be used as the sole basis for real lending decisions.

## Features

- Logistic Regression model for predicting a customer's default risk.
- FastAPI service with a typed `POST /score` endpoint.
- Streamlit form for submitting a credit-card application.
- Pretrained model included in `model.pkl` for immediate local use.
- Training script for rebuilding the model from a CSV dataset.

## Architecture

```text
Streamlit form (app.py)
        |
        | POST /score
        v
FastAPI service (service.py)
        |
        v
scikit-learn model (model.pkl)
```

The service sends the five application fields to the model. The model predicts the `default` class; the API returns `approved: true` when the predicted class is not default.

## Requirements

- Python 3.10 or newer
- `pip`

## Installation

Clone the repository and create an isolated Python environment:

```bash
git clone https://github.com/GregKuklin/credit-scoring-fastapi.git
cd credit-scoring-fastapi
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run the application

Start the API in one terminal from the project root:

```bash
uvicorn service:app --reload
```

The service is available at `http://127.0.0.1:8000`. FastAPI's interactive OpenAPI documentation is available at `http://127.0.0.1:8000/docs`.

In another terminal, with the same environment activated, start the Streamlit interface:

```bash
streamlit run app.py
```

Streamlit will print the local URL, normally `http://localhost:8501`. Keep the API running while using the form because the interface submits requests to `http://127.0.0.1:8000/score`.

## API reference

### `POST /score`

Scores a credit-card application.

Request body:

```json
{
  "age": 27,
  "income": 32.0,
  "education": true,
  "work": true,
  "car": false
}
```

| Field | Type | Description |
| --- | --- | --- |
| `age` | integer | Applicant age. The Streamlit form accepts applicants aged 18 or older. |
| `income` | number | Income in thousands of rubles. |
| `education` | boolean | Whether the applicant has a higher-education degree. |
| `work` | boolean | Whether the applicant has stable employment. |
| `car` | boolean | Whether the applicant owns a car. |

Example request:

```bash
curl -X POST http://127.0.0.1:8000/score \
  -H "Content-Type: application/json" \
  -d '{"age":27,"income":32,"education":true,"work":true,"car":false}'
```

Response:

```json
{
  "approved": true
}
```

`approved` is a boolean decision derived from the model's default-risk prediction. It does not include a confidence score or an explanation of individual factors.

## Retraining the model

Run the training script from the project root:

```bash
python train.py
```

The script reads `data/scoring.csv`, trains a class-balanced `LogisticRegression` model, and overwrites `model.pkl`. The CSV must contain these columns in this order:

```text
age,income,education,work,car,default
```

`default` is the target label. The five preceding fields are model features and must use the same meanings and encoding as the API input: `education`, `work`, and `car` are represented as `0` or `1` in the training data.

The `data/` directory is intentionally ignored by Git because datasets can be large or sensitive. Supply your own compatible `data/scoring.csv` before retraining. The committed `model.pkl` allows scoring without the training dataset.

## Project structure

```text
.
|-- app.py             # Streamlit application form
|-- service.py         # FastAPI scoring endpoint
|-- train.py           # Model training script
|-- model.pkl          # Pretrained scikit-learn model
|-- requirements.txt   # Runtime and training dependencies
`-- data/scoring.csv   # Local training data (not tracked)
```

## Limitations

- The endpoint has no authentication, persistence, rate limiting, monitoring, or error-handling layer for network failures.
- Model quality should be measured and validated before any real-world use; the current training script contains only optional, commented-out precision and recall calculations.
- The model may encode bias from its source data. Any production use requires fairness, legal, privacy, security, and model-risk review.
- API input validation currently enforces types through Pydantic; the 18-year age threshold is enforced by the Streamlit form rather than the API.

## License

No license has been specified for this repository. Contact the repository owner before redistributing or using it beyond evaluation and learning purposes.
