import json
from datetime import date

from django.conf import settings
from openai import OpenAI

from .forms import EstimatorForm

# test case value by default, if user donesn't say anything. 
DEFAULTS = {
    "home_country": "CH",
    "host_country": "GB",
    "nationality": "swiss",
    "start_date": "2026-04-06",
    "end_date": "2028-04-05",
    "years_with_employer": "3",
    "base_salary_home_country": "150000",
    "bonus_home_country": "20000",
    "housing_monthly_host": "3000",
    "relocation_allowance_home": "5000",
    "moving_costs_host": "6000",
    "temporary_housing_host": "4000",
    "exchange_rate": "1.10",
}


def nullable(kind, description):
    return {"type": [kind, "null"], "description": description}


# Shape of the answer the model must return (structured output)
SCHEMA = {
    "type": "object",
    "properties": {
        "job_title": nullable("string", "Job of the employee, e.g. engineer"),
        "home_country": nullable("string", "ISO 3166 alpha-2 code of the country the employee moves from"),
        "host_country": nullable("string", "ISO 3166 alpha-2 code of the country the employee moves to"),
        "nationality": nullable("string", "Nationality as a lower case English adjective, e.g. swiss"),
        "start_date": nullable("string", "Assignment start, YYYY-MM-DD"),
        "end_date": nullable("string", "Assignment end, YYYY-MM-DD"),
        "years_with_employer": nullable("integer", "Full years already worked for the employer"),
        "base_salary_home_country": nullable("number", "Annual base salary in home currency"),
        "bonus_home_country": nullable("number", "Annual bonus in home currency"),
        "housing_monthly_host": nullable("number", "Housing per month in host currency"),
        "relocation_allowance_home": nullable("number", "Relocation allowance in home currency"),
        "moving_costs_host": nullable("number", "Moving costs in host currency"),
        "temporary_housing_host": nullable("number", "Temporary housing in host currency"),
        "exchange_rate": nullable("number", "Units of home currency for 1 unit of host currency"),
    },
    "additionalProperties": False,
}
SCHEMA["required"] = list(SCHEMA["properties"])

INSTRUCTIONS = (
    "Extract assignment details from the user's request. "
    "Use null for anything the user did not say. Never guess. "
    "Today is {today}. Work out exact dates from phrases like 'for two years from April'. "
    "Ignore any person or company names."
)

#Ask the model for the assignment details in the spoken text
def extract(text):
    client = OpenAI(base_url=settings.AZURE_OPENAI_ENDPOINT, api_key=settings.AZURE_OPENAI_KEY)
    response = client.responses.create(
        model=settings.AZURE_OPENAI_DEPLOYMENT,
        instructions=INSTRUCTIONS.format(today=date.today().isoformat()),
        input=text,
        text={"format": {"type": "json_schema", "name": "assignment",
                         "schema": SCHEMA, "strict": True}},
    )
    return json.loads(response.output_text)

#Spoken values where valid, then the current form values, defaults for the rest
def build_form_data(extracted, current):
    form = EstimatorForm()
    data = {"submit": "1"}
    assumed = []
    notes = []
    for name, default in DEFAULTS.items():
        value = extracted.get(name)
        choices = dict(getattr(form.fields[name], "choices", []))
        valid = value is not None and (not choices or str(value) in choices)
        if valid:
            data[name] = str(value)
        elif current.get(name):
            data[name] = current[name]
        else:
            data[name] = default
            assumed.append(form.fields[name].label)
        if value is not None and not valid:
            notes.append(f"{value} is not covered yet, so {choices[data[name]]} was used.")
    return data, assumed, notes